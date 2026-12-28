# 大家到底怎麼做？（2026-12-29，調查 10 個公開來源）

**使用者的問題**：
> 「我希望整個 skill 有個中心思想，像投影片那一頁，給沒看過書的人知道這本書在講什麼。
> **以那個為出發點，把卡片塞進每一個步驟、每一個大方塊裡。**
> 你去確認一下別人有沒有做這一項。」

**調查方式**：讀了 22 個網址，其中 **10 個是真正在做「書 → skill」的專案**。
另有四個網站被這個環境的網路擋掉（見文末）。

---

## 🔴 直接回答：這一項，十個來源裡**沒有一個**做到

### 關於「骨架」

| 來源 | 有沒有中心骨架 | 骨架是什麼 |
|---|---|---|
| **S1** runyuan-wang/book-to-skill-distillation | ✅ **有，而且明確** | 🔴 但那是 **agent 的任務路由器**，不是**書自己的流程** |
| **S2** virgiliojr94/book-to-skill（41.2k 星） | ⚠️ 半套 | **索引**（主檔 ＋ 章節索引 ＋ 主題索引），**不是流程** |
| **S3** aairom/book-to-skill-test | ❌ | 同 S2 的版面，沒有路由邏輯 |
| **S4** dev.to 的拆解文 | ❌ | 稱主檔為「master index」，沒有流程 |
| **S5** DamiMartinez/book-skills（10 本書） | ❌ **平的** | 一本書一個 SKILL.md，列 3–8 個核心概念 |
| **S6** DjNero11/peter-lynch-skill | ✅ 有 | 🔴 但那是**它自己的研究流程**，不是書的流程 |
| **S7** paulip114/sre-practice-skills（兩本 SRE 書） | ❌ **平的** | 8 個 skill 各自一個資料夾，沒有總路由 |
| **S8** HN 討論串 | ❌ | 只有概念，沒有實作 |
| **S9** mym0404/book-studio-template | ❌ | 那是把 PDF 變成閱讀網站，不是 skill |
| **S10** habedi/dcc-skill | ❌ | 骨架是 CLI 的指令集，不是流程 |

🔴 **沒有任何一個是「以書自己講的流程當骨架，把抽出來的東西掛上去」。**

**而且 S1 還明確反對照章節排**：
> **「Do not mechanically mirror chapters.」**（不要機械地照抄章節結構）
> 「Keep SKILL.md as the stable router.」

### 關於「每一塊都掛得上嗎」（孤兒檢查）

> 🔴 **「none of the 10 documents a check that every extracted piece is reachable from the structure」**
> **十個來源，沒有一個檢查「每一塊東西從入口到不到得了」。**

最接近的兩個，查的也不是這件事：
- **S1** 的 `GRAPH.md` 只**寫了一條原則**說來源圖負責可達性，**沒有任何腳本或欄位去驗**
- **S2** 的 `ground_check.py` 查的是**別的事**：主張的詞有沒有落在它宣稱的章節範圍內、
  「N 項（a、b、c）」的數字跟清單對不對——**不查「每一章有沒有從主檔連得到」**

---

## 二、順序：兩派，而且 S1 跟使用者要的相反

| 派別 | 誰 | 做法 |
|---|---|---|
| **摘要優先** | S2、S3、S4 | 抽文字 → **每章摘要** → 術語表 → **主檔最後寫** |
| 🔴 **地圖優先** | **S1** | **「Build a source map, not a running summary」**（建來源地圖，不是流水摘要） |
| **直接手寫** | S5、S6、S7、S10 | 人讀完自己寫，沒有管線 |

**S1 的完整順序**：定邊界 → 勘查來源 → 還原結構 → 抽文字／OCR →
**建來源地圖** → 共用核心 → 拆成路由專家 → 平行改寫 → 對帳 → **漏網掃描** → 回寫快取

---

## 三、驗證：🔴 **沒有一個量測答案正確率**

> **「No project measures answer accuracy.」**

