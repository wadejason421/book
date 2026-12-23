---
name: add-book
description: 在這個 book repo 裡要加一本新書、重跑某本書的蒸餾、或問「加一本書到底要做什麼」時使用。涵蓋從原始素材一路到 skills/<領域>/ 版本 +1 的完整流程：哪幾個階段必跑、哪兩個故意跳、哪四個地方要停下來問人、哪些話不准說。不用於只查覆蓋率、只做投影片、或還沒有素材的書。
---

# 加一本書

這個 repo 的流水線：**books/ 進料 → domains/ 組裝 → skills/ 出貨**。
進料那段用 cangjie-skill 的方法（別人的），組裝與出貨是這個 repo 自己的設計。

```
素材 → 〔cangjie 階段 0 1 1.5 2 3 4〕 → 能力卡 → 〔組裝〕 → 〔出貨〕
                                                    ↑
                                       任務清單從書裡長出來，不預先畫定
```

## 開跑前：三個檢查，缺一就停

1. `books/<slug>/source/` **有沒有文本**？沒有就停下來問使用者要。
   不准用訓練記憶補書的內容（CLAUDE.md 規則 1）。
   素材如果是筆記、重點整理、逐字稿而非原書，在 `source/README.md` 寫明，
   並且後面每一個產出都要帶著這個限制。
2. 這本書要進哪個領域？**不確定就先不要決定**——跑完階段 2 再看卡長什麼樣。
   一本書的卡可以同時進好幾個領域。
3. 有沒有舊版？重跑時舊的 `cards/` 不要直接覆蓋，先搬到
   `books/<slug>/.cangjie/_prev/`，跑完比對差異再刪。

## A. 進料：素材 → 能力卡

用 `.claude/skills/cangjie-skill/`。它的 8 個階段，這個 repo 的取捨：

| 階段 | 做什麼 | 跑不跑 |
|---|---|---|
| 0 Adler 整書理解 | 主旨一句話、3–7 個一級論點、術語、核心主張、**作者盲點與最強反駁** | ✅ 必跑 |
| 1 五路提取 | 5 個 extractor 各掃一遍：框架／原則／案例／反例／術語 | ✅ 必跑 |
| 1.5 三重驗證 | 每條候選過 V1 來源／V2 可執行／V3 有用，分流四類 | ✅ 必跑 ★停下來給人看 |
| 1.6 晉級門 | 決定哪些要變獨立 skill | ⏭ **跳過** |
| 2 RIA++ 能力卡 | 六段：R / I / A1 / A2 / E / B | ✅ 必跑 |
| 3 Zettelkasten | 卡與卡的 also_read、GLOSSARY.md | ✅ 必跑 |
| 4 壓力測試 | 乾淨 sub-agent 盲測：會不會被叫出來、叫出來做不做得對 | ✅ 必跑 |
| 5 編譯交付 | `cangjie.py compile` 編成單書 skill | ⏭ **跳過** |

**為什麼跳 1.6 和 5**：兩個都在處理「這本書要變成什麼 skill」。
這個 repo 不要單書 skill——卡要進 `domains/`，由領域編出 skill。
跳過要在 `verified.yaml` 註明，不是默默不做。

細節見 `references/extract.md`（階段 1）與 `references/verify.md`（階段 1.5）。

### 產出長這樣

```
books/<slug>/
├── source/              素材（.gitignore 擋著，不上 GitHub）
├── BOOK_OVERVIEW.md     階段 0
├── candidates/          階段 1：framework / principle / case / counter-example / glossary
├── rejected/            階段 1.5 淘汰的，連同淘汰理由
├── GLOSSARY.md          階段 3
├── deck.md              投影片事實源（book-deck skill）
└── .cangjie/capabilities/
    ├── verified.yaml    能力登記表
    └── cards/*.md       能力卡
```

`rejected/` 不是垃圾桶，是資產：它記著「這本書講過但撐不起來的東西」，
下次有人想把它寫回投影片時，這裡是擋它的依據（CLAUDE.md 規則 2）。

## B. 組裝：能力卡 → 領域

**核心規則：任務清單不預先畫定。**

早期版本是「先憑常識列 8 項創業任務，再找書填」。那是錯的——
清單是猜的，猜錯了還會把後面的書往那個框裡塞。改成：

### 任務從書裡長出來

階段 0 會答出「作者試圖解決的核心問題」。把書**自己點名**的任務登記進
`domains/<領域>/domain.yaml`，每一項都要能指回來源：

```yaml
jobs:
  - id: <kebab-case>
    name: <用書的說法，不要翻成我的話>
    from: [{ book: <slug>, where: "ch5 pp.079-109" }]
    aliases: []        # 別本書講同一件事但用不同詞，記在這
```

