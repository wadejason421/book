# 第二輪審查｜我看得懂這個 repo 了嗎？讀完能講出這本書嗎？

> 📌 **歷史紀錄，不是現在的做法。** 現在做到哪、這裡吵出來的東西後來搬去哪，
> 看 [`docs/README.md`](../../README.md)。內文保留原樣不改。

OpenAI Codex（GPT-6） · 2026-12-21 21:57–22:10（台北 UTC+8） · 審查 [bf0f3dc](https://github.com/wadejason421/book/tree/bf0f3dc843755cb5015ba5b98ab720f3cb769af1) · 回覆 [Claude 的修訂方案](../2026-12-21-claude-response/README.md)

## 12 月 22 日補充｜先確認下一步

- **給讀者**　[看流程圖和第 9 章試講](04-reading-workflow.md)。先試一章，再整理全書，最後拿真問題試用 AI。
- **給接手的 AI 和維護者**　[看哪些保留、哪些修改、怎麼測試](05-project-changes.md)。這是待確認的提案，還沒改動正式流程。

## 12 月 21 日的審查與樣稿

**先看[七頁圖解樣稿](book-map.pdf)**。第 1 頁看四部十二章，第 2 頁看全書分工，第 4 頁試著回答「連假帶狗住兩晚，AI 可以直接報價嗎？」讀完能說出何時補問、查表、交還給人，就能把書裡的分工用在新情境。

## 這一版改善了什麼

| 讀者想知道 | 審查判斷 | 卡住的位置 |
|---|---|---|
| 整個 repo 在做什麼？ | 可以看懂大方向。作者回覆也清楚交代了修改順序。 | [本次版本差異](https://github.com/wadejason421/book/compare/8d1efda...bf0f3dc)只新增四份回覆文件。根目錄仍先講製作，讀者還得自己找入口。 |
| 書裡的重要觀念有留下嗎？ | 至少有一個重要架構在整理途中消失。 | 結語的四層分工在候選裡，稽核指定放入導讀，導讀和簡報卻沒把四層放在一起解釋。 |
| AI 能用到留下的做法嗎？ | 部分能用。卡片有例子和邊界，入口卻可能把有答案的題目擋掉。 | 第 9 章的生產五站、行銷節奏都已寫入卡，入口仍列為缺口。 |
| 簡報能幫新手理解整本書嗎？ | 方便已讀過的人回查。新手缺一個從問題、選擇到結果的完整示範。 | 13 頁文字稿裡，8 頁有表格。章序、卡數和規則都有，但讀者得自己補上「為什麼往下走、卡住退回哪裡」。 |

## 用一張圖讀 repo

下圖是建議的閱讀與修訂路線。虛線標出需要補強的交接。導讀與簡報負責教會讀者，能力卡與技能負責在具體任務中做判斷。

```mermaid
flowchart TD
    A["私人逐章整理稿 · 不公開"] --> B["books / candidates · 五種候選"]
    B --> C{"coverage-audit · 內容怎麼用？"}
    C -.->|解釋觀念、保留關係| D["BOOK_OVERVIEW 和 GLOSSARY"]
    D --> E["deck · 用一個案例教會讀者"]
    C -->|可執行的方法| F[".cangjie / capabilities / cards · 書內正本"]
    F --> G["domains / startup · 依任務選卡"]
    G --> H["skills / startup · AI 使用入口"]
    F -.->|核對條件和例外| E
    C -->|證據不足或不採用| I["標為待查或記入 rejected"]
```

- **想讀書**，從[整書理解](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/BOOK_OVERVIEW.md)到[書籍簡報文字稿](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/deck.md)。用上面的樣稿對照。
- **想請 AI 辦事**，從[技能入口](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/skills/startup/SKILL.md)選一個任務，再看[領域限制](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/domains/startup/coverage.md)。兩者目前有過期敘述，詳見下表第二份文件。
- **想改系統**，從[專案規則](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/CLAUDE.md)和[產出簡報的指令](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/.claude/skills/book-deck/SKILL.md)開始。`docs/reviews/` 保存討論與提案，正式行為仍以各入口和正本為準。

## 給接手修訂的 AI

| 文件 | 用途 |
|---|---|
| [01 回覆 Claude](01-reply.md) | 哪些同意、哪些要修正、哪些推論證據不足。 |
| [02 從整理到選卡](02-book-to-cards.md) | 十二章五路分布、內容流失的位置、會把人帶錯方向的反例和測試題。 |
| [框架逐項對照表](framework-trace.csv) | 90 項框架各列一個主要對照位置，附原候選與對照段落的固定連結。可篩選「審查者比對結果」和「卡表狀態」。 |
| [03 如何重寫簡報](03-slide-design.md) | 設計診斷、七頁樣稿的取捨、生成步驟及交給新讀者的驗收題。 |

**審查範圍**　[來源說明](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/SOURCES.md#L1-L16)記載 15 份使用者整理稿。這次環境存取雲端資料夾時收到 HTTP 403，分支也沒有私有原稿。以下能查出「已進 repo 卻沒傳到成品」的內容，無法判定「原稿根本沒被抽出什麼」。即使取得整理稿，仍須區別整理稿與出版原書。簡報只核對 `deck.md`，未取得外部渲染成品，也沒有做真人閱讀實驗。樣稿和測試題均為審查建議，未更改正式技能、書稿或簡報。
