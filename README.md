# book — 把讀過的書，煉成愈來愈強的 agent

```
  📥 books/          →    🧠 domains/        →    📤 skills/
  一本書一個資料夾         一個領域一個資料夾        可直接裝進 Claude 用

  你丟 PDF / 筆記          挑能力卡組裝領域          編譯出來的成品
  倉頡抽出能力卡 ┐         缺什麼 → 下一本讀什麼      每加一本書就變強
                 └→ deck.md 投影片（給人看）
```

就三層：**進料 → 組裝 → 出貨**。

> 第一次看不懂？有一份 10 頁的架構說明投影片：
> **[這個 repo 怎麼運作](https://claude.ai/artifact/C8T9b4RM58ALmkM92TZmoo)**
> （三層在幹嘛、一本書怎麼變能力卡、現在做到哪、下一步選什麼）

每本書在進料階段有**兩個產出**：

| 產出 | 給誰 | 長什麼樣 |
|---|---|---|
| `.cangjie/` 能力卡 | 給 agent 呼叫 | 結構化、可組裝、人看了累 |
| `deck.md` 投影片 | 給你看懂 | 12 頁，一眼知道整本書在幹嘛 |

同一次蒸餾產出，互不取代。

## 現在有多強

| 領域 | 書 | 能力卡 | 任務覆蓋 | skill 版本 |
|---|---|---|---|---|
| [創業 `startup`](domains/startup/) | 1 | 12 | 6/8 ✅ ＋2/8 🟡 | 0.2.0 |

### 書架

| 書 | 頁 | 能力卡 | 投影片 | 餵給 |
|---|---|---|---|---|
| [AI 時代的一人公司經營學](books/ai-solo-company/) · 洪德明 | 310 | 12 | [13 頁](https://claude.ai/artifact/EJwE6GFggjBBo6y8PaDQ3Z) | startup |

## 三層各放什麼

### 📥 `books/` — 進料

```
books/<書名-slug>/
├── source/              ← 你丟這裡：PDF、EPUB、劃線匯出、逐字稿
├── notes.md             ← 你的筆記（可選，有寫更好）
├── BOOK_OVERVIEW.md     ← 倉頡：整書理解
├── deck.md              ← 投影片事實源（12 頁，渲染成投影片給人看）
└── .cangjie/            ← 倉頡：能力卡（別手改）
    └── capabilities/
        ├── verified.yaml
        └── cards/*.md   每張卡有穩定 ID，例如 cap.naval.acceptance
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

### 1. 加一本書

```bash
mkdir -p books/<slug>/source
# 把 PDF / EPUB / 逐字稿丟進 source/
```

### 2. 讓倉頡抽能力卡

```text
請用 cangjie-skill 把這本書蒸餾成能力卡：books/<slug>/source/<檔名>
輸出到 books/<slug>/
```

倉頡會先給你整書理解請你確認，再跑並行提取與三重驗證。不要跳過確認。

### 2.5 做成投影片（看懂這本書在幹嘛）

```text
用 book-deck 幫 books/<slug>/ 做投影片
```

產出 `books/<slug>/deck.md`（12 頁固定結構：這本書在幹嘛 → 骨架 →
核心主張 → 框架 → 判準 → 反例 → 哪裡不要全信），確認後渲染成可看可分享的投影片。

### 3. 組進領域

```text
把 books/<slug>/ 的能力卡組進 domains/startup/，
更新 domain.yaml 與 coverage.md，標出還缺什麼。
```

### 4. 重新編譯 skill

```text
依 domains/startup/ 重新生成 skills/startup/，版本 +1，寫 CHANGELOG。
```

### 5. 問下一本該讀什麼

```text
看 domains/startup/coverage.md 的缺口，建議下一本書。
```

## 開新領域

```bash
mkdir -p domains/<slug> skills/<slug>/references
```

照 `domains/startup/domain.yaml` 的格式寫：先列 `jobs`（這個 agent 要能完成什麼），
`capabilities` 先留空，之後讀到書再往裡填。

## 分工

| | 做什麼 |
|---|---|
| **cangjie-skill** | 一本書 → 能力卡（已經很成熟，不要重造） |
| **book-deck** | 一本書 → 12 頁投影片（本 repo 自帶，`.claude/skills/book-deck/`） |
| **這個 repo** | 能力卡 → 跨書的領域 agent（倉頡不做這段） |
