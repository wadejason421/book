# docs：決策與討論

**這裡不放「現在做到哪」**——那在根 [`README.md`](../README.md)。
這裡放的是**為什麼這樣決定**，以及決定之前吵過什麼。

| 資料夾 | 放什麼 |
|---|---|
| [`decisions/`](decisions/) | **為什麼這樣決定**。一個決定一個檔，編號，寫完不改（ADR） |
| [`reviews/`](reviews/) | 還沒定案的提案，與定案前的討論 |
| [`deck/`](deck/) | 架構說明投影片的原始檔（[線上版](https://claude.ai/artifact/C8T9b4RM58ALmkM92TZmoo)） |
| [`archive/`](archive/) | 過時的東西 |

## decisions/

| 編號 | 決定 |
|---|---|
| [0001](decisions/0001-skill-two-layers.md) | skill 分兩層：通用方法 ＋ 領域內容 |

## reviews/

| 資料夾 | 誰寫的 | 在講什麼 |
|---|---|---|
| `2026-12-21-book-structure/` | 另一個 AI（Codex） | 第一輪：挑出這個 repo 的問題 |
| `2026-12-21-claude-response/` | 我 | 逐項判定哪些成立、哪些不成立，附證據 |
| `2026-12-21-codex-followup/` | 另一個 AI | 第二輪：追問與新提案 |
| `2026-12-22-claude-plan/` | 我 | 當時的整體規劃，九步兩停 |
| `2026-12-25-skill-usable/` | 我 | 讓 skill 接得住人：盤點與 checklist |

前四份是歷史紀錄，**內文不改**。裡面的檔案連結很多已經失效，
規則都已經搬進 `.claude/skills/` 了。

## 那幾輪吵出來的東西，後來去哪了

| 討論出來的 | 現在寫在哪 |
|---|---|
| 任務清單不預先畫定、要有 `from` | `CLAUDE.md` 規則 8、`domains/startup/domain.yaml` |
| 缺口要誠實、不准硬湊 | `CLAUDE.md` 規則 5、`domains/startup/coverage.md` |
| 狀態不要叫 `verified`，用 `source-faithful` | `.cangjie/capabilities/verified.yaml`、`add-book/references/verify.md` |
| 先讀完再抽卡 | `CLAUDE.md`「加一本書」、`add-book/SKILL.md` 的 A1／A2 |
| 投影片怎麼做（頁型、配色、版面） | `book-deck/references/page-types.md` 與 `rules.md` |

## 怎麼做，寫在哪

| 要找什麼 | 看哪裡 |
|---|---|
| 不可違反的規則 | [`../CLAUDE.md`](../CLAUDE.md) |
| 加一本書的完整流程 | [`../.claude/skills/add-book/`](../.claude/skills/add-book/) |
| 做投影片的頁型模板與判準 | [`../.claude/skills/book-deck/`](../.claude/skills/book-deck/) |
| 這個 repo 怎麼運作 | [`../README.md`](../README.md) |
