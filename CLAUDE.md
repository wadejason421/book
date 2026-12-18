# 給 Claude 的工作規則

這個 repo：**books/ 進料 → domains/ 組裝 → skills/ 出貨**（見 README.md）。
單書萃取交給 `.claude/skills/cangjie-skill`，不要自己另寫一套萃取流程。

## 不可違反

1. **不要憑記憶蒸餾**。`books/<slug>/source/` 沒有文本就停下來問，不要用訓練記憶補書的內容。
2. **投影片不准超出素材**：`deck.md` 的每一頁都只能用 `books/<slug>/` 既有產出，
   被倉頡淘汰（`rejected/`）的內容不要偷渡回投影片。
3. **不要改使用者的原料**：`books/*/source/` 與 `books/*/notes.md` 只讀不寫。
4. **能力卡要可追溯**：`domains/*/domain.yaml` 的每個 capability 都要能指回
   `books/<slug>/.cangjie/capabilities/cards/<slug>.md`。指不到的不要寫進 domain。
5. **缺口要誠實**：某個 job 沒有能力卡支撐，就在 `coverage.md` 寫「未覆蓋」，
   不要用相近的能力卡硬湊。缺口就是下一本書的挑選依據。
6. **衝突要保留**：兩本書講相反的事，在 `coverage.md` 記下雙方主張與適用條件，不要折衷。
7. 底線開頭的資料夾（`_inbox`）不納入組裝。

## SKILL.md 的要求

- frontmatter 只有 `name`、`description`；`description` 寫觸發條件，不是功能介紹
- 本體 500 行以內，細節拆到 `references/`
- 寫「怎麼做」的流程與判準，不要寫讀後感
- 每次重新編譯都要更新 `CHANGELOG.md`，寫明哪本書帶來哪個改變

## 加一本書的標準動作

1. 確認 `books/<slug>/source/` 有文本 → 用 cangjie-skill 蒸餾出能力卡
2. 用 book-deck 產 `books/<slug>/deck.md`（給人看的 12 頁），確認後渲染成投影片
3. 把相關能力卡加進 `domains/<domain>/domain.yaml`（一張卡可被多個領域引用）
4. 重算 `coverage.md`：任務 × 能力矩陣 + 缺口
5. 重新編譯 `skills/<domain>/`，版本 +1，寫 CHANGELOG
6. 更新 README.md 的「現在有多強」表格，並回頭更新 deck.md 第 11 頁
