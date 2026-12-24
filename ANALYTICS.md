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
