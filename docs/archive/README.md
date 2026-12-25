# archive：過時的架構說明投影片

**這些不用看，已經過時。** 留著是為了查「當初是怎麼說明的」。

## 兩份都做於流程改動之前

| 投影片 | 做於 | 為什麼過時 |
|---|---|---|
| [book repo 怎麼運作](https://claude.ai/artifact/C8T9b4RM58ALmkM92TZmoo)（10 頁） | 2026-12-21 | 流程圖畫成「素材 → 倉頡抽卡 → 能力卡」，沒有讀書那條線 |
| [從一本書到可用的 skill](https://claude.ai/artifact/D3TmXZo4wu1ZUhjC2rpcjw)（36 頁） | 2026-12-22 | 同上，而且投影片規格那幾頁講的是一章一頁、全書 13 頁 |

## 哪裡過時了

2026-12-25 把「**先讀完再抽卡**」寫進 `CLAUDE.md` 與 `add-book` skill：
進料階段分兩條線，A1 讀（notes → map → chapters → deck）**先跑**，
A2 萃取（cangjie → 能力卡）後跑，而且 A1 的產出餵給 A2。

這兩份投影片畫的是改動之前的單線流程，所以：

- 流程圖少了 A1 那整條線
- 「會停下來問你」那幾頁寫的是舊的四個停點
- 投影片規格那幾頁寫一章一頁、全書 13 頁，現在是一章 1–3 頁、全書 45 頁

## 現在的說明在哪

| 要找什麼 | 看哪裡 |
|---|---|
| 這個 repo 怎麼運作 | [`../../README.md`](../../README.md) |
| 加一本書的完整流程 | `../../.claude/skills/add-book/` |
| 做投影片的模板與判準 | `../../.claude/skills/book-deck/` |
| 不可違反的規則 | [`../../CLAUDE.md`](../../CLAUDE.md) |

**書本身的導讀投影片沒有過時**——
[45 頁那份](https://claude.ai/artifact/WUB6UbMww33PcYJjmEF3nt)是最新的，入口在
[`books/ai-solo-company/`](../../books/ai-solo-company/)。