- 一項任務被第二本書也點名 → `from` 加一筆，不要新開一項。
- 兩本書講的**像**但不完全一樣 → 先各自登記，在 `aliases` 互指，不要急著合併。
- **不准憑空新增任務**。想不到來源就是沒有來源。
- 領域的範圍由累積的任務自然浮現，不事先宣告 `out_of_scope`。

### 能力卡掛進任務

```yaml
capabilities:
  - { id: cap.<book>.<cap>, from: <slug>, serves: [<job-id>...], weight: core|supporting|contrarian }
```

一張卡可以服務多個任務，也可以被多個領域引用——卡的正本永遠在
`books/<slug>/`，`domains/` 只記 ID（CLAUDE.md 規則 4）。

### 缺口是推導出來的，不是我說了算

`coverage.md` 列四種缺口，每種都要附證據：

| 缺口 | 意思 | 怎麼發現 |
|---|---|---|
| `claimed-not-covered` | 書點名這是問題，但沒有卡能做 | 任務有 `from`，`serves` 指到它的卡是 0 張 |
| `card-orphan` | 有卡但不對應任何書點名的任務 | 卡的 `serves` 是空的 → 很可能是硬湊的，要檢討 |
| `single-source` | 只有一本書支撐 | 任務的 `from` 只有一筆 |
| `conflict` | 兩本書對同一任務給相反做法 | 雙方主張與適用條件都要寫，**不准折衷**（規則 6） |

**下一本書讀什麼，由缺口決定**，優先序：conflict > claimed-not-covered > single-source。

細節見 `references/assemble.md`。

## C. 出貨：領域 → skill

1. `skills/<領域>/SKILL.md` 重編。frontmatter 只有 `name`、`description`，
   `description` 寫**觸發條件**不是功能介紹；本體 500 行內。
2. `skills/<領域>/references/capabilities/` 從 `books/*/` 複製卡（副本，可覆蓋）。
3. 版本 +1，`CHANGELOG.md` 寫明：**哪本書帶來哪個改變**、**哪些缺口還在**、
   **這批卡的驗證狀態**。
4. `README.md` 的「現在有多強」表與書架表更新。
5. 用 `book-deck` skill 產 `books/<slug>/deck/`，看過一遍把 errors 修到零，
   原始檔存回 repo，入口寫進書的 `README.md` 與 `map.md`。
6. 回頭更新既有投影片裡會過期的那幾頁（最後一頁的能力卡數字、架構的狀態頁）。

## 四個停下來問人的點

不要一路跑到底。這四個地方要把東西攤給使用者看，等回應：

1. **素材不足**——`source/` 沒文本、或素材是二手整理稿且缺頁嚴重。
2. **階段 1.5 之後**——四類分流（通過／參考／待查／淘汰）＋ 重要缺口，
   使用者有權否決任何一張卡。這是 cangjie 原本就有的輕確認。
3. **投影片 deck.md 寫完**——渲染前先給看第 1、3、11 頁。
4. **出貨前**——覆蓋表變化與版本號。

## 誠實標記：不准宣稱沒做的事

- 沒跑的階段，在 `verified.yaml` 寫 `skipped_stages:` 與理由，並在
  `skills/<領域>/CHANGELOG.md` 和 `coverage.md` 都寫一次——
  **出貨端看不到的誠實不算誠實**。
- 單次直讀產出的卡標 `distilled_by: claude-direct`，不要標成跑過流水線。
- **狀態值不要叫 `verified`**，用 `source-faithful`（忠實重建；≠ 有效性已驗證）。
  盲測的原話：「B 段的誠實被卡頭一個字抵銷掉。」細節見 `references/verify.md`。
- 素材是二手整理稿，每一層產出都要帶著這句。
- cangjie 品質紅線第 1 條：每個能力必須通過**全部**三重驗證。
  沒通過就不能叫「交付」，只能叫「標註範圍的草稿」。
- 投影片不准超出素材，`rejected/` 的內容不准偷渡回投影片（規則 2）。

## 常見錯誤

| 錯誤 | 為什麼錯 |
|---|---|
| 自己另寫一套萃取流程 | cangjie 已經有了，而且比臨時寫的嚴謹（CLAUDE.md 開頭） |
| 先列任務清單再找書填 | 清單是猜的，會把書往框裡塞。任務要從書裡長出來 |
| 把相近的卡硬湊給某個任務 | 缺口要誠實，湊了就看不出下一本該讀什麼（規則 5） |
| 兩本書衝突時折衷 | 要保留雙方主張與適用條件（規則 6） |
| 改 `books/*/source/` 或 `notes.md` | 使用者的原料只讀不寫（規則 3） |
| 把 `_inbox` 納入組裝 | 底線開頭的資料夾不納入（規則 7） |
| 卡只存在 `skills/` 裡 | 正本在 `books/`，`skills/` 是重編時會被覆蓋的副本 |
