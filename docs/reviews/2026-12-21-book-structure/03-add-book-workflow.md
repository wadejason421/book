# 03｜把加書流程整理成能重跑的步驟

> [回到修訂索引](README.md) · OpenAI Codex（GPT-6） · 2026-12-21 · 審查版本 `2a0aee9` · 討論稿

現有流程最值得保留的地方是「任務要有章頁依據」「保留相反主張」「淘汰理由也留下」。建議把每階段需要的檔案、允許寫入的位置、必停的條件列清楚，讓下一個 AI 能接續操作。

## W1　先保護原始素材

[首頁](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/README.md#L66)與[收件匣說明](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/_inbox/README.md)讓作者先把未分類書檔放在 `books/_inbox/`。但[忽略規則](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/.gitignore#L3-L5)只保護書目下的 `source/`。用現行規則在隔離目錄執行 `git check-ignore` 得到下表。

| 測試路徑 | 審查時 | 建議結果 |
|---|---|---|
| `books/_inbox/test.pdf` | 未忽略 | 忽略 |
| `books/test/source/test.pdf` | 忽略 | 忽略 |
| `books/test/notes.md` | 未忽略 | 保留作者原本分享筆記的設計，明示可被提交 |
| `books/_inbox/README.md` 和 `.gitkeep` | 已追蹤 | 繼續追蹤 |

底線只影響組裝。此次沒有看到原書 PDF 已進入版本庫。可考慮在根目錄 `.gitignore` 補上以下三行並以假檔名重測。

```gitignore
/books/_inbox/*
!/books/_inbox/README.md
!/books/_inbox/.gitkeep
```

[CLAUDE.md 規則 3](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/CLAUDE.md#L8-L12)要求原料和筆記唯讀，[add-book](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/.claude/skills/add-book/SKILL.md#L17-L26)卻要 AI 寫 `source/README.md`。建議移除這條寫入指令，改寫書目下的 `SOURCES.md`，只登記素材類型、版本、缺頁及限制，私人文件 ID 留在原料區。[現行來源表](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/SOURCES.md#L37-L50)列出 6 章的缺頁，[稽核附錄](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/coverage-audit.md#L202-L225)列出 11 章。先核對後集中維護一張最新表，其餘地方連過去。

## W2　讓簡報流程能照指令走完

1. [add-book](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/.claude/skills/add-book/SKILL.md#L34-L45)刻意跳過倉頡 1.6 與 5，因為要跨書組裝。[上游第 5 階段](https://github.com/kangarooking/cangjie-skill/blob/a28de55ba881b9928956a55048f743f7a9e3b23e/SKILL.md#L150-L155)才產生 `DIGEST.md`。
2. [book-deck 來源規則](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/.claude/skills/book-deck/SKILL.md#L15-L26)把 `DIGEST.md` 和 `needs-review.md` 列入來源，缺檔就停。本書兩份都沒有。這會讓嚴格照指令的模型無法繼續。
3. [範本](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/.claude/skills/book-deck/SKILL.md#L28-L45)寫固定 12 頁，又允許框架增減。實際有 4 個框架，因此 13 頁合理。按[確認指令](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/.claude/skills/book-deck/SKILL.md#L55-L68)取第 11 頁，卻會看到[術語而非領域成果](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/deck.md#L207-L226)。

建議用下面這段取代容易過期的數字。

> 必讀整書導讀、現行卡及淘汰紀錄。若有領域成果頁，再讀領域任務與覆蓋表。從現行卡表的 needs_review 狀態找待查內容。DIGEST.md 可選，缺檔不自行補寫。找不到特定主張的證據時，刪除或標示缺資料。按「封面、全書骨架、領域變化」三個標題請作者確認。框架增減時重算頁數，確認後才渲染。工具不可用時把文字稿標成尚未渲染。

驗收時用本書原狀跑來源檢查，再用三個框架、四個框架各試一次。兩次都應定位相同的三種內容。

## W3　先統一多本書怎麼掛同一個任務

[目前 12 個任務](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/domains/startup/domain.yaml#L8-L44)的來源都是單一物件 `{book, at}`。[加書規則](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/.claude/skills/add-book/SKILL.md#L76-L89)與[組裝細則](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/.claude/skills/add-book/references/assemble.md#L13-L31)卻採用 `[{book, where}]`。建議選用能容納多筆的清單，保留既有 ID 和完整章頁。以下只示範一個任務。

```yaml
jobs:
  - id: test-pain
    name: 分辨腦補出來的需求與真的痛點
    from:
      - book: ai-solo-company
        where: "ch5 p.079–109 船長的望遠鏡"
    aliases: []
```

- 同一本書不同段落可有多筆來源。判斷單一來源時用不同書名代號的數量。
- 第二本書講同一任務就新增來源。名稱相像、方法目的不同，保留分開的任務和別名。主張相反時保留各自條件。
- 遷移前列出所有讀取 `at` 的位置。一次轉換 12 項，驗證原章頁都保留，再用測試資料加入第二來源，確認不必改結構或複製任務。

## W4　每種資料由誰維護

| 資料 | 建議維護位置 | 下游怎麼取用 |
|---|---|---|
| 原料、限制、缺頁 | 原料唯讀，`SOURCES.md` 記公開摘要 | 導讀、卡片和技能保留必要警告，連回詳表 |
| 方法與判準 | 書內現行卡正本 | 人讀簡報和 AI 摘要都要跑相同情境 |
| 識別碼、出處與審查狀態 | `.cangjie/capabilities/verified.yaml` | 卡頭和發布包由同一資料核對 |
| 任務關係和優先級 | `domain.yaml` 的 `serves`、`weight` | 同一張卡可在不同領域擔任不同角色 |
| 能力覆蓋 | 由領域表與卡表重算 | 首頁、簡報、coverage.md 只同步計數。質性評語保留人工判斷 |
| AI 選卡順序與停止條件 | `skills/startup/SKILL.md` | 發布前用整包測試 |
| 舊版 | 已保留的 Git 歷史、標籤或明確隔離的舊版目錄 | 不參與組裝及現役 ID 掃描 |

現況中[卡表](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/verified.yaml#L84-L104)與[領域表](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/domains/startup/domain.yaml#L56-L97)的 26 筆關係、權重、狀態相符。長期建議只維護一處，其餘產出由程式同步或核對。12 張舊卡中有 8 張與新卡同名，加上發布副本，搜尋可能出現三份。先縮小檢索範圍即可，不必急著搬檔或刪備份。

## W5　推薦的工作順序與核准點

```text
確認可讀原料 → 提取五類候選 → 稽核與分流 → 人確認
                                           ↓
                                寫能力卡 → 盲測單卡
                                           ↓
                                    組裝領域草稿
                                   ↙            ↘
                       人讀導讀、簡報            AI 入口與卡片
                                   ↘            ↙
                             核對數字、引用、例外與實際答案
                                           ↓
                                 人確認變化與版本 → 發布
```

保留[原有四個確認點](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/.claude/skills/add-book/SKILL.md#L129-L150)。素材不足時先停，有足夠素材才提取。分流後讓人否決候選。簡報渲染前核對三段。發布前核准覆蓋差異和版本。建議草稿寫入「待確認／已確認／需重做」及版本。[現有稽核表](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/coverage-audit.md#L1-L5)仍有草案字樣，光看 Git 無法知道聊天中是否已核准。

最後，把[上游階段 3–5](https://github.com/kangarooking/cangjie-skill/blob/a28de55ba881b9928956a55048f743f7a9e3b23e/SKILL.md#L138-L167)和[上游格式](https://github.com/kangarooking/cangjie-skill/blob/a28de55ba881b9928956a55048f743f7a9e3b23e/schemas/capability-bundle.schema.json#L5-L30)的差異記在製作指南。現行 26 筆未填 `also_read`，跨卡關係主要寫在正文；登記表也缺上游編譯需要的 `router_entry` 與 `promotion_budget`。這個專案刻意不編單書包。建議明列替代檢查，避免日後誤以為可以直接接上游編譯器。
