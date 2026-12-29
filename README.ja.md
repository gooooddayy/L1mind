# L1mind — L1 思考実行体系

[简体中文（主）](README.md) · [English](README.en.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md)

**オフラインで動く単一ファイルの Web アプリ＋ AI エージェント Skill。「考える」を 10 ステップの検証可能なプロセスに分解し、1547 件の思考ツールを内蔵しています。**

> まずティアを決める → 定性 → フロー選択 → ツール配置（主 1・予備 1・検証 1）→ 発散 → 収束ゲート → 実行 → エラーゲート → 3 層出力。  
> 分析を最大化しツールを使い切ることではなく、**境界のある思考支援**を目指します。

[![GitHub Pages](https://img.shields.io/badge/%E5%9C%A8%E7%BA%BF%E4%BD%93%E9%AA%8C-GitHub%20Pages-1f5fa8)](https://gooooddayy.github.io/L1mind/)
[![Release](https://img.shields.io/badge/release-v1.0.0-b0432c)](https://github.com/gooooddayy/L1mind/releases)

**AI Skill のダウンロード**：[`dist/l1mind-skill-v1.0.0.zip`](dist/l1mind-skill-v1.0.0.zip)

---

## 目次

- [何を解決するか](#何を解決するか)
- [クイックスタート](#クイックスタート)
- [10 ステップのプロセス](#10-ステップのプロセス)
- [9 つのティア V1〜V9](#9-つのティア-v1v9)
- [1547 件のツールマトリクス](#1547-件のツールマトリクス)
- [ツールの配置 — 主 1・予備 1・検証 1](#ツールの配置--主-1予備-1検証-1)
- [職種経験マップ](#職種経験マップ)
- [AI Skill](#ai-skill)
- [14 ページのコントロールセンター](#14-ページのコントロールセンター)
- [バージョン履歴](#バージョン履歴)
- [キーワード](#キーワード)
- [リポジトリ構成](#リポジトリ構成)
- [ライセンス](#ライセンス)
- [English](#english)

---

## 何を解決するか

| よくある失敗 | L1mind の仕組み |
|---|---|
| 問題を定義する前に解決策へ飛びつく | **ステージ 0 のティア選定＋ 01 定性の 7 欄**（事実・仮説・要確認を分離）。まず賭け金・可逆性・破滅リスクを見る |
| ツールは多いが、いつも間違える／1 つに依存する | マトリクスを「用途列 × 層」で横断検索し、**主 1・予備 1・検証 1 の補完制衡**。予備は前提が崩れたときの代替、非同源の検証は自己確認を防ぐ |
| 考え切る前に結論を出す | **04A 発散は上限なし・採点禁止 → 収束ゲート C → 04B 収束実行** |
| 途中で打ち切り／降格しても理由を書かない | **停止の証明文**を必須に：「これから X をしても Y は変わらない。なぜなら Z」 |
| レポートが長くなるだけで読まれない | 06 で **L1 決定文 / L2 根拠と反対意見 / L3 記録**の 3 層出力を強制。容量超過は下位層へ |
| AI が「正しいだけの定型文」を返す | Skill にルールを固定：まずティア、全体を走査してから配置、各ステップで紙の成果物、ツールは中間物のみ、決定文は人が書く |

## クイックスタート

**AI Skill のインストール（WorkBuddy ／ Agent Skills 対応ツール）**

```bash
# 1) ダウンロードして解凍
 #    dist/l1mind-skill-v1.0.0.zip  → l1mind/ フォルダーが展開されます
# 2) スキルディレクトリへ配置（Windows）
#    C:\Users\<ユーザー名>\.workbuddy\skills\l1mind\
#    中身：SKILL.md、scripts\lookup.py、assets\思考执行体系·单文件总控.html（LICENSE・LICENSE-CONTENT も同梱）
# 3) WorkBuddy を再起動するとスキル一覧に「L1思考执行体系（l1mind）」が現れます
# 4) 動作確認（任意）
python scripts/lookup.py stats
```

インストール後は「帮我按 L1 的流程分析一下该不该换工作」（L1 のプロセスで転職すべきか分析して）のように聞くだけです。

## 10 ステップのプロセス

```
0 ティア選定 → 01 定性 → 01.5 委任確認 → 02 フロー選択 → 03 ツール配置
        → 04A 発散 → 収束ゲート C → 04B 収束実行 → 05 エラーゲート（3 状態）→ 06 出力
```

| ステップ | 内容 | 成果物／通過条件 |
|---|---|---|
| **0 ティア選定** | 賭け金・可逆性・破滅リスク・主最適化を判断し V1〜V9 から 1 つ選ぶ | ティア。選定に制限時間なし（V4 のみ可逆的な止血を先行可） |
| **01 定性** | 7 欄の問題カード：状況／目標との差／問題類型／制約／可逆性とコスト／成果物／受入と情報ギャップ | 問題カード |
| **01.5 委任確認** | F01〜F12：誰のための仕事か、反目標、優先順位、ハード境界、出力契約、裁定参照 | F07 / F03 / F04 を確定 |
| **02 フロー選択** | 3 つのインターフェース物：主最適化目標／タイムボックス／ツール予算、ステップ接続表 | フローカード |
| **03 ツール配置** | 候補プールを全走査 → 主用途列を固定 → 行をまたいで主 1・予備 1・検証 1 → 配置カード 3 欄 → インターフェースと予算の検証 | ツール表（各ステップ最大 3 件、04B のみ） |
| **04A 発散** | 選択肢プールと評価基準を広げる。ツール件数の上限なし・採点禁止 | 選択肢プール |
| **収束ゲート C** | 発散が十分かを判定。不十分なら発散を続ける | 通過して初めて 04B へ |
| **04B 収束実行** | ツール表を 1 行ずつ実行し、各ステップで中間物を残す | 中間物 |
| **05 エラーゲート** | 3 状態に振り分け：真のエラー → 最小のやり直し／未完了 → 補完／許容 → 注記して通過 | 通過注記 |
| **06 出力** | L1 結論／L2 根拠／L3 記録、経路の再生、受入 4 チェック | 3 層出力 |

**3 つのハードルール**：ツール予算は 04B のみを縛る（主 1・予備 1・検証 1、最大 3 件）。衝突の裁定順は「ハード下限 ＞ 主最適化 ＞ 速度」。破滅リスクは拒否権を持つ（賭けの動作だけを止め、既に済んだ分析は無効にしない）。

## 9 つのティア V1〜V9

| ティア | 名称 | 主最適化 | 使う場面 |
|---|---|---|---|
| V1 | 軽量クイック診断 | スピードと低コスト | 日常の可逆的な小さな決定、3〜10 分 |
| V2 | 完全版・6 段クローズドループ | 正確さと納品可能性 | 成果物のあるプロジェクト／提案／調査（既定） |
| V3 | 性能版・レッドチーム全経路 | 堅牢さと下振れ保護 | 不可逆・大口・破滅しうる |
| V4 | 緊急止血版 | 生存と損切りの速さ | 危機の最中。まず可逆的に止血 |
| V5 | 探索版・ダブルダイヤモンド | 学習速度と選択肢 | 方向が不明、新しいものが必要 |
| V6 | 合意協働版 | 合意と実行可能性 | 多人数・意見の相違・着地が必要 |
| V7 | コンプライアンス監査版 | 説明可能・追跡可能・立証可能 | 強い規制、説明責任を問われる |
| V8 | 標準作業版 | スループット・コスト・一貫性 | 高頻度の反復、一貫性が必要 |
| V9 | 振り返り校正版 | 学習と校正 | 事後の振り返り、判断の校正 |

## 1547 件のツールマトリクス

**行は抽象度とコストの目盛り、列が功能（用途）、領域は出自のインデックスにすぎません。**

| 層 | 名称 | 答える問い | 件数 |
|---|---|---|---|
| L1 | メタ層・パラダイム | なぜ信じられるか | 123 |
| L2 | 判断層・メンタルモデル | どう考えるか | 323 |
| L3 | 構造層・フレームワーク | どう並べるか | 320 |
| L4 | プロセス層・メソッド | どの順で行うか | 316 |
| L5 | 算式層・モデル | 何が計算できるか | 311 |
| L6 | 操作層・チェックリストと動作 | いま何をするか | 154 |

- 横軸は 6 つの用途列：`説明／分解／生成／選択／エラー防止／警告`。1 つのツールが複数列にまたがることもあります。**264 件**は別の層にも兼属（`x`）。
- **1547 件** ＝ 汎用ツール／モデル 1326 件 ＋ 職種経験 221 件。
- **244 枚の 23 欄解剖カード**（職種の思考と構造カード 12 枚＋汎用骨格カード 4 枚を含む）：前提、境界、失効条件、意味／推論／暗黙の前提／価値含意、利用コスト、検証基準 — 層／用途列／領域／兼層はマトリクスと完全一致（差異 0）。
- カードの種類は **8 つの規範値**のみ：概念メタファー／メンタルモデル／分析フレームワーク／方法論／意思決定フレームワーク／チェックリスト／形式化モデル／メタ層パラダイム（傘用語）。

## ツールの配置 — 主 1・予備 1・検証 1

- **全体走査**：用途列＋層で候補プールを全件走査（上限なし・取捨なし）。走査は選ぶためであり、全部を使うためではない。
- **配置（04B のみ）**：**主**（このステップの成果物を担う）／**予備**（主の前提が崩れた・資源不足のときの代替。同じパラダイムの繰り返しは不可）／**検証**（非同源の検証。主とデータ・バイアス・評価連鎖を共有してはならない）。**予備は検証ではない** — 3 件は互いに非同源。
- **現場では 3 欄だけ記入**：前提とトリガー／使い方／検証基準。インターフェースが繋がらないときは橋渡しツールを足す。**4 件目は足さない**。
- アンチパターン：選んだツールに用途を後付け／領域ごとに探す／主・予備・検証が同源／3 件の予算を 04A に前倒し／取るだけで検証しない／理由を残さず主を次々替える。

## 職種経験マップ

**57 職種・7 大ファミリー・221 件の職種経験**。すべて通常のツール項目（名称／層／用途列／領域／一行要約）でマトリクスに入り、領域は `岗位·` で始まります。職種マップページは別ビューを提供します。

| ファミリー | 件数 | 代表職種 |
|---|---|---|
| グロース／運営 | 54 | 広告運用、EC 運営、ライブコマース、コンテンツ運営、自社メディア／コミュニティ運営、イベント運営、チャネル販売、ブランドマーケティング |
| 営業／サービス | 31 | キーアカウント営業、テレフォン／オンライン営業、店舗スタッフ、店長、カスタマーサクセス、サポート責任者、ウェルスアドバイザー、不動産仲介、自動車販売 |
| 製品／開発 | 27 | C エンド／B エンド PM、ユーザーリサーチ、UI／UX デザイン、データアナリスト、プロジェクトマネージャー、エンジニア、QA／運用／セキュリティ |
| 納品／製造 | 24 | サプライチェーン計画、調達、倉庫物流、生産管理、品質管理、設備／EHS、工事プロジェクト |
| 管理／リスク | 33 | 会計、FP&A、資金／税務、内部監査、法務、HRBP／採用、育成／OD、報酬／総務 |
| 調査／意思決定 | 23 | 業界アナリスト、コンサルタント、経営企画、PE／VC 投資、与信リスク、保険引受・査定、プライシング／レベニューマネジメント、トレーディング／クオンツ |
| 業界特化 | 29 | 外食チェーン、小売、ホテル・観光、医療・介護、教育、法律・不動産・自動車、ゲーム、農業・エネルギー・公共 |

> 中心の視点：**多くの職種は同じ技をやっている。ある者は転換に、ある者は継続に、ある者は効率に、ある者はリスク管理に寄っているだけ。**  
> 例：運営のコンバージョンファネル＝営業のパイプライン＝採用ファネル。自社メディアのライフサイクルマーケティング＝カスタマーサクセスの更新管理＝店舗の再購入リコール。
> これらの職種経験の中核は思考と構造（連鎖上の位置、重要な変数、取捨の順序）であり、職種専用のトークではありません。うち 12 件は 23 欄の解剖カード（漏斗診断／ライフサイクルマーケティング／ユーザーセグメント運営／継続率カーブ／損益分岐 ROI／SPIN 営業法／顧客ヘルススコア／需要優先順位付け／S&OP 需給調整／デューデリジェンス／動的価格設定／単店モデル UE）に昇格し、汎用骨格カード 4 枚（コンバージョンファネル／顧客ライフサイクル／RFM モデル／NPS 純推奨値）を併せて追加しました。

## AI Skill

`l1mind` Skill ＝ `SKILL.md`（ルールと使い方）＋ `scripts/lookup.py`（依存ゼロ・読み取り専用の検索）＋ `assets/`（コントロールセンターのスナップショット、フォールバックのデータ源）。

```bash
python scripts/lookup.py stats                                  # 1547 / 264 / 132 / 244 ＋ 6×6 ＋ kind 分布
python scripts/lookup.py search 漏斗 --d 岗位 --limit 20         # マトリクス＋カードを検索（★＝解剖カードあり）
python scripts/lookup.py pool --f 2 --l 4                        # 主用途列を固定した後の層横断候補プール
python scripts/lookup.py card "MVP 最小化可执行"                  # 23 欄の全文。カードなしならマトリクス項目＋6 ステップ点検プロンプト
python scripts/lookup.py versions                                # 9 ティアの既定設定
python scripts/lookup.py sync                                    # マスター更新後に assets スナップショットを同期
```

- データ源の優先順位：`--html パス` → 環境変数 `SZXT_HTML` → `assets/` スナップショット（同梱、別マシンでも動作）。
- フィルター：`--l 層`、`--f 用途列`、`--d 領域`（例：`--d 岗位` で職種項目を全件）、`--limit`。

## 14 ページのコントロールセンター

| # | ページ | 役割 |
|---|---|---|
| ⓪ | 全体像 1 ページ | 10 ステップ＋9 ティア＋ハードルール＋6×6 座標＋全ページへのリンク（既定の先頭） |
| ① | ステージ 0・9 ティア便覧 | V1〜V9 の適用、所要時間、主最適化、出口と落とし穴 |
| ② | 定性・フロー選択（フロント 2 ゲート） | 01 定性 7 欄 → 01.5 → 02 フロー選択 |
| ③ | 01.5 委任確認シート | F01〜F12 の境界、目標、出力の整合 |
| ④ | ツール配置・現場の配置カード | 用途列の固定 → 主 1・予備 1・検証 1 → 3 欄 → インターフェースと予算の検証 |
| ⑤ | 思考ツール全景マトリクス | 1547 件、6 層 × 6 用途、検索・絞り込み・層横断ジャンプ |
| ⑥ | ツール解剖カードライブラリ | 244 枚 × 23 欄 |
| ⑦ | 解剖・標準動作とテンプレート | 23 欄の受入品質チェック表 |
| ⑧ | 実行最適化・衝突と補完のマップ | 衝突時にどのツールが優先か、どう補完するか |
| ⑨ | 実行・エラーゲートと誤打ち切り防止 | 04A → 収束ゲート C → 04B → 05 の 3 状態 |
| ⑩ | 出力・経路再生と適応構造 | L1／L2／L3 の 3 層出力＋受入 4 チェック |
| ⑪ | ルール設定センター | ルールの編集、エクスポート／インポート、ローカルで有効 |
| ⑫ | 職種経験マップ | 57 職種 × 7 ファミリー：連鎖上の位置、転換／継続／効率／リスクの偏り、同源職種 |
| ⑬ | システムマニュアル | 紹介・原理・機能・フロー・構造・使い方・境界・バージョン・落とし穴・ノードの取捨 |

![概要ページのプレビュー](docs/preview-overview.png)

> L1mind は単一ファイル・オフラインの思考実行システムです。**ツール在庫 × 補完制衡の選器メカニズム × ゲート付き実行フロー × 職種経験 × システムマニュアル**を 1 つの HTML にまとめ、読み取り専用の AI Skill を添えています。

## バージョン履歴

- **v1.0.0**（2026-12-29）正式版：マトリクス 1547 件（汎用ツール／モデル 1326 件＋職種経験 221 件）、カードライブラリ 244 枚（職種の思考と構造カード 12 枚＋汎用骨格カード 4 枚を含む）、コントロールセンター 14 ページ（⓪–⑬）、単一の `l1mind` Skill（`skill/`：`SKILL.md`・`scripts/lookup.py`・`assets/` スナップショット）、多言語 README（中文主＋EN／JA／KO／ES）、デュアルライセンス（コード MIT＋コンテンツ CC BY-NC-SA 4.0）。

## キーワード

メンタルモデル · 思考モデル · 思考ツール · 意思決定フレームワーク · 意思決定プロセス · 認知バイアス · チャーリー・マンガー 100 のメンタルモデル · 多元思考モデル · 問題分析 · 振り返り · エラー防止 · チェックリスト · 職種経験 · コンバージョンファネル · ユーザーライフサイクル · リテンションカーブ · 単一ファイル · オフライン Web · ネット不要 · ナレッジベース · セカンドブレイン · AI Skill · WorkBuddy Skill · Claude Code Skill · Agent Skill

mental models · thinking models · thinking toolkit · decision-making framework · decision journal · cognitive bias checklist · problem-solving framework · second brain · personal knowledge base · AI agent skill · WorkBuddy skill · Claude Code skill · single-file HTML · offline · no dependencies · Chinese · Munger 100 mental models · role playbooks · operations funnel · retention curve · anatomy cards

## リポジトリ構成

```
L1mind/
├─ index.html                              ← コントロールセンター（14 ページ内蔵、GitHub Pages のトップ、1.4 MB 単一ファイル）
├─ skill/
│  ├─ SKILL.md                             ← ルール＋使い方＋コマンド
│  ├─ scripts/lookup.py                    ← 依存ゼロの読み取り専用検索（stats/search/pool/card/versions/sync）
│  └─ assets/思考执行体系·单文件总控.html      ← コントロールセンターのスナップショット（index.html と同源）
├─ dist/
│  └─ l1mind-skill-v1.0.0.zip              ← Skill パッケージ（展開すると l1mind/ フォルダー）、Release で公開
├─ docs/
│  ├─ preview-*.png                        ← ページプレビュー
│  └─ social-preview-1280x640.png          ← ソーシャルプレビュー
├─ LICENSE                                 ← コード：MIT
├─ LICENSE-CONTENT                         ← コンテンツ：CC BY-NC-SA 4.0
├─ README.md                               ← 中国語マスター
├─ README.en.md · README.ja.md · README.ko.md · README.es.md
└─ 思考执行体系·单文件总控.html              ← index.html と同一 MD5 のコピー
```


## ライセンス

| 対象 | 範囲 | ライセンス |
|---|---|---|
| **コード** | `skill/scripts/lookup.py`、`index.html` のスクリプトとスタイル | [MIT](LICENSE) |
| **コンテンツ** | マトリクス 1547 件のデータ、244 枚の解剖カード、57 職種の経験、システムマニュアル、ページ文言、`skill/SKILL.md`、`docs/` のプレビュー画像 | [CC BY-NC-SA 4.0](LICENSE-CONTENT) |

- **無料（非商用）**：個人の学習、研究、非商用の共有と改変 — 出典表示、変更の明記、派生作品は同一ライセンスで共有。
- **商用ライセンスが必要**：社内研修、有料講座／コミュニティ、対外サービス、SaaS や商用製品への組み込み — [Issues](https://github.com/gooooddayy/L1mind/issues) へ連絡するか [@gooooddayy](https://github.com/gooooddayy) まで。CC ライセンスは非独占で、著作権者は別途許諾できます。
- **出典表示の形式**：`L1mind · L1 思考执行体系 — https://github.com/gooooddayy/L1mind （CC BY-NC-SA 4.0）`
- 本プロジェクトは個人の方法論文書とツール集であり、投資・法律・医療・心理などの専門的助言を構成しません。重要な決定は該当する専門家に相談してください。
- 単一ファイルの Web アプリは完全にローカルで動作し、通信もデータ送信も行いません。ルールはお使いのブラウザ内にのみ保存されます。

---

## English

**L1mind — an offline, single-file "Thinking-Execution System" + an AI agent skill that turns "thinking it through" into a 10-step, gate-checked process.**

It ships in two forms:

- **`index.html`** — a 14-page, zero-dependency, single-file web app (~1.4 MB, opens straight in a browser, no network needed; rules are stored in your own browser).
- **`l1mind` skill** — a folder with `SKILL.md`, a zero-dependency lookup CLI (`scripts/lookup.py`) and a snapshot of the web app. Unzip [`dist/l1mind-skill-v1.0.0.zip`](dist/l1mind-skill-v1.0.0.zip) into your agent's skills directory (e.g. `~/.workbuddy/skills/l1mind/`) and restart.

**The 10-step process**

`0 tier → 01 define → 01.5 mandate → 02 choose flow → 03 arm tools (1 primary + 1 backup + 1 independent verifier) → 04A diverge → Gate C → 04B converge → 05 error gate → 06 three-layer output`

**What's inside**

- **1547 entries in a 6-layer × 6-use matrix** (explain · decompose · generate · choose · prevent-error · warn): 1326 general tools / models (incl. 35 Munger-100 models added to complete the set) + **221 role playbooks across 57 roles in 7 families**.
- **244 anatomy cards** (incl. 12 role thinking-and-architecture cards + 4 general backbone cards) with 23 fields each: premises, boundaries, failure conditions, costs, verification criteria.
- **9 decision tiers (V1–V9)** and **1 primary + 1 backup + 1 independent verifier** — three different sources, so a backup can't double as the verifier (guards against tool misuse, single-tool bias and self-confirmation).
- **Gates that stop sloppy shortcuts**: a convergence gate that blocks premature convergence, a tri-state error gate, and a mandatory "stop-proof sentence" if you stop early: *"doing X next would not change Y, because Z"*.
- **57-role experience map** (7 families): different roles share the same craft — some lean toward conversion, some toward retention, some toward efficiency, some toward risk control.
- **Zero-dependency lookup CLI** for agents: `stats / search / pool / card / versions / sync`.


**License**: code [MIT](LICENSE) · content [CC BY-NC-SA 4.0](LICENSE-CONTENT). Personal / non-commercial use is free with attribution; commercial use (corporate training, paid courses, client work, SaaS or product integration) needs a separate commercial license — open an issue.

**Keywords**: mental models, thinking models, decision-making framework, cognitive bias checklist, second brain, AI agent skill, WorkBuddy skill, Claude Code skill, single-file HTML, offline, Chinese, Munger 100 mental models, role playbooks, decision journal, problem-solving framework.