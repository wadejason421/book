# 給 Claude 的工作規則

這個 repo：**books/ 進料 → domains/ 組裝 → skills/ 出貨**（見 README.md）。
單書萃取交給 `.claude/skills/cangjie-skill`，不要自己另寫一套萃取流程。

## 不可違反

1. **不要憑記憶蒸餾**。`books/<slug>/source/` 沒有文本就停下來問，不要用訓練記憶補書的內容。
2. **投影片不准超出素材**：投影片的每一頁都只能用 `books/<slug>/` 既有產出，
   被倉頡淘汰（`archive/rejected/`）的內容不要偷渡回投影片。
3. **不要改使用者的原料**：`books/*/source/` 只讀不寫。
   （`books/*/notes/` 是我們讀完書寫的產出，可以改；`source/` 才是使用者給的。）
4. **能力卡要可追溯**：`domains/*/domain.yaml` 的每個 capability 都要能指回
   `books/<書的 slug>/.cangjie/capabilities/cards/<卡的 slug>.md`。
   例：`cap.solo.pain-cost-test` → `books/ai-solo-company/.cangjie/capabilities/cards/pain-cost-test.md`。
   指不到的不要寫進 domain。
5. **缺口要誠實**：某個 job 沒有能力卡支撐，就在 `coverage.md` 寫「未覆蓋」，
   不要用相近的能力卡硬湊。缺口就是下一本書的挑選依據。
6. **衝突要保留**：兩本書講相反的事，在 `coverage.md` 記下雙方主張與適用條件，不要折衷。
7. 底線開頭的資料夾（`_inbox`）不納入組裝。
8. **領域的任務清單不預先畫定**。`domains/*/domain.yaml` 的每個 job 都要有 `from`
   指回某本書的某一章頁——書點名什麼任務，領域才有什麼任務。不要先憑常識列一份
   清單再找書填，那會把後面的書往猜出來的框裡塞。也不要寫 `out_of_scope`：
   邊界由累積的任務自然浮現。

## 改完要跑測試

```bash
./test/run.sh
```

加書、改 skill、動投影片、改 `domain.yaml`——**動完就跑**，不要等到最後。
測的是中心主旨（CLAUDE.md 八條）、檔案之間對不對、對話層有沒有死路、
投影片有沒有頁被切。細節看 [`test/README.md`](test/README.md)。

加新測試的判準：**它能不能抓到一個我真的會犯的錯？**
寫完先故意弄壞一次，確認它會報錯——不會報錯的測試比沒有測試更糟。

**而且要反過來再測一次：拿一份做對的東西餵進去，確認它不會報錯。**
（2026-12-29 加的：四次誤報才學會。只測「壞的會不會被抓」不夠——
**誤報的測試比沒有測試更糟**，它會讓人學會忽略警告，
最嚴重的一次還害一個顧問把本來正確的寫法改掉。）

## SKILL.md 的要求

- frontmatter 只有 `name`、`description`；`description` 寫觸發條件，不是功能介紹
- 本體 500 行以內，細節拆到 `references/`
- 寫「怎麼做」的流程與判準，不要寫讀後感
- **規則要通用**：skill 是給「下一本書」用的，不是給這一本。
  寫死某本書的領域（AI、創業）或某本書的詞彙，換一本書就會卡住。
  書的例子可以留，但要標明是例子，規則本身必須抽象到任何書都適用
- 每次重新編譯都要更新 `CHANGELOG.md`，寫明哪本書帶來哪個改變

## 加一本書

完整流程寫在 `.claude/skills/add-book/`，要做這件事就載入那個 skill，不要憑印象做。

摘要（細節看 skill）：

1. 確認 `books/<slug>/source/` 有文本。接著分兩條線，**先跑 A1**：
   - **A1 讀**（給人看）：每章一頁筆記 → `map.md` 骨架 → `chapters/` 圖解
     → **`deck/` 投影片**。
     🔴 **投影片的導讀五頁做完要先給使用者看過，確認沒看過書的人看得懂，才准跑 A2。**
     （2026-12-29 更正：原本這裡只列到圖解，投影片被排到第 6 步，
     跟架構投影片 `docs/deck/slides/flow.html` 畫的相反。以那張圖為準。）
     讀的時候要順手記下**書的比喻系統**與**書自己講的流程**，寫進 `map.md`——
     做投影片一定會用到，事後回頭挖等於重讀一次。
   - **A2 萃取**（給 agent 用）：cangjie-skill 跑階段 0、1、1.5、2、3、4
     （**1.6 和 5 故意跳過**，因為我們不要單書 skill）
2. 階段 1.5 分流完要停下來，把通過／參考／待查／淘汰四類給使用者看
3. 把卡掛進 `domains/<領域>/domain.yaml`，任務從書裡長出來（見規則 8）
4. 重算 `coverage.md`：四種缺口 `claimed-not-covered` / `card-orphan` /
   `single-source` / `conflict`，每種附證據
5. 重新編譯 `skills/<領域>/`，版本 +1，CHANGELOG 寫明哪本書帶來哪個改變、
   **以及這批卡的驗證狀態**。用 `make-skill` 編——卡編進去還不算出貨，
   **人要問得動它才算**
6. 更新 README，以及**既有投影片會過期的那幾頁**
   （這本書的投影片在第 1 步的 A1 就做完了，這裡是跨書的架構投影片）
7. 跑 `./test/run.sh`，全過才算完成
