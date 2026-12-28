# book — 把讀過的書，煉成愈來愈強的 agent

```
  📥 books/          →    🧠 domains/        →    📤 skills/
  一本書一個資料夾         一個領域一個資料夾        可直接裝進 Claude 用

  你丟 PDF / 筆記          挑能力卡組裝領域          編譯出來的成品
  ① 先讀完，畫成圖          缺什麼 → 下一本讀什麼      每加一本書就變強
  ② 再從圖抽能力卡
```

就三層：**進料 → 組裝 → 出貨**。

進料那層**先讀再抽**，順序不能反：先把書讀完畫成 `map.md`＋`chapters/`＋`deck/`（給人看），
再從讀過的東西抽 `.cangjie/` 能力卡（給 AI 用）。
倒過來做會變成「抽了一堆卡，但說不出這本書在講什麼」。

> 第一次看不懂？有一份 10 頁的架構說明投影片：
> **[這個 repo 怎麼運作](https://claude.ai/artifact/C8T9b4RM58ALmkM92TZmoo)**
> （三層在幹嘛、整個工作流、倉頡八階段取哪幾個、任務怎麼從書裡長出來、下一本書怎麼挑）
> 原始檔在 [`docs/deck/`](docs/deck/)。那份只講機制，不講現況——現況看下面那張表。

每本書在進料階段有**兩個產出**：

| 產出 | 給誰 | 長什麼樣 |
|---|---|---|
| `deck/` 導讀投影片 ＋ `map.md` 骨架圖 ＋ `chapters/` 圖解 | 給你看懂 | 投影片走一遍全書，骨架圖五分鐘，一章三分鐘 |
| `.cangjie/` 能力卡 | 給 agent 呼叫 | 結構化、可組裝、人看了累 |

同一次蒸餾產出，互不取代。

---

## 資料夾各自在幹嘛

```
book/
├── books/         📥 進料　一本書一個資料夾（讀完的產出 ＋ 抽出來的卡）
├── domains/       🧠 組裝　把各書的卡按領域接起來，並記下缺口
├── skills/        📤 出貨　可以直接裝進 Claude 用的成品
│
├── test/          🔧 工具　改完就跑 ./test/run.sh（規則、一致性、對話、投影片）
├── verification/  🔬 證據　真人案例的對話實測記錄，從 INDEX.md 進去
├── research/      🔎 調查　別人怎麼解同一個問題
└── docs/          📚 說明　架構投影片、決策記錄、歷次審查
```

**前三個是產線**（進料 → 組裝 → 出貨），**後三個是保證它沒壞掉的東西**。

| 資料夾 | 性質 | 會不會一直長大 |
|---|---|---|
| `books/` | **產出**，每加一本書多一個資料夾 | 會 |
| `domains/` | **產出**，一個領域兩個檔 | 幾乎不會 |
| `skills/` | **產出**，編譯出來的 | 幾乎不會 |
| `test/` | **工具**，寫一次長期用 | 慢慢加 |
| `verification/` | **證據**，一批實測一個日期資料夾 | 會，而且最快 |
| `docs/reviews/` | **過程**，當時的審查討論 | 不再新增 |

**為什麼 `verification/` 和 `docs/reviews/` 不清掉**：
它們是「**當時為什麼這樣決定**」的唯一記錄。
`verification/` 還有一個硬性用途——**逐字稿是證據，改了就是竄改**，
所以舊的實測記錄只進不出。


## 現在有多強

> **里程碑 `v1.0-deck`**（commit `be3ffa5`，2026-12-25）
> 第一本書跑完全程，**給人看的那條線完整**——讀書、畫骨架、畫每章圖、做投影片，
> 整條都做得出來，而且說明文件全部通用，換一本非 AI 的書也適用。
>
> **另一半測到什麼程度**：`skills/startup/` 跑過 **15 個真人處境、45 條判決**
> （每一場都是三個互相看不到的 agent：求助者、顧問、裁判，人當第四關）。
> 通過率 0/6 → 2/12 → **8/15**，其中一個案例**三條全過、零紅線**，而那是書裡零覆蓋的題目。
> 怎麼測、怎麼擋作弊、還差什麼，看 [`verification/REPORT.md`](verification/REPORT.md)。

| 領域 | 書 | 能力卡 | 任務 | 覆蓋 | skill 版本 |
|---|---|---|---|---|---|
| [創業 `startup`](domains/startup/) | 1 | 26 | 12 | 9/12 有 3 張以上卡；`find-order` 1 張、`start-today` 1 張、`translate-order` 2 張 | 0.6.3 |

> 任務不是先列好再找書填，是從書裡長出來的——`domain.yaml` 的每個 job 都指得回某一章。
> 還缺什麼、下一本該讀什麼，看 [`domains/startup/coverage.md`](domains/startup/coverage.md)。

### 書架

| 書 | 頁 | 能力卡 | 投影片 | 餵給 |
|---|---|---|---|---|
| [AI 時代的一人公司經營學](books/ai-solo-company/) · 洪德明 | 310 | 26 | [45 頁](https://claude.ai/artifact/WUB6UbMww33PcYJjmEF3nt) | startup |

素材是逐章重點整理稿，不是原書逐字稿；驗證只確認「忠實重建整理稿所述的做法」，
不代表這套做法在現實中有效。詳見 [`coverage.md` 的驗證狀態](domains/startup/coverage.md)。

## 三層各放什麼

### 📥 `books/` — 進料

```
books/<書名-slug>/
├── README.md            ← 導覽：這本書有什麼、先看哪個
│
│   ── 給人看的（照這個順序產出）────────────
├── notes/               ← ① 每章一頁筆記，附頁碼
├── map.md               ← ② 全書骨架（核心思想＋框架＋主軸＋書的比喻＋書自己的流程）
├── chapters/            ← ③ 每章一頁圖解（chapters/README.md 放配色規則）
├── deck/                ← ④ 投影片，從前三樣串出來
│
│   ── 查證用的 ──────────────────────────
├── SOURCES.md           ← 素材從哪來、是全文還是整理稿
├── source/              ← 你丟這裡：PDF、EPUB、劃線匯出、逐字稿（只讀不寫）
│
│   ── 給 AI 用的 ────────────────────────
├── .cangjie/            ← 能力卡（別手改）
│   └── capabilities/
│       ├── verified.yaml
│       └── cards/
│
│   ── 不用看 ────────────────────────────
└── archive/             ← 舊流程的產出，留著查帳
```

還沒分類的先丟 `books/_inbox/`。底線開頭的資料夾不納入組裝。

### 🧠 `domains/` — 組裝（這裡會愈來愈強）

```
domains/<領域>/
├── domain.yaml          要能完成哪些任務 + 挑了哪些能力卡
└── coverage.md          覆蓋表：哪些任務有能力支撐、哪些還缺
```

**一本書可以餵多個領域**。能力卡用 ID 引用，不複製檔案。

### 📤 `skills/` — 出貨

```
skills/<領域>/
├── SKILL.md             入口（frontmatter 只有 name + description）
├── references/          能力卡
└── CHANGELOG.md         哪本書帶來哪個進步
```

裝進 Claude：`ln -s "$PWD/skills/startup" ~/.claude/skills/startup`

## 怎麼用

### 0. 環境（第一次）

```bash
git submodule update --init --recursive
python3 -m pip install pyyaml
python3 .claude/skills/cangjie-skill/scripts/cangjie.py doctor
```

倉頡（[cangjie-skill](https://github.com/kangarooking/cangjie-skill)）掛在 `.claude/skills/`，
在這個 repo 裡工作時 Claude Code 會自動載入。

### 1. 加一本書（整套流程都在 skill 裡）

```bash
mkdir -p books/<slug>/source
# 把 PDF / EPUB / 逐字稿 / 整理稿丟進 source/
```

然後一句話就好：

```text
用 add-book 加這本書：books/<slug>/
```

`.claude/skills/add-book/` 會帶著跑完整條流水線，不用自己記步驟。它規定了：

| | |
|---|---|
| **先跑 A1（讀）** | 每章一頁筆記 → `map.md` 骨架 → `chapters/` 圖解。讀的時候順手記下書的比喻系統與書自己講的流程 |
| **再跑 A2（抽卡）** | 階段 0 整書理解 → 1 五路並行提取 → 1.5 三重驗證 → 2 能力卡 → 3 術語表 → 4 盲測 |
| **故意跳過** | 階段 1.6 晉級門、階段 5 編譯交付——我們不要單書 skill，卡要併進領域再出貨 |
| **會停下來問你** | 素材不足時／階段 1.5 分流完／投影片做完前五頁／出貨前，共四次 |
| **接著做** | 掛進 `domains/`、重算 `coverage.md`、`skills/` 版本 +1、寫 CHANGELOG、產投影片 |

### 2. 只想做投影片

```text
用 book-deck 幫 books/<slug>/ 做投影片
```

產出 `books/<slug>/deck/`。做完要通過這一題：
**一個完全沒看過這本書的人，看完前五頁，能不能說出「這本書要我怎麼做」？**

導讀五頁固定，順序有理由——先講怎麼做，再講書怎麼組織：

| 頁 | 回答 |
|---|---|
| 1 封面 | 這是什麼書 ＋ 顏色怎麼讀 |
| 2 核心句 | 為什麼 ＋ 這本書的講法（比喻對照） |
| 3 **全書流程圖** | **怎麼做**——整份最重要的一頁，各章掛在流程上 |
| 4 作者的框架 | 誰做（分層） |
| 5 主軸 | 書怎麼排（各 PART 怎麼接） |

中間照書的 PART 長，每章 **1–3 頁**（數那章有幾塊內容決定）；
收尾 4 頁：貫穿線、每章核心句排開、書沒說清楚的地方、怎麼用。

章節第一頁的骨架是死的——左上紅框「這章在解什麼問題」、左下黃螢光「一句話怎麼解」、
右邊才是書給的答案，每一章一模一樣，讀者不用每頁重新找重點。

**投影片不准超出素材**——被淘汰（`archive/rejected/`）的內容不要偷渡回來。
宣稱「這是書的結構」之前要回 `source/` 查證，不能拿自己整理過的 `chapters/` 當證據。

頁型模板在 `.claude/skills/book-deck/references/page-types.md`，
判準在 `references/rules.md`，量版面的腳本在 `scripts/`。

### 3. 問下一本該讀什麼

```text
看 domains/startup/coverage.md 的缺口，建議下一本書。
```

優先序：`conflict`（兩本書講相反的事）> `claimed-not-covered`（書點名了卻沒卡撐）
> `single-source`（只有一本書講）。

## 開新領域

```bash
mkdir -p domains/<slug> skills/<slug>/references
```

照 `domains/startup/domain.yaml` 的格式寫，但**不要先列 `jobs`**。

任務清單不預先畫定（`CLAUDE.md` 規則 8）：每個 job 都要有 `from` 指回某本書的某一章頁，
書點名什麼任務，領域才有什麼任務。先憑常識列一份清單再找書填，
會把後面的書往猜出來的框裡塞。也不寫 `out_of_scope`——邊界由累積的任務自然浮現。

所以開新領域時 `jobs` 和 `capabilities` 都是空的，讀第一本書才一起長出來。

## 分工

| | 做什麼 |
|---|---|
| **cangjie-skill** | 一本書 → 能力卡（別人的，`.claude/skills/cangjie-skill/`，submodule，不要重造）|
| **add-book** | 整條流水線的指揮稿：哪幾階段必跑、哪兩個故意跳、哪四處要停下來問人（本 repo 自帶）|
| **book-deck** | 一本書 → 全書導讀投影片（本 repo 自帶）|
| **make-skill** | 一個領域的卡 → 人問得動的 skill（本 repo 自帶）|
| **這個 repo** | 能力卡 → 跨書的領域 agent（倉頡不做這段）|