| 來源 | 驗證做了什麼 |
|---|---|
| **S2**（最多） | CI 上 1,200+ 個 pytest、六種宿主的格式驗證、提示注入掃描、接地檢查（exit 0/1/2）、token 量測 |
| | 🔴 **但它自己承認：「Answer accuracy is not measured yet.」** |
| | 🔴 **而且 24–51 倍的 token 省量是估的**：「book-to-skill side assumed at ~5,000 tokens, **not measured**」 |
| **S1** | 8 項驗收清單 ＋ 3 行檢查表 ＋ 漏網掃描清單。**沒有列出任何結果** |
| **S5** | 純手動：「Test it in a real conversation and tune the description if it doesn't trigger」 |
| **S6/S7/S10** | 在讀到的檔案裡**沒有自動化測試** |

### 所以我們在驗證這一塊，做得比十個來源都多

| | 我們 | 他們 |
|---|---|---|
| 真人案例的多輪對話實測 | **16 個案例、19 份逐字稿** | ❌ 零 |
| 獨立裁判判決（裁判必須讀卡原文） | **14 份** | ❌ 零 |
| 盲測（另一個 agent 只看卡不看書） | ✅ | ❌ 零 |
| 自動化檢查 | 171 條 | S2 有 1,200+（但查的是格式與接地，不是答得對不對） |
| 🔴 **答案正確率** | **有量**（PASS 數／判決數） | 🔴 **全部沒量** |

---

## 四、對照我們自己：使用者要的那套骨架，反而是最完整的

| 骨架 | 掛得住幾張卡 |
|---|---|
| 🔴 **四格循環**（投影片第 3 頁，使用者指的那個） | **26 / 26** ✅ |
| 主線流程 0–8（現在 skill 在用的） | 16 / 26 |
| 主線 ＋ 路由表 | 24 / 26 |

**詳細盤點見 [`spine-audit.md`](./spine-audit.md)。**

---

## 五、所以我的判斷

| 問題 | 答案 |
|---|---|
| 別人有以「書自己的流程」當骨架嗎 | 🔴 **十個來源，零個** |
| 別人有檢查「每一塊都掛得上」嗎 | 🔴 **零個** |
| 別人的順序是什麼 | **分兩派**：摘要優先（S2）vs 地圖優先（S1），各有道理 |
| 我們的驗證落後嗎 | **沒有，反而領先**——十個來源都沒量答案正確率 |
| 使用者要的做法有人做過嗎 | **沒有。但那不代表它錯**——它要解的「孤兒卡」問題，S1 也承認存在，只是沒解 |

---

## 來源清單

**讀到的 10 個專案**：
1. [runyuan-wang/book-to-skill-distillation](https://github.com/runyuan-wang/book-to-skill-distillation)（含 `SKILL.md`、`ROUTING.yaml`、`GRAPH.md`、方法論與檢查表）
2. [virgiliojr94/book-to-skill](https://github.com/virgiliojr94/book-to-skill)（含 `how-it-works.md`、`architecture.md`、`ground_check.py`）
3. [aairom/book-to-skill-test](https://github.com/aairom/book-to-skill-test)
4. [dev.to 的深度拆解](https://dev.to/aairom/turning-books-into-actionable-agent-skills-a-deep-dive-into-book-to-skill-and-docling-1i52)
5. [DamiMartinez/book-skills](https://github.com/DamiMartinez/book-skills)
6. [DjNero11/peter-lynch-skill](https://github.com/DjNero11/peter-lynch-skill)
7. [paulip114/sre-practice-skills](https://github.com/paulip114/sre-practice-skills)
8. [HN：用經典開發書引導 AI agent](https://news.ycombinator.com/item?id=47086756)
9. [mym0404/book-studio-template](https://github.com/mym0404/book-studio-template)
10. [habedi/dcc-skill](https://github.com/habedi/dcc-skill)

**網路擋掉、只拿到搜尋摘要的**：builderhustle.com、pierresabbagh.com、genaiuniversity.com、
x.com（Ruben Hassid 的五分鐘流程）、substack.com、skillvault.md、mcpmarket.com。

**另有一批抽驗與一致性的研究**，見 [`../verification/METHOD-sampling.md`](../verification/METHOD-sampling.md)。
