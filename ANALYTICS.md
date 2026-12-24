# Bokeh Forge – GoatCounter analytics / 利用状況の集計

## 公開版の設定（管理者）

公開先: https://bokeh-forge.goatcounter.com/ 。集計用のエンドポイントは設定済みです。

1. [GoatCounter](https://www.goatcounter.com/signup) でサイトを登録します。
2. `index.html` の `ANALYTICS_ENDPOINT` を発行された `https://<site>.goatcounter.com/count` に置き換えます。公開カウント用URLのみで、APIキーやパスワードは不要です。
3. 公開サイトにデプロイした後、閲覧・実際の3MF/STL出力を試し、ダッシュボードのイベントを確認します。テスト後は管理者自身のアクセス除外設定を必要に応じて利用してください。
4. GoatCounter の Settings → Data collection で Sessions（訪問数の推定）と Locations（国・地域別の集計）を有効にしてください。出力イベントにだけ `no_session: true` を指定し、同じ訪問内で繰り返し出力しても計上します。

接続先が空欄、公開サイト以外、利用者が集計を停止した場合、またはDNT/GPCシグナルが有効な場合は送信しません。未設定時は外部スクリプトを読み込みません。ブラウザの広告ブロック、オフライン、サービス障害などで記録されないことがあります。成功とはファイル生成・ブラウザのダウンロード開始までを指し、実プリント数ではありません。

## 記録項目

| イベント / page | 内容 |
|---|---|
| `/bokeh-forge/` | ページ訪問（GoatCounter標準セッション集計） |
| `export/3mf` | 3MF出力 |
| `export/stl` | ジオメトリSTL出力 |
| `export/inlay-stl` | 刻印のみのSTL出力 |
| `maker/<brand>` | 3MFまたはジオメトリSTL出力に使われたメーカー |
| `lens/<brand>/<lens-id>` | レンズプリセット。イベントタイトルにメーカー・製品名 |
| `pattern/<preset>` | プリセット柄（言語に依存しない英語名）、カスタムAPD、持ち込み柄 |

3MFとジオメトリSTLを合計するとメインのモデル出力回数になります。刻印だけのSTLは別集計。1回のメイン出力に対し出力形式、メーカー、レンズ、柄を各1件記録するため、全イベント数の合計を生成回数にしないでください。手動レンズは manual、持ち込み柄は custom-upload に分類します。メーカー・レンズは選択されたプリセット名を記録し、詳細設定を手動変更してもそのプリセット名で集計します。

GoatCounter は国・地域はIPアドレスに基づく推定です。約8時間のセッションを、IPアドレス・User-Agentを一時的に利用して推定します。長期間の厳密なユニーク人数ではありません。アプリは持ち込んだ画像、SVG、ファイル名、3Dデータ、個人アカウントIDを送信しません。

## English

Set `ANALYTICS_ENDPOINT` to your public GoatCounter count URL only after registering a site. Until then, analytics is disabled, and no external analytics script is loaded. Keep session tracking and location collection enabled for visitor estimates and country statistics. Only successful file-generation/download-initiation events (not preview or selection changes) count; export events use `no_session: true`. Main exports generate one event each for the format, selected manufacturer, full lens preset name and pattern. Inlay-only exports are separate. Custom uploads and manual lenses are grouped without transmitting filenames or contents. Analytics can be disabled in the UI and honors DNT/GPC signals; offline/local copies never send analytics. Visitors are session estimates, not distinct long-term people.

References: [events](https://www.goatcounter.com/help/events), [JavaScript API](https://www.goatcounter.com/help/js), [sessions](https://www.goatcounter.com/help/sessions).

## 公開用カウンターの日次更新 / Public usage totals

公開ページのフッターに累計訪問数と3Dモデル出力数を表示します。累計訪問数は `/bokeh-forge/` のGoatCounter訪問数、3Dモデル出力数は `export/3mf` と `export/stl` の合計です。刻印専用STLやメーカー・レンズ・柄のイベントを重複加算しません。実プリント数ではありません。

1. [GoatCounter](https://bokeh-forge.goatcounter.com/) にログインし、アカウントメニュー → API から統計の読み取り（Read statistics）のみを許可したAPIトークンを作成します。
2. [リポジトリのActions secrets](https://github.com/TJ16th/bokeh-forge/settings/secrets/actions) から New repository secret を選択し、名前を `GOATCOUNTER_API_TOKEN`、値を発行されたトークンにします。トークンをチャットやコード、Issueに貼り付けないでください。
3. [Actions → Update public usage totals](https://github.com/TJ16th/bokeh-forge/actions/workflows/update-public-stats.yml) を開いて Run workflow を選び、mainブランチで実行します。毎日21:17 UTC（日本時間翌日06:17）頃にも自動実行します。GitHubのスケジュールは混雑時に遅れることがあります。

更新処理は `scripts/update_public_stats.py` がGoatCounterの公式APIから2026-12-01（集計開始前）以降の対象パスの集計値だけを取得し、最新の完了した時間帯までを `public-stats.json` に保存します。このJSONは公開情報として扱い、訪問数・3Dモデル出力数・集計時点以外は保存しません。ブラウザはGitHubのrawファイルのみを読み込み、APIトークンは取得しません。GitHub Pagesの再デプロイや公開ダッシュボードの有効化は不要です。初回集計前は数値を「—」と表示し、集計に失敗した場合は前回正常に取得した値を維持します。ローカル/オフライン版ではカウンターは表示されません。

GitHub Actions reads aggregate visitor and 3MF/geometry STL export counts with a read-only GoatCounter API token stored as the `GOATCOUNTER_API_TOKEN` repository secret. Run **Update public usage totals** manually after setup. It runs daily at 21:17 UTC, updates only `public-stats.json`, and never publishes the token, detailed analytics or user data. The footer reads that public snapshot directly from GitHub and shows its as-of time. Inlay-only exports are excluded. A failed update preserves the last successful snapshot; before the first update the counts remain unavailable.
