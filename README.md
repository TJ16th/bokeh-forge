# Bokeh Forge v1.18.0 · ボケフィルター工房

**[日本語](#日本語)** | **[English](#english)**

## 日本語

SVGや白黒画像のシルエットから、カメラレンズ前面に装着するFDM用ボケフィルターを設計するブラウザアプリです。設計・出力に外部サービス・サーバー・アカウントは不要です。SVG・画像と生成3Dモデルはブラウザ内で処理されます。公開サイトでは任意の利用統計を追加できます（[集計について](ANALYTICS.md)）。

### 安全上の注意

**太陽・日食の観察や撮影には使用しないでください。** 太陽や強い光源にレンズを向けないでください。失明、火災、機材破損のおそれがあります。安全性の認証を行った製品ではありません。詳細は[利用規約の安全上の注意](https://tj16th.github.io/bokeh-forge/terms.html#safety-ja)をご確認ください。

### ライセンス・利用規約

Bokeh Forge は非商用利用のための無料ツールです。ソフトウェアは PolyForm Noncommercial License 1.0.0、オリジナルの柄・画像・保護される造形データは CC BY-NC 4.0（いずれも権利を有する範囲）です。撮影作品の商用利用と、そのための個人・個人事業主による設計・造形は追加許諾されます。フィルター本体や生成データの商用販売・商用サービス化は個別許諾が必要です。

- [ライセンス（日本語・English）](LICENSE.md)
- [利用規約（日本語・English）](TERMS.md)
- [公開ページのライセンス・利用規約](https://tj16th.github.io/bokeh-forge/terms.html)

### 使い方

1. メーカー・マウントで絞り込み、レンズプリセット（315設定）を選択。ズームは望遠端・開放F値、フィルター呼び径・ねじピッチ・撮像フォーマット・推奨開口径が自動入力されます。必要に応じて手動調整してください。
2. 63種類の柄から選択するか、自分のSVGまたは白黒画像（PNG・JPEG・WebP）を読み込みます。
3. 開口包絡円径・回転・取り付け構造・板厚を設定。ノズル径に応じて造形チェックを確認します。
4. 必要に応じてローレット、真上の切り欠き、面取り（初期刃先厚0.4mm）、カラー刻印を選択します。
5. 初期画面の3Dモデルと撮影シミュレーションを同時に確認し、3MFまたはSTLを保存します。

### v1.18.0：旧一眼レフ用レンズとメーカー・マウント絞り込み

旧一眼レフ用の273仕様グループ（既存5設定を含む）を反映し、現行プリセットのXマウント版2設定も分離した結果、計315設定・10メーカー・14マウント系統となりました。メーカーはレンズの製造元、マウントはレンズの対応規格で、他社製レンズは確認できた複数のマウントに表示されます。絞り込みは相互に連動し、該当しなくなったレンズは手動入力に戻ります（寸法は保持）。旧製品は同じ望遠端・開放F値・フィルター径・撮像フォーマットの世代をまとめた設定を含みます。仕様・対応マウントは公式資料と参考資料を併用しており、必ず実機と型番別の仕様をご確認ください。センサーはレンズの標準対応フォーマットで、実際のカメラに合わせて手動変更できます。Four ThirdsとMicro Four Thirdsは別マウントです。[lens-presets.csv](lens-presets.csv) にマウント、資料の種別、同仕様の別名称を追加しています。個別製品・全マウント版の実機検証は行っていません。

### v1.17.4：出力前の造形注意

常時表示の3MF出力ボタンとSTL出力欄に、造形前のスライサー確認を促す案内・安全上の注意へのリンクを追加。日英切替およびモバイルの固定出力バーに対応。出力形式・形状・造形チェックの計算は変更していません。

### v1.17.3：レンズプリセット追加

OM SYSTEM / Olympus M.ZUIKO DIGITAL ED 75-300mm F4.8-6.7（初代・II共通）を追加。望遠端300mm、F6.7、フィルター径58mm、マイクロフォーサーズです。

### v1.17.2：プレビューのイルミネーション背景

3Dモデルの背景と撮影シミュレーションの写真以外の余白を透過し、柔らかなシャンパン・ルビー・エメラルドのグラデーションを重ねました。2D図面のグリッドも淡いガラス調に変更。撮影イメージ、光学計算、造形データおよび出力色は変更していません。

### v1.17.1：より華やかなイルミネーションと半透明パネル

クリスマスの赤とエメラルドグリーンを強調した半透明パネルに更新。背景光は円・星・ハート・ツリー・雪の結晶・ベル・梅・オーナメントの既存デザインを、異なるタイミングで柔らかく切り替えながら動かします。事前生成した光のスプライトを使用し、描画中・モデル生成中の背景描画抑制は維持しています。3Dプレビューはミント色の背景と濃い緑のモデルにしてコントラストを改善しました（表示色のみ、出力形状・色パーツには影響しません）。季節カテゴリの配置と撮影シミュレーションの文字の視認性も改善。鷹とひつじを含む模様の形状はv1.17.0のままです。

### v1.17.0：Holiday Edition／季節のプリセット

ネイビーとシャンパンゴールドの配色、撮影した点光源のようにゆっくり移動するイルミネーション背景を追加。背景はローカルで生成し、動画のダウンロードや追加の通信はありません。背景の停止・再生、OSの動きを減らす設定、非表示タブでの停止、手描き中と正式生成中の描画抑制に対応しています。従来の2D図面と撮影条件・3MF/STL出力機能は維持しています。

「クリスマス」7柄（ツリー・雪の結晶・トナカイ・ベル・プレゼント・オーナメント・雪だるま）と「お正月」9柄（富士と初日の出・鷹・茄子・鏡餅・梅の花・門松・扇・羽子板・ひつじ）を収録。従来のツリーと雪の結晶を更新し、14柄を追加して計63柄、8カテゴリ。初期表示はツリーです。鷹の翼の切り込みは幅広にし、ひつじの目は外周につなぐ短い樹脂の線で保持します。開口径・ノズル径によっては引き続き造形警告が出る場合があります。実物の造形・光学性能は未検証です。

### v1.16.5：手描き中の正式生成をバックグラウンド化

手描きでは正式な3Dメッシュ、両面刻印、造形チェックをWeb Workerで計算します。新しいストロークを描くと進行中の計算は破棄され、最新の模様だけを生成します。自動生成は描画停止後約1.5秒で開始し、手描き欄の「今すぐ造形チェック」から即時に開始できます。Worker非対応環境では同期処理にフォールバックします。刻印パターン・メッシュ・造形チェックの計算自体は従来と同じです。刻印プレビューは該当セクションを開いている間だけ描画します。

### v1.16.4：公開利用実績と手描きの軽量化

公開版のフッターに累計訪問数とメインの3MF/STL出力数を表示します。管理者は [集計設定](ANALYTICS.md) を一度行うとGitHub Actionsで日次更新できます。手描き中は簡易メッシュをWeb Workerで生成（非対応環境では従来方式にフォールバック）し、プレビューの負荷に応じて更新間隔を調整し、描画停止から約0.9秒後に精密生成と造形チェックを開始します。最終生成・造形チェックの精度は従来どおりです。

### v1.16.3：標準板厚で両面刻印を生成
板厚0.8mmの初期設定でレンズ側刻印が省略されていた問題を修正。両面の合計刻印深さを板厚から0.4mmを引いた範囲に制限し、標準設定では各面0.2mmを割り当てます。文字の長さ・ノズル径に応じて自動調整し、設計元表記が収まらない場合には NOT FOR SALE を優先します。安全注意のリンクおよび刻印省略時の案内も改善しました。

### v1.16.2：設計ツール名の刻印を変更
レンズ側の上部刻印を DESIGNED WITH BOKEH FORGE に変更しました。長い文言に合わせて上側の円弧を広げ、小径では上側を2行に分け、NOT FOR SALE との余白および開口・ねじからの離隔は維持します。

### v1.16.1：対角のブランド・非売品刻印と繰り返し柄名
「刻印・文字」で物体側に柄名を円周に沿って等間隔に刻印します。文字列の長さ・余白に応じて最大5回繰り返し、カラー柄刻印がある場合は重ならないよう配置と回数を調整します。プリセットは英語名、SVGはルートの `<title>` または `<metadata>` 内のタイトル（JSONの title/name にも対応）、未設定時はファイル名が自動入力され、自由に編集できます。手描きSVGにも柄名を保存します。凹文字（初期値）と白文字（本体と別の3MFパーツ）、非表示を選択できます。レンズ側には DESIGNED WITH BOKEH FORGE（上）と NOT FOR SALE（下）を180°対角の凹文字として自動生成します。開口径・ねじ・接触面を避け、余白・板厚・分解能が不足する場合は刻印を省略し、造形チェックに警告を表示します。両面の実生成プレビューがあります。QRコード保存機能は削除しました。実プリントでの文字の視認性は未検証です。

### v1.15.1：手描きの模様ファイル保存・再編集
手描き欄から模様をSVG（512pxキャンバスの二値開口輪郭をベクターパス化、透明背景）またはPNG（512×512px・黒い開口シルエットと透明背景）として保存できます。Bokeh Forgeで保存したSVG/PNGには描画枠を識別する情報があり、通常のファイル読み込み、または手描き欄の「読み込んで編集」から描画枠内の位置・大きさを維持して復元できます。その他のSVG/PNGは手描き欄から円内に収まるよう中央配置して編集できます。読み込んだ柄はブラシ・消しゴム・Undo/Redoで再編集可能です。保存対象は模様のみで、レンズや造形設定は含みません。実寸は読み込み時の指定開口径に従います。

### v1.15.0：手描きキャンバス
「手描きで作る」から、マウス・ペン・タッチで白い開口を描き、消しゴムで樹脂に戻せます。ブラシ幅は現在の指定開口径に対するmm表示。Undo・Redo・全消去に対応し、描画円内の位置・大きさは固定されます（通常の画像読み込みのような自動拡大・中央揃えは行いません）。描画中は簡易なディスク形状と暫定ボケを間引いて更新し、描画停止後約1.5秒で設定済みのねじ・面取り・刻印等を反映した正式メッシュと造形チェックを生成します。正式メッシュの生成完了までは3MF/STL出力を無効にします。ブラシ幅が細い場合や孤立樹脂がある場合、最終形状は描画プレビューと異なることがあります。手描き作業はページを開いている間、端末内で保持されます。

### v1.14.1：通常撮影シミュレーションの線状光源
撮影条件の「背景光源」で点光源、線状光源、両方（初期値）を切り替えられます。比較画面と光源設定を共有し、RGB線状光源は実生成開口と装着後の回転・入射瞳クリップによる幾何光学的なボケを近似します。光源の位置は背景画角、明るさは環境光露出に連動します。人物レイヤーと背景のガウス近似は従来どおりです。

### v1.14.0：光学効果の比較と線状光源
「光学効果」の6柄を選ぶと、円形絞りと実生成開口のボケを同じレンズ・構図・指定開口径で比較できます。APDは従来の円形＋複数スリット数の比較を維持します。比較モードの光源は点光源・線状光源・両方を選択でき、横線・縦線の拡大像と点光源の拡大像を表示します。線状光源は幾何光学的な開口PSFと線分の畳み込みで近似し、明るさ補正／同一露出を切り替えられます。実レンズの収差や回折による二線ボケを再現するものではありません。

### v1.13.0：光学効果の柄を追加
承認済みの6柄（渦巻き、二重渦、三重渦、細環状絞り、太環状絞り、二重環状絞り）を追加。環状開口の中心部を3本の放射状の支持部で外周につなぎ、FDMで孤立部分が生じない構造としました。従来のAPD5柄と合わせて「光学効果」カテゴリに11柄を収録。全49柄、6カテゴリ。環状開口は輪郭の強調やリングボケを模擬するものであり、レンズの実際の収差による二線ボケ・渦巻きボケを完全に再現するものではありません。小さい開口では造形チェックを確認してください。

### v1.12.0：動物シリーズと柄のカテゴリ
承認済みのオリジナル動物10柄（ウサギ、キツネ、パンダ、フクロウ、ペンギン、ゾウ、イルカ、カメ、カピバラ（温泉）、タコ）を追加。既存の20基本柄、妖怪・ホラー8柄、APD5柄は保持しています。カテゴリ切り替えで基本図形6・自然／季節5・動物17・趣味／アイテム2・妖怪／ホラー8・APD5の全43柄を選択できます。ファイル読み込みは常時利用可能で、カテゴリ閲覧だけでは選択中の柄を変更しません。

### v1.11.0：妖怪・ホラーシリーズ
「妖怪・ホラー」専用の8種類を追加。おばけ、人魂、海坊主、唐傘おばけ、鬼、ゾンビの手、ドクロ、コウモリ。目や口などの遮光部分は外周の樹脂へ連結し、0.4mmノズルでの造形を考慮した図案です。基本20種類、妖怪・ホラー8種類、APD5種類の全33種類。実プリントでの確認は別途必要です。

### v1.10.0：白黒ラスター画像の読み込み
- PNG・JPEG・WebP（20MB以内、各辺12,000px以下・4,000万画素以下）に対応。SVGは従来どおり4MB以内。
- 白地に黒い柄、黒地に白い柄、透明背景の柄を自動判別します。読み込み時には自動判別・しきい値50%に戻り、「開口・APD調整」で手動指定できます。グレーはしきい値で二値化されます。
- 縦横比を保ち、最大辺1200pxのマスクに変換します。低解像度画像の細部や細い線は再現できない場合があります。
- 既存の造形チェック、回転、ボケシミュレーション、STL・3MF出力に共通対応。画像はブラウザ内で処理され、アップロードされません。

### v1.9.3：柴犬の正面顔

既存の犬2柄を保持し、小さな立ち耳・丸い頬・笑った口元の「柴犬（正面）」を追加しました。目と鼻の遮光部を外周に連結しています。通常20種類、APD5種類で全25種類。

### v1.9.2：犬の正面顔

横向きの柴犬風シルエットは「犬（横向き）」として保持し、「犬（正面）」を追加しました。たれ耳、目、鼻と口の暗部を外周につなぐステンシル構造です。通常19種類、APD5種類で合計24種類。

### v1.9.1：犬の柄を修正

犬を正面向きの顔から、立ち耳・鼻先・足・開いた巻き尾がある横向きの柴犬風シルエットへ変更しました。開口20、27、57.1mmの0.4mmノズル設定で孤立樹脂・細線警告なし。

### v1.9：造形チェックの改善・新しい柄

造形チェックでは、輪郭全周に生じる微小なサンプリング差を単純に合計するのではなく、局所的な樹脂欠損候補の連続領域・幅不足によるコアの分断を評価します。0.4mmノズルで0.8mmを目安とするブリッジ幅の検査は維持し、粗さ1セル程度の誤差を考慮します。開口包絡径の差も現在のメッシュ分解能以内なら警告しません。細い開口、残った孤立樹脂、真に細いブリッジ、尖端型APDの警告は維持されます。

丸い六弁の花、たれ耳の犬、4つの前眼を強調したハエトリグモを追加・更新。雪、桜、蝶、肉球、ツリー、四つ葉は樹脂の尖端や間隔を造形向けに調整しました。通常18種類＋APD5種類で全23種類。ハエトリグモは眼そのものと脚を別々の開口として表現し、支持のない暗色部を避けます。標準27mm、0.4mmノズル、0.15mm分解能で通常柄18種類のメッシュ生成・細線検査を確認済みですが、すべての寸法・実造形で警告がなくなることを保証しません。

### v1.8：APD比較・造形チェック・模様とレンズの拡充

APD比較はAPD選択時だけ、そのプリセット欄の「ボケ味を比較する」から開きます。通常の撮影シミュレーションから独立し、別の模様やファイル選択時は元の表示へ戻ります。造形チェックは固定3MFボタンの隣に常時表示し、「確認中」「警告なし」「警告あり」「エラーあり」で状態を示します。クリックすると出力欄の詳細へ移動します。警告なしは実造形を保証しません。

桜（五弁と切れ込み）、蝶（上下の羽・胴体・短い触角）、四つ葉のクローバー（4枚のハート形の葉）の輪郭を変更しました。80-400mm、100-400mm、100-500mm、150-500mm、150-600mm、180-600mm、200-600mm、200-800mmなど15設定を追加し、合計44設定です。各プリセットのメーカー仕様表URLはCSVと画面内に収録。ズームは望遠端の実焦点距離・開放F値で初期化し、センサーは変更可能です。

### v1.7：3Dモデルとボケの同時表示

初期画面では、実生成3Dモデルとポートレートのボケシミュレーションを並べて表示します。レンズ、模様、開口の変更後は同じ生成済み開口から両方を更新します。狭い画面では縦に並びます。従来の2D図面、3D単独、撮影単独（APD比較を含む）は表示切り替えで利用できます。撮影条件と光学情報は折りたたみ内にあり、3D操作や寸法は従来の詳細欄にあります。WebGL2が利用できない端末では2D図面と撮影シミュレーションを表示します。

### v1.6：固定出力ボタン・表示詳細・レコード柄

PCではスクロール追従するヘッダー右上、スマートフォンでは画面下部の固定バーに、既存の3MF出力ボタンを配置しました。形状生成中の無効化とエラー・警告を維持し、警告がある場合のみ造形チェックへのリンクを表示します。表示操作（ズーム・回転・リセット）と実生成寸法は初期閉鎖の「表示・寸法の詳細」に移しました。プレビューは常時表示されます。

「割れたレコード」のプリセットは円盤・中央レーベル・センターホール・一筋の折れた割れ目へ変更。レーベルの遮光領域を円盤の割れ目で外周樹脂につなぎ、孤立しない設計です。センターホールはFDM向けに実物のLPよりやや大きく表現しています。開口径やノズル径によっては造形チェックが警告します。

### v1.5.1：導入部分の削除

ヘッダー直下から設定・プレビューを表示。導入文、単位の再掲、ページ内リンクを削除しました。

### v1.5：基本操作の簡素化

通常表示はレンズ名と模様（基本プリセット・APDプリセット・SVG／画像読み込み）の選択だけです。レンズ・光学条件、開口・APD調整、取り付け構造、造形・仕上げ、カラー刻印は個別のアコーディオンへ移動し、初期状態ではすべて閉じています。撮影・APD比較条件もアコーディオンへ移動しました。プレビュー、比較結果、寸法情報、出力、造形警告は折りたたんでいません。レンズで「手動入力 / その他」を明示的に選択すると光学条件と取り付け構造を開きます。計算・造形・出力処理と初期パラメータはv1.4から変更していません。

### v1.4：デザインシステムとカラー刻印の改善

デジタル庁デザインシステムβ版（DADS）を参照し、青・白・グレーの配色、16pxを基本とした文字、48px以上を基本とする操作領域、黄色と黒のフォーカス表示、ネイティブのラジオボタン・折りたたみ、操作状態のARIA、ドラッグの代替操作、造形警告の見直しを実施しました。公的な認証やWCAG/JISの完全な適合を表明するものではありません。Noto Sans JPが端末にある場合は優先し、ない場合はOSのフォントを使用します（オフライン動作維持）。

設定はレンズ・開口パターン・取り付け構造・造形と仕上げ・カラー刻印に分類。プレビューと出力にページ内リンクで移動できます。

カラー刻印は希望径4〜32mm（初期18mm）を指定します。開口周囲と外周の安全余白、回転式ではロックリングの覆う部分を除いた範囲で自動制限し、割当径、生成メッシュの包絡径、深さと拡大図を表示します。希望径に足りない場合、ボタンで意図的に外周を拡張できます。ねじ呼び径・ピッチ・開口径は変更しません。外形寸法の増加による干渉を必ず確認してください。ディスク型はホルダーと嵌合しなくなるため、拡張操作はホルダーの仕様確認後に行ってください。回転式ではロックリングを含む寸法も変わります。刻印の細線警告は設計マスクのノズル径ベースの推定で、スライサーや実機の判定ではありません。

参照： [デジタル庁デザインシステム](https://design.digital.go.jp/dads/) ／ [カラー](https://design.digital.go.jp/dads/foundations/color/) ／ [タイポグラフィ](https://design.digital.go.jp/dads/foundations/typography/) ／ [ボタン](https://design.digital.go.jp/dads/components/button/usage/) ／ [インプットテキスト](https://design.digital.go.jp/dads/components/input-text/usage/) ／ [アコーディオン](https://design.digital.go.jp/dads/components/accordion/usage/) ／ [ファイルアップロード](https://design.digital.go.jp/dads/components/file-upload/accessibility/)

### v1.3：APD比較シミュレーター

「撮影シミュ」→「APD比較」で、同じレンズ・構図・開口包絡径の円形と12/24/36/48スリットを横並びに比較します。任意の追加本数、中心開口径比率、尖端型・有限幅型、一覧/拡大を選択できます。明るさ補正ありと同一露出を切り替え、相対透過率と光量損失(EV)、点光源拡大と半径方向平均を確認できます。

比較モードは**設計開口**を幾何光学的なPSFとして、背景画像とLED点光源を線形光で畳み込みます。比較条件の変更は製造用モデルに反映しません。単独プレビューは従来方式です。回折・フレア・収差・口径食、生成メッシュや印刷による微小形状変化は比較モードで考慮していません。

### v1.2：擬似APD（アポダイゼーション）絞り

通常の16種類に加えて、12/24/36/48スリットの尖端型とFDM有限幅型24の5プリセットを追加。APDを選択すると、8〜64本のスリット数、中心開口径比率20〜80%、尖端型/有限幅型を変更できます。有限幅型はノズル径・メッシュ分解能・指定開口径から樹脂先端と開口先端の幅を設計し、条件が厳しい場合は推奨本数を表示・適用できます。

グラフは半径方向の平均開口率（設計/生成メッシュ）を表示します。撮影シミュレーターは生成メッシュから求める二次モーメントで背景のガウス幅を補正します。真の濃度変化、回折、フレア、実レンズでの測光は再現していません。ノズル幅の目安は実機の線幅・材料・積層条件に代わるものではありません。

参考： https://mikio.hatenablog.com/entry/2019/11/05/122948 （擬似APDの撮影実験。アプリの形状生成は独自のパラメータ式。）

### v1.1の変更

推奨開口と取付寸法上の制限、実生成開口の表示、入射瞳でのクリップ、SVG連続入力・出力の安全性、ローレット、回転方向を改善しました。検証結果と残課題は `AUDIT.md` を参照してください。

### 多色3MF

カラー刻印では、物体側の余白内に希望径で柄を配置し、浅いポケットを本体に生成します（余白が足りない場合は縮小）。色部分は同じ座標に収まる独立したソリッドです。3MFは本体と色部分を別メッシュとしてグループ化します。回転式の一括出力は固定ベース・回転ディスク・ロックリングを含みます。Bambu Studio等で各パーツにフィラメントを割り当ててください。スライサーによってインポート時の扱いが異なるため、必要なら本体STLとカラー刻印STLを一緒に読み込み、1つのマルチパートオブジェクトにします。

### GitHub Pagesで公開

1. GitHubで公開リポジトリ（例: `bokeh-forge`）を新規作成します。
2. このZIPの中身 (`index.html`, `.nojekyll`, `README.md`, `lens-presets.csv`, `AUDIT.md`) をリポジトリのルートにアップロードし、mainへコミットします。
3. リポジトリの **Settings → Pages → Build and deployment** を開きます。
4. Sourceを **Deploy from a branch**、Branchを **main**、フォルダーを **/(root)** にしてSave。
5. デプロイ完了後に表示されるURL（例: `https://YOUR-USERNAME.github.io/bokeh-forge/`）を共有します。

GitHub Pages公式ガイド：
https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site

`index.html` は単体でも動作します。ランタイム外部ライブラリや画像配信サービスには依存しません。WebGL2が使えない端末では3D表示を除く機能を使用できます。

### 注意事項

- レンズ仕様の参照先は `lens-presets.csv` とアプリ内リンクを参照してください。レンズの世代・仕様変更・地域差、ねじピッチの相違があります。必ず実機の径・ピッチと照合してください。
- ねじはFDMを想定した近似形状です。実レンズに装着する前に金属製の安価なフィルターリングで試し、無理にねじ込まないでください。
- 造形チェックはノズル径に基づく2D形態解析と孤立樹脂検出です。方向・材料・積層条件を含めたスライサー検証に代わるものではありません。
- カラー刻印は余白が不足する場合に省略されます。フィラメントの色設定・印刷条件は各スライサーで設定してください。
- 撮影シミュは薄レンズの近似で、生成画像を用いたものです。口径食・収差・回折・実測光は再現しません。APS-Cサイズは代表値23.5mmです。広画角では背景を鏡像補完します。

ソースの再配布・改変及び生成データの利用は [ライセンス](LICENSE.md) と [利用規約](TERMS.md) に従ってください。メーカー名・製品名は適合レンズを識別するためのものです。

## English

Bokeh Forge turns SVG and raster-image silhouettes into 3D-printable custom lens-front bokeh masks. It performs geometry generation and simulation entirely in your browser, with no server or account required for design or export. Optional usage analytics are described in [Analytics](ANALYTICS.md).

### Safety precautions

**Not for solar or eclipse viewing or photography.** Do not point the lens at the sun or powerful light sources. Risk of blindness, fire and equipment damage. These filters are not safety-certified. See the [safety terms](https://tj16th.github.io/bokeh-forge/terms.html#safety-en).

### License and terms of use

Bokeh Forge is free for noncommercial use. The software is under PolyForm Noncommercial License 1.0.0; original patterns, images and protected filter designs are under CC BY-NC 4.0, to the extent the project can license them. Additional permission covers commercial photography and video by individuals and sole proprietors. Selling filter data or physical filters, or commercializing the app, requires separate permission.

- [License (日本語 / English)](LICENSE.md)
- [Terms of use (日本語 / English)](TERMS.md)
- [Public license and terms page](https://tj16th.github.io/bokeh-forge/terms.html)

### Quick start

1. Filter by lens manufacturer and mount, then select one of 315 lens settings. Telephoto zooms use their longest focal length and maximum aperture at that end. Filter diameter, default thread pitch, sensor format and recommended opening are set automatically.
2. Choose one of 63 patterns or import your own SVG or black-and-white image (PNG, JPEG or WebP).
3. Set aperture diameter, rotation, mount type, plate thickness and nozzle diameter. Review the printability check.
4. Optionally enable the fluted grip, top orientation notch, chamfer (default edge thickness 0.4 mm), and color inlay.
5. Review the 3D model and portrait bokeh simulation side by side, then download a 3MF or STL.

### v1.18.0: Legacy DSLR lens presets and manufacturer/mount filters

315 settings across 10 manufacturers and 14 mount families, including 273 legacy groups (5 existing settings) and 2 separated X-mount variants. The manufacturer is the lens maker, and mounts refer to native mount versions. Third-party lenses can appear under more than one mount. Both filters are linked; if a previously selected lens is excluded, manual mode retains the existing dimensions. Identical tele-end specifications across generations may share a preset. Official and reference sources are used: verify the exact lens and thread size on your hardware. Sensor format defaults to lens coverage; adjust it to your actual camera. Four Thirds and Micro Four Thirds remain separate mounts. [lens-presets.csv](lens-presets.csv) includes mounts, source kind, and aliases. Physical lens/print compatibility has not been tested.

### v1.17.4: Pre-print safety notices

Added a visible reminder to check the model and settings in the slicer before printing beside the fixed 3MF button and above the STL buttons. Both languages link to the relevant safety and disclaimer section. Export formats, geometry and printability calculations are unchanged.

### v1.17.3: Lens preset added

Added OM SYSTEM / Olympus M.ZUIKO DIGITAL ED 75-300mm F4.8-6.7 (original and II): 300mm, f/6.7, 58mm filter, Micro Four Thirds.

### v1.17.2: Illuminated preview stages

The 3D stage and the margins outside the simulated photograph are translucent, with soft champagne, ruby and emerald gradients. The 2D drawing grid has a lighter glass treatment. Photographic content, optical calculations, model data and exported colors are unchanged.

### v1.17.1: More festive lights and translucent panels

Ruby and emerald glass panels reveal moving, staggered transitions between circular bokeh and existing star, heart, tree, snowflake, bell, plum and ornament apertures. The cached light sprites preserve background suppression during freehand work and mesh generation. A pale mint stage and deep green 3D model improve contrast; display colors do not alter output geometry or color parts. Seasonal category layout and simulation-caption contrast were also improved. All aperture shapes remain the same as v1.17.0.

### v1.17.0: Holiday Edition and seasonal presets

Deep navy and champagne-gold controls, with softly moving defocused illumination rendered locally. No video download or additional network requests. Pause or resume lights; reduced-motion preferences, hidden tabs, freehand editing and active geometry generation suppress animation. Existing technical drawings, photographic conditions and 3MF/STL exports remain available.

Seven Christmas designs (tree, snowflake, reindeer, bell, gift, ornament, snowman) and nine New Year designs (Mt. Fuji and sunrise, hawk, eggplant, kagami mochi, plum blossom, kadomatsu, folding fan, hagoita, sheep). Tree and snowflake were updated; 14 additional designs bring the catalog to 63 across eight categories. The initial pattern is the Christmas tree. Hawk feather notches have wider bases; the sheep eye connects to exterior material. Printability warnings still depend on aperture and nozzle diameter. Physical print and optical tests have not been performed.

### v1.16.5: Background manufacturing generation for freehand editing

Full freehand geometry, both face markings and printability checks are computed in a Web Worker. Starting a new stroke cancels the obsolete calculation; only the latest drawing may be exported. Automatic generation starts after about 1.5 seconds of inactivity, or immediately using **Check printability now**. Unsupported browsers fall back to synchronous generation. The manufacturing algorithms and thresholds are unchanged. Marking preview artwork is rendered only when the relevant section is open.

### v1.16.4: Public usage totals and more responsive freehand editing

The public footer displays cumulative visits and main 3MF/STL exports. Configure the [daily GitHub Actions snapshot](ANALYTICS.md) once. Freehand disc meshes are generated in a Web Worker (with a synchronous fallback), and draft previews adapt their refresh interval to rendering cost; the full manufacturing mesh and checks begin after about 0.9 seconds without drawing. Final geometry and checks retain their original precision.

### v1.16.3: Reliable double-sided engravings at default thickness
Fixes omission of lens-side engravings with the default 0.8 mm plate. The total depth is limited to plate thickness less a 0.4 mm web, with 0.2 mm on each face by default. Text size adapts to nozzle diameter and available room. If attribution cannot fit, NOT FOR SALE takes priority. Safety-link wording and marking diagnostics are also improved.

### v1.16.2: Design-tool attribution
The upper lens-side inscription is now DESIGNED WITH BOKEH FORGE, with a wider arc (or two upper rows on smaller filters) to fit the longer attribution while preserving clearance from the sale notice, opening and threads.

### v1.16.1: Opposite-side non-sale branding and repeated pattern names
The Markings and lettering panel engraves the pattern name at equal intervals around the subject-side circumference, repeating it up to five times according to text length and clearance. The layout and count adapt to avoid the separate color motif. Presets use English names; imported SVGs use the root title or title in metadata (including JSON title/name), falling back to the filename. The field is editable, and freehand SVG saves preserve the name. Choose recessed (default), white lettering (a separate 3MF component), or none. The lens-facing side receives recessed DESIGNED WITH BOKEH FORGE (top) and NOT FOR SALE (bottom), 180° apart. Markings avoid the opening, thread and seating surfaces; insufficient clearance, thickness or resolution triggers omission and a printability warning. Both faces have generated previews. The QR download feature has been removed. Physical print readability is not verified.

### v1.15.1: Save and reopen freehand patterns
Save an SVG (vector paths traced from the binary 512 px aperture mask, transparent background) or PNG (512×512 pixels, black opening silhouette on transparency) from the drawing editor. Both formats include a Bokeh Forge drawing-frame marker. Open a native saved pattern through the regular file chooser or Open to edit in the drawing editor to preserve its location and size within the drawing circle. Other SVG/PNG files can be opened in the editor, fitting and centering their silhouettes within the circle. Brush, eraser, Undo and Redo remain available after opening. The file stores the pattern only, not lens or manufacturing settings; physical dimensions follow the current aperture diameter.

### v1.15.0: Freehand aperture drawing
Draw white openings with a mouse, pen or touch, and restore opaque material with the eraser. Brush width is displayed in millimeters relative to the specified aperture diameter; Undo, Redo and Clear are available. Unlike regular image imports, freehand positions and sizes are preserved inside a fixed drawing circle. A simplified disc and approximate bokeh update at throttled intervals during strokes; a pause of about 1.5 seconds after releasing the pointer starts generating the full mesh, including selected mounting threads, chamfers, inlay and printability checks. Export stays disabled until the final mesh is ready. Fine strokes or unsupported resin islands may differ in the final mesh. The drawing is retained locally while the page remains open.

### v1.14.1: Line lights in the regular shooting simulation
Choose point lights, line lights, or both (default) in Shooting settings → Background lights. The setting is shared with the comparison view. RGB line sources use the generated aperture, camera-mounted rotation and entrance-pupil clipping for geometric defocus; positions follow the background field of view and brightness follows ambient exposure. The sharp portrait and Gaussian background approximation are unchanged.

### v1.14.0: Optical-effects comparison and line lights
Select any of the six optical-effect masks to compare its generated aperture with a circular reference at the same lens setting, framing and specified aperture diameter. APD retains its multi-slit comparison. Choose point lights, line lights or both; each comparison includes enlarged point, horizontal-line and vertical-line images. Line sources are approximated by convolving a geometric aperture PSF with line segments, with matched brightness or fixed exposure. Actual lens aberrations and diffraction are not simulated.

### v1.13.0: Optical effects
Six approved apertures: Spiral, Double swirl, Triple swirl, Thin annulus, Wide annulus and Double annulus. Annular patterns use three radial supports to retain the central island. Together with the existing five APD patterns, the Optical effects category contains 11 presets (49 total across six categories). These are geometric aperture approximations of rim-enhanced or ring-shaped bokeh, not full simulations of lens aberrations. Check printability for small apertures.

### v1.12.0: Animal series and pattern categories
Ten new original animal designs: Rabbit, Fox, Panda, Owl, Penguin, Elephant, Dolphin, Turtle, Capybara (hot spring), and Octopus. All existing patterns remain. Browse 43 presets by category: 6 shapes/symbols, 5 nature/seasonal, 17 animals, 2 hobbies/objects, 8 yokai/horror, and 5 APD. File import remains available; switching categories alone does not change the current aperture.

### v1.11.0: Yokai & horror series
Eight new patterns in their own category: Ghost, Spirit flame, Sea monk, Umbrella yokai, Oni, Zombie hand, Skull and Bat. Opaque features such as eyes and mouths connect to the outer filter material; the silhouettes are designed with a 0.4 mm nozzle in mind. 33 presets in total: 20 basic, eight yokai & horror and five APD. Physical print verification is still required.

### v1.10.0: Raster image import
- Import PNG, JPEG or WebP (up to 20 MB, 12,000 px per side, 40 megapixels). SVG remains limited to 4 MB.
- Automatically detects black shapes on white, white shapes on black, and shapes on transparent backgrounds. Each import resets detection to Auto and the threshold to 50%; adjust either under Aperture/APD tuning. Gray tones are converted into a binary aperture.
- Preserves aspect ratio and downsamples images to a maximum side of 1200 px. Small details and fine lines in low-resolution images may be lost.
- Uses the existing printability checks, rotation, bokeh simulation and STL/3MF export. Images are processed locally and never uploaded by the app.

### v1.9.3: Front-facing Shiba Inu

Adds a cheerful Shiba Inu with small upright ears and broad rounded cheeks, keeping both previous dog designs. 20 standard patterns and 5 APD presets.

### v1.9.2: Front-facing dog

Retains the side-view dog; adds a front-facing dog with floppy ears, eyes, nose and mouth connected to the outer opaque area in a stencil layout. 19 standard patterns plus 5 APD presets.

### v1.9.1: Redesigned dog

The dog is now a side-view Shiba-like silhouette with pointed ears, muzzle, feet and an open curled tail. The 20, 27 and 57.1 mm aperture checks pass at a 0.4 mm nozzle setting.

### v1.9: Improved printability alerts and additional patterns

Thin-web inspection now evaluates contiguous material-loss regions and meaningful erosion-core disconnections, instead of summing unrelated raster boundary discrepancies. A nozzle-dependent width guide (0.8 mm for a 0.4 mm nozzle) remains, with grid-scale uncertainty accounted for. Aperture-envelope deviations within the mesh resolution are not flagged. True narrow openings/webs, unsupported islands and pointed APD cautions remain.

The six-petal flower is redesigned; a floppy-eared dog and a jumping spider with four prominent front eyes are added. Snowflake, cherry blossom, butterfly, paw, tree and four-leaf clover outlines are adjusted for FDM. There are now 18 basic and five APD patterns. All basic patterns passed the default 27 mm aperture, 0.4 mm nozzle and 0.15 mm mesh check and mesh generation. Other sizes and printing outcomes remain conditional.

### v1.8: Contextual APD comparison, visible alerts, revised patterns and lenses

The APD comparison is available from the APD pattern section only when an APD pattern is selected. Leaving APD restores the previous preview. The fixed export area always shows printability state (Checking, No alerts, Warnings, Errors) linked to the detailed results; no alerts does not guarantee a successful print. Cherry blossom, butterfly and four-leaf clover outlines have been redesigned. Fifteen supertelephoto zoom settings, including 80–400mm through 200–800mm classes, bring the total to 44. Manufacturer references are included in the CSV and UI. Zoom presets use actual telephoto-end focal length and maximum aperture, and sensor format remains editable.

### v1.7: Simultaneous 3D and bokeh previews

The default view shows the generated model and the photographic bokeh simulation together, updating both from the same generated aperture. On narrow screens the previews stack vertically. Separate 2D, 3D and photographic views, including APD comparison, remain available. Shooting conditions and optical information are collapsible. Without WebGL2, the combined view shows the 2D drawing and bokeh simulation.

### v1.6: Persistent 3MF export, view details, and record pattern

The existing 3MF export button stays in the sticky header on desktop and in a fixed bottom action area on mobile. Build-state disabling and warnings remain intact; a printability-check link appears only when there is a warning or error. View tools and generated dimensions are initially collapsed under View tools and dimensions. The model preview remains visible.

The broken-record preset is now a circular LP, central label, spindle hole and one jagged crack. The opaque crack connects the label to the surrounding body. The spindle hole is slightly exaggerated for FDM printability. Actual printability depends on diameter and nozzle size.

### v1.5.1: Compact page header

Settings and preview start directly below the header; the introductory copy, units recap and page navigation links were removed.

### v1.5: Simplified basic workflow

Only the lens and aperture pattern selection (including APD presets and SVG/image import) are initially visible in the settings panel. Lens/optics, aperture/APD tuning, mount, print/finish and colour inlay use initially closed disclosures. Shooting and APD comparison settings are also collapsed. Preview, results, dimensions, export and warning messages remain visible. Explicitly choosing the manual lens entry opens the lens and mount sections. Calculation, mesh generation, output and initial parameters are unchanged from v1.4.

### v1.4: DADS-inspired UI and improved colour inlay

The interface is independently styled using Japan's Digital Agency Design System (DADS) foundations: Blue-900, white and solid greys, 16px base text, typically 48px or larger controls, yellow/black focus indicators, native radio buttons and disclosures, accessible control state, alternative pointer/keyboard rotation, and explicit warnings. This is not a certified accessibility conformance claim. Local Noto Sans JP is preferred, with system fallbacks so offline operation is preserved.

The settings are grouped by lens, aperture pattern, mount, print finish and colour inlay. Page navigation links lead to preview and output.

Choose a target inlay diameter of 4–32 mm (18 mm default). The allocated diameter is constrained to the visible opaque annulus, including safety margins and the rotating lock ring. A separate explicit action can enlarge the outer rim without changing the aperture, filter thread diameter or thread pitch. Check mounting clearance; a disc may no longer fit its holder, and the rotating assembly dimensions also increase. The generated mesh envelope, depth, enlarged actual inlay preview and estimated narrow-feature warnings are shown. Slicer and physical print checks are still required.

Reference: https://design.digital.go.jp/dads/

### v1.3: APD comparison simulator

In the shooting simulator, select APD comparison to view circular and 12/24/36/48-slot apertures side by side at the same camera settings and envelope diameter. Add an optional count, change the core ratio and profile, and switch between overview and enlarged view. Match brightness or fix exposure; compare relative transmission, light loss in EV, enlarged point spread functions and their radial averages.

Comparison convolves the background and LED point lights in linear light using the geometric **design aperture** PSF. Comparison settings do not change the print model. Single preview retains its earlier method. Diffraction, flare, aberrations, off-axis vignetting and mesh/print deviations are not modeled.

### v1.2: pseudo-apodization (APD) apertures

Five new APD presets: pointed 12/24/36/48 slots, plus a finite-width 24-slot FDM preset. Adjust slot count (8–64), central opening ratio (20–80%), and pointed/finite-width profile. FDM dimensions and the suggested count use aperture diameter, nozzle size, and mesh resolution. A radial opening chart compares design and generated mesh. The portrait preview uses the generated radial second moment for its Gaussian background approximation. This does not predict real diffraction, flare, or physical printing results.

Reference: https://mikio.hatenablog.com/entry/2019/11/05/122948 (photographic experiments; the app uses its own parametric geometry).

### What changed in v1.1

Improved the mount-aware aperture recommendation, measured opening and clipped transmission, SVG/export race protection, grip, rotation direction and reset behavior. See `AUDIT.md` for verification and limitations.

### Multi-material export

The optional inlay creates a shallow, matching pocket and a separate color mesh in the opaque subject-side margin. Standard 3MF groups the body and inlay as independently addressable mesh components; select filament assignments in your slicer. When exporting all rotating-filter parts, the print layout includes the threaded base, rotor and lock ring. Some slicers may handle generic 3MF material assignments differently. If needed, import both aligned STL files as one multipart model.

### Publish with GitHub Pages

1. Create a public GitHub repository.
2. Upload the package files to its root and commit to `main`. Include `LICENSE.md`, `TERMS.md`, and `terms.html` when publishing the licensed edition.
3. Under **Settings → Pages → Build and deployment**, select **Deploy from a branch**, `main`, and `/(root)`.
4. Save and share the URL once GitHub reports that your deployment is live.

Official guide: https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site

You can also open `index.html` directly offline. A WebGL2-capable modern browser is needed for the interactive 3D preview; other features do not depend on WebGL.

### Limitations

- Check the exact lens model and verify filter diameter and pitch. The reference sources are provided inside the app and in `lens-presets.csv`.
- FDM thread fits depend on the printer/material. Test with an inexpensive metal filter ring, never force the filter on a camera lens.
- Printability warnings are approximate based on nozzle size and two-dimensional morphology, not a replacement for slicing and inspection.
- The inlay is omitted when there is insufficient margin. Generic 3MF is not a preconfigured printer-specific project.
- Bokeh rendering is a thin-lens approximation with generated images. It does not model off-axis pupil clipping, aberrations, diffraction or real-world metering. APS-C uses a representative 23.5 mm long side; wide backgrounds use mirrored extension.
- Use and redistribution are subject to the [license](LICENSE.md) and [terms of use](TERMS.md). Product names identify compatible lenses and do not imply endorsement.

### v1.9 portrait asset / 撮影シミュレーション

撮影シミュレーションの人物を、実在人物を参照せず生成した架空の写真風モデルに変更しました。直射ストロボ風の照明と透過人物素材による背景合成を維持します。

The portrait is an original, generated fictional model, preserving direct-flash lighting and transparent foreground compositing.
