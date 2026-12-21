# 01｜為什麼資料這麼完整，第一次看還是很難用？

> [回到修訂索引](README.md) · OpenAI Codex（GPT-6） · 2026-12-21 · 審查版本 `2a0aee9` · 討論稿

想像一位剛拿到這個專案的創業者。他想知道「朋友都說產品很好，為什麼沒有人買？」他從首頁先學到進料、組裝、出貨，接著看到卡數、任務數和版本。能直接回答他的那張表，卻在 [startup 的第 20–47 行](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/skills/startup/SKILL.md#L20-L47)。

對製作者而言，三層結構把原料、領域和發布內容分開，責任清楚。對使用者而言，第一個選擇應該是「我想讀這本書」「我想解決一個問題」「我想加一本書」。現在他得從製作流程反推答案在哪。

## 評估與保留理由

以下為審查者依可發現性、步驟能否照做、跨檔一致性和可追溯性作出的判斷。分數用來表示相對強弱，沒有做真人計時實驗，也不代表模型通過率。

| 項目 | 主觀評分 | 判斷依據 |
|---|---:|---|
| 核心架構 | 8/10 | 書、領域和發布包分層，可以支援一本書進多個領域 |
| 知識整理深度 | 9/10 | 有章頁、反例、淘汰紀錄、待查與適用限制，保留了原方法的脈絡 |
| 初次閱讀 | 4/10 | 預設分支看不到成果，完整分支先解釋術語和製作方式 |
| 日常使用 | 5/10 | 例子易懂，但沒有直接從書架抵達導讀或方法的連結 |
| AI 使用現有能力 | 7/10 | 26 張卡六段俱全。相似問題仍需釐清先讀哪張 |
| AI 自主加書 | 5/10 | 必備檔案、可寫位置、任務來源格式互有矛盾 |
| 資料一致性 | 5/10 | 正副本完全相同，但投影片、摘要和統計會落後 |
| 長期維護 | 5/10 | 目前只有一本書，已出現手動同步遺漏，多書時會更難追查 |

## 四種人各自卡在哪裡

1. **路過 GitHub 的人**打開預設分支，只看到 `# book`。若完整分支仍在開發，可由作者先在 main 放指向可閱讀版本的連結，再按發版決策合併。
2. **想讀書的人**從[書架](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/README.md#L36-L43)點書名進目錄，遇到 `BOOK_OVERVIEW.md`、`deck.md`、`coverage-audit.md`、`GLOSSARY.md`、`candidates/`、`rejected/` 和 `.cangjie/`，卻沒有該書的 README。現成的[一句話與全書骨架](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/BOOK_OVERVIEW.md#L8-L47)和[批判](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/BOOK_OVERVIEW.md#L67-L86)應直接連出來。
3. **想做決定的人**要到[首頁第 87 行](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/README.md#L78-L100)才看到安裝指令。先給一個不必安裝就能理解的完整問答，讓他知道哪些事能做、做完會拿到什麼。
4. **要加書的 AI**同時讀到倉頡、蒸餾、五路提取、三重驗證、晉級門、RIA++、Zettelkasten、coverage 和 source-faithful。把術語留在製作指南，第一次出現時用一個實例解釋。執行時的實際阻礙見 [03](03-add-book-workflow.md)。

## 改成讀者認得的入口

| 使用者的話 | 建議的第一站 | 應該拿到什麼 |
|---|---|---|
| 朋友說很棒，沒人買 | [回饋判讀](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/cards/feedback-filter.md) | 哪些是稱讚、哪些人願意付出時間或金錢 |
| 三個月了，還不敢上線 | [先交付](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/cards/ship-it-first.md) | 這次給誰看、要交付哪個可被拒絕的版本 |
| AI 總是寫錯方向 | [指令五欄位](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/cards/order-five-fields.md) | 能檢查成果的交辦條件 |
| 每天重做一樣的事 | [整理 SOP](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/cards/sop-middleware.md) | 哪些先標準化、何時能自動化 |
| 想做副業又怕影響本業 | [第二曲線](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/cards/second-curve.md) | 有成本上限和停止條件的實驗 |
| 想很久了還沒動手 | [第一顆骨牌](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/cards/first-domino.md) | 今天能做完、能留下痕跡的行動 |

這些是給人理解用途的入口示例。「朋友稱讚」可能是找痛點，也可能是判斷已收到的回饋，具體分流見 [04](04-routing-and-evals.md)。

建議閱讀順序為 **一句話理解這本書 → 選問題 → 看方法與案例 → 讀判準與邊界 → 按需要追溯來源**。研究者仍可一鍵進入稽核紀錄。五份候選檔共 5,624 行，適合當查證材料。

## 建議的目錄

下圖是目標樣貌，`+` 表示建議新增。先從三份入口開始，其餘等內容有需要再拆。保留既有工具與能力卡路徑。

```text
book/
├── README.md                         使用範例、讀書、使用技能、加書
├── docs/
│   ├── quick-start.md              + 首次操作
│   ├── how-it-works.md             + 三層架構及設計取捨
│   ├── add-a-book.md               + 作者操作與審核節點
│   └── reviews/                      歷次討論，排除於知識組裝之外
├── books/
│   ├── _inbox/                       待分類原料
│   └── ai-solo-company/
│       ├── README.md               + 導讀、文字簡報、術語、來源的索引
│       ├── BOOK_OVERVIEW.md
│       ├── deck.md
│       ├── GLOSSARY.md
│       ├── SOURCES.md
│       ├── candidates/
│       ├── rejected/
│       ├── coverage-audit.md
│       └── .cangjie/                 現行卡與登記表
├── domains/startup/
│   ├── README.md                   + 用常見問題呈現能力與限制
│   ├── domain.yaml
│   └── coverage.md
├── skills/startup/
│   ├── SKILL.md
│   ├── references/
│   └── CHANGELOG.md
├── tests/                          + 可重跑的驗收資料
│   ├── routing/
│   ├── scenarios/
│   └── consistency/
├── .claude/skills/                   加書、簡報、倉頡工具
└── CLAUDE.md                         專案工作規則
```

## 怎樣知道改得有用？

把[首頁草稿](07-homepage-draft.md)和原首頁分給未讀過這個 repo 的人試。請他找一本書的結論、判斷一次客戶回饋、找出不能用來定價的理由。不要先提示檔名。記下第一個點擊、是否答對、是否能指出來源、在哪裡回頭。若有人還得先了解製作流程才能答題，就調整那個入口。這項真人測試尚未執行。
