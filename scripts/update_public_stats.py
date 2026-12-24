#!/usr/bin/env python3
"""Produce a public aggregate snapshot, never individual analytics or credentials."""
import datetime as dt
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://bokeh-forge.goatcounter.com/api/v0"
# Before Bokeh Forge enabled GoatCounter in December 2026.
START = dt.datetime(2026, 12, 1, tzinfo=dt.timezone.utc)
TARGETS = {("/bokeh-forge/", False), ("export/3mf", True), ("export/stl", True)}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # Never forward the Authorization header to a redirect destination.
        return None


def nonnegative_int(value):
    return type(value) is int and 0 <= value <= 2**53 - 1


def make_api(token):
    opener = urllib.request.build_opener(NoRedirect())

    def get(endpoint, params):
        url = API + endpoint + "?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={
            "Authorization": "Bearer " + token,
            "Accept": "application/json",
            "Content-Type": "application/json",
            "User-Agent": "BokehForge-public-stats/1",
        })
        for attempt in range(3):
            try:
                with opener.open(req, timeout=45) as resp:
                    data = json.load(resp)
                time.sleep(0.35)  # GoatCounter allows 4 requests/second.
                if not isinstance(data, dict) or "error" in data or "errors" in data:
                    raise RuntimeError("Unexpected GoatCounter response")
                return data
            except urllib.error.HTTPError as err:
                if (err.code == 429 or 500 <= err.code < 600) and attempt < 2:
                    time.sleep(2 ** (attempt + 1))
                    continue
                raise RuntimeError(f"GoatCounter {endpoint}: HTTP {err.code}") from None
            except (urllib.error.URLError, TimeoutError):
                if attempt < 2:
                    time.sleep(2 ** (attempt + 1))
                    continue
                raise RuntimeError(f"GoatCounter {endpoint}: connection failed") from None
            except (ValueError, UnicodeError):
                raise RuntimeError("Invalid GoatCounter JSON") from None
        raise RuntimeError("GoatCounter retry limit reached")

    return get


def matching_paths(get):
    """Find exact path/event pairs. Missing paths legitimately count as zero."""
    matched = {}
    after = 0
    for _ in range(1000):
        response = get("/paths", {"limit": 200, "after": after})
        rows = response.get("paths")
        more = response.get("more", False)
        if "paths" not in response or (rows is not None and not isinstance(rows, list)) or type(more) is not bool:
            raise RuntimeError("Unexpected path list")
        rows = rows or []
        last = after
        for row in rows:
            if not isinstance(row, dict) or not nonnegative_int(row.get("id")) or row["id"] <= last:
                raise RuntimeError("Invalid or unordered path IDs")
            last = row["id"]
            key = (row.get("path"), row.get("event", False))
            if key in TARGETS:
                matched[row["id"]] = key
        if not more:
            return matched
        if last == after:
            raise RuntimeError("Path pagination did not advance")
        after = last
    raise RuntimeError("Path pagination limit exceeded")


def fetch_snapshot(get, as_of=None):
    as_of = (as_of or dt.datetime.now(dt.timezone.utc)).replace(minute=0, second=0, microsecond=0)
    if as_of < START:
        raise RuntimeError("System date is before the analytics collection period")
    targets = matching_paths(get)
    counts = {key: 0 for key in TARGETS}
    for path_id, key in targets.items():
        data = get("/stats/hits", {
            "start": START.isoformat().replace("+00:00", "Z"),
            "end": as_of.isoformat().replace("+00:00", "Z"),
            "include_paths": str(path_id),
            "limit": 10,
        })
        hits = data.get("hits")
        if ("hits" not in data or (hits is not None and not isinstance(hits, list))
                or data.get("more", False) or len(hits or []) > 1):
            raise RuntimeError("Unexpected stats result")
        for hit in hits or []:
            if (not isinstance(hit, dict) or hit.get("path_id") != path_id
                    or (hit.get("path"), hit.get("event", False)) != key
                    or not nonnegative_int(hit.get("count"))):
                raise RuntimeError("Filtered statistics do not match requested path")
            counts[key] += hit["count"]
    visits = counts[("/bokeh-forge/", False)]
    exports = counts[("export/3mf", True)] + counts[("export/stl", True)]
    if not nonnegative_int(visits) or not nonnegative_int(exports):
        raise RuntimeError("Invalid aggregate count")
    return {
        "visits": visits,
        "model_exports": exports,
        "as_of": as_of.isoformat().replace("+00:00", "Z"),
    }


def main():
    token = os.environ.get("GOATCOUNTER_API_TOKEN", "").strip()
    if not token:
        # Keep the existing snapshot; the first run can be enabled by the owner.
        print("::warning::GOATCOUNTER_API_TOKEN is not configured. Snapshot unchanged.")
        return
    output = pathlib.Path(sys.argv[1])
    snapshot = fetch_snapshot(make_api(token))
    output.write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
    print("Public usage snapshot prepared.")


if __name__ == "__main__":
    try:
        main()
    except Exception as err:
        # Avoid logging arbitrary API bodies or URLs that could contain secrets.
        print("::error::" + (str(err) if isinstance(err, RuntimeError) else type(err).__name__), file=sys.stderr)
        sys.exit(1)
