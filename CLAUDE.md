# 給 Claude 的工作規則

這個 repo 的目的：把書煉成 skill。三層架構見 README.md。

## 不可違反

1. **可追溯**：`topics/*/playbook.md` 與 `skills/*/SKILL.md` 的每一條主張，
   都要能在 `topics/*/evidence.md` 找到來源（書名 + 章節/頁碼）。
   找不到出處的主張，標記 `[推論]` 或不要寫。
2. **不要改使用者的原料**：`library/*/raw/` 與 `library/*/notes.md` 只讀不寫。
   萃取結果一律寫進 `distill.md`。
3. **不要編造書的內容**。素材沒提到的，就寫「素材未涵蓋」並列進 `topics/*/synthesis.md`
   的「缺口」一節，當成下一本書的閱讀方向。
4. **衝突要保留**：兩本書講相反的事，不要折衷成一句空話。
   在 synthesis.md 記下雙方主張與各自適用條件。
5. **底線開頭的資料夾不納入綜合**（`_inbox`、`_example-book`）。

## SKILL.md 的要求

- frontmatter 只有 `name`、`description` 兩個欄位
- `description` 要寫「什麼情況下該用這個 skill」，是觸發條件不是功能介紹
- 本體控制在 500 行以內；細節拆到 `references/`，範本放 `assets/`
- 寫「怎麼做」的流程與判準，不要寫書的讀後感
- 每次重新生成都要更新 `CHANGELOG.md`，寫明哪本書帶來哪個改變

## 加新書時的標準動作

1. 讀 `library/<slug>/`（meta.yaml → notes.md → raw/）
2. 產 `distill.md`
3. 在對應 `topics/<topic>/topic.yaml` 的 `books:` 加一筆
4. 重新綜合 synthesis / playbook / evidence（不是追加，是重寫）
5. 重新生成 SKILL.md，版本號 +1，寫 CHANGELOG
6. 更新 README.md 的「目前主題」表格
