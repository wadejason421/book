# docs：討論紀錄

**這些不用看。** 是做決定的過程，留著是為了以後想「當初為什麼這樣決定」查得到。

---

## 現在做到哪（2026-12-25）

**兩樣交付都完成了。** 對照 `2026-12-22-claude-plan/` 規劃的九步：

| 交付 | 規劃的步驟 | 現在 |
|---|---|---|
| **一：看懂這本書** | 0 收料 → 1 讀全書 → 2 畫骨架 →【停①】→ 3 畫各章 → 4 串投影片 | ✅ 完成 |
| **二：可以叫的 skill** | 5 挑方法 → 6 寫成卡 →【停②】→ 7 編 skill → 8 收尾 | ✅ 完成 |

產出：`books/ai-solo-company/` 的 `notes/`（16 檔）、`map.md`（10 節）、
`chapters/`（12 章）、`deck/`（45 頁）、`.cangjie/` 26 張卡；
`domains/startup/`（12 job、26 卡、9/12 有 3 張以上）；`skills/startup/` v0.3.0。

### 和規劃不一樣的地方（誠實記錄）

1. **順序顛倒了。** 規劃寫「先讀書再抽卡」，實際上是先抽卡（12/18–21）
   才回頭讀書（12/23）。走了冤枉路——抽出一堆卡卻說不出這本書在講什麼。
   後來把「**A1 讀先跑，A1 的產出餵 A2**」寫死進 `CLAUDE.md` 和 `add-book` skill。
2. **【停②】沒有停。** 能力卡在這份規劃之前就做好了，沒經過那個確認點。
3. **投影片從 13 頁長到 45 頁。** 規劃時想的是一章一頁，實際上一章 1–3 頁，
   再加導讀五頁和收尾四頁。

### 這幾輪審查吵出來的東西，後來去哪了

| 討論出來的 | 現在寫在哪 |
|---|---|
| 任務清單不預先畫定、要有 `from` | `CLAUDE.md` 規則 8、`domains/startup/domain.yaml` |
| 缺口要誠實、不准硬湊 | `CLAUDE.md` 規則 5、`domains/startup/coverage.md` |
| 狀態不要叫 `verified`，用 `source-faithful` | `.cangjie/capabilities/verified.yaml`、`add-book/references/verify.md` |
| 先讀完再抽卡 | `CLAUDE.md`「加一本書」、`add-book/SKILL.md` 的 A1／A2 |
| 投影片怎麼做（頁型、配色、版面） | `book-deck/references/page-types.md` 與 `rules.md` |

---

## reviews/：三輪互相審查

**四份全部是歷史紀錄，不是現在的做法。** 規則都已經搬進 skill 了。

| 資料夾 | 誰寫的 | 在講什麼 |
|---|---|---|
| `2026-12-21-book-structure/` | 另一個 AI（Codex） | 第一輪：挑出這個 repo 的問題 |
| `2026-12-21-claude-response/` | 我 | 逐項判定哪些成立、哪些不成立，附證據 |
| `2026-12-21-codex-followup/` | 另一個 AI | 第二輪：追問與新提案 |
| `2026-12-22-claude-plan/` | 我 | 當時的整體規劃，九步兩停 |

> ⚠️ 裡面的檔案連結很多已經失效——2026-12-23 換了做法，
> 舊產出搬去了 `books/<slug>/archive/`。
> 這些是歷史紀錄，所以**不改它們的內文**，只在這裡記現在的狀態。

## archive/：過時的架構說明投影片

早期做過兩份說明 repo 架構的投影片。**只有 12-21 那份 10 頁的過時**
（工作流把抽卡排在前面、投影片當附屬品），收在 [`archive/`](archive/)。

現行的架構說明是
[**這個 repo 怎麼運作**](https://claude.ai/artifact/C8T9b4RM58ALmkM92TZmoo)（10 頁），
原始檔在 [`deck/`](deck/)。那份只講機制，換一本書、換一個領域都還能用。

12-22 那份 36 頁的「從一本書到可用的 skill」是**規劃提案書**，提案已執行完畢，
收在 [`archive/`](archive/)。

## 現在的做法寫在哪

| 要找什麼 | 看哪裡 |
|---|---|
| 不可違反的規則 | [`../CLAUDE.md`](../CLAUDE.md) |
| 加一本書的完整流程 | `../.claude/skills/add-book/` |
| 做投影片的頁型模板與判準 | `../.claude/skills/book-deck/` |
| 這個 repo 怎麼運作 | [`../README.md`](../README.md) |
