# 大家到底怎麼做？（2026-12-29，調查 34 個公開來源）

**使用者的問題**：
> 「我希望整個 skill 有個中心思想，像投影片那一頁，給沒看過書的人知道這本書在講什麼。
> **以那個為出發點，把卡片塞進每一個步驟、每一個大方塊裡。**
> 你去確認一下別人有沒有做這一項。」

**調查方式**：分兩輪。
- **第一輪**（讀 22 個網址）：找**「書 → skill」的專案**，拿到 **10 個**
- **第二輪**（讀 24 個來源 ＋ 6 組 GitHub 程式碼搜尋）：找**「skill 該怎麼組織」的慣例**

**合計 34 個來源。** 被網路擋掉的見文末。

---

# 🔴 第二輪的結論先講：**你要的做法真的存在，而且在生產環境裡**

第一輪我回報「十個來源零個做到」——**那是因為第一輪只查「書 → skill」的專案。**
第二輪查「skill 怎麼組織」，**找到了兩個正在用這個做法的生產 skill**：

### 例一：Apache 孵化器的 `concierge/SKILL.md`

它的**第一節**（在任何路由之前）逐字是：

> **## The one distinction that matters most**
> 「Before anything else, decide which kind of question this is: **Normative** ... **Empirical** ...
> **Mixed — most real questions.** ... The classic failure is answering a normative question
> with statistics... **Notice which one you are doing.**」

**然後**才是 `## Who is asking`（四種提問者）、`## Routing`（九條路由）、
`## Handoffs`（什麼時候該換別的 skill 接手）。

**而且它對缺口的處理跟我們一樣**：
> 「Missing tools are a **coverage gap in the answer, not a reason to guess.**」

### 例二：Metabase（真實產品的 repo）的 `fe-modularization/SKILL.md`

> 「The module is the unit of blast radius...
> **Every decision here serves one goal**: make the file locations tell the truth about
> who owns what and who may depend on whom.」

**然後**是 `## Hard rules`（先檢查這些）、`## The model`、再來才是：

> **## Deciding where code lives（apply in order; first decisive test wins）**
> 1. Who owns the concept? …　2. Consumer-tier check. …　3. Only four legitimate fixes …

🔴 **這就是你說的「中心思想放最上面，然後把東西掛在每一步底下」。**
**它不是我們發明的，是已經在跑的做法。**

### 第二輪調查者的原話

> 「**The best examples put a stated organizing idea ABOVE the router.**
> The router dispatches; **the thesis constrains every branch.**
> This is the pattern the caller is describing, and it **does exist**
> — in Apache's concierge and Metabase's fe-modularization.」

---

# 🔴 第二個大發現：「每一塊都掛得上嗎」**有現成的檢查工具**

第一輪我回報「十個來源零個檢查孤兒」。第二輪找到**兩個獨立的 linter 在做這件事**：

| 工具 | 規則 |
|---|---|
| `sqs-skills`（107 條規則） | **`ST005 — Orphan file`**：「Nothing links to it.」 |
| `skill-lint` | **「Unreferenced reference file」**：references/ 裡沒被提到的檔**永遠不會載入** |
| `addyosmani/agent-skills` | **CI 閘**：`sync-shared-references.js --check`，連結失效或沒被連到就 fail |

🔴 **而 `sqs-skills` 對「為什麼要查」的描述，完全命中我們的狀況**：

> 「A skill loads in two stages: `SKILL.md` first, then its references through the links inside it.
> **When a link breaks, nothing crashes and nothing complains.**
> The agent silently skips the step, and the only symptom is that
> **the work came out worse than usual, with no explanation.**」

**Anthropic 官方文件也有這條**，但是當成觀察法則不是自動檢查：

> 「**Ignored content**: If Claude never accesses a bundled file,
> it might be unnecessary or **poorly signaled in the main instructions**.」

---

# 第三個發現：路由**必須有兜底**

每一個成熟的路由器都有明確的預設出口：

| 專案 | 兜底那一列 |
|---|---|
| `yann-lauwers/skills` | `| None of the above | references/quick-reference.md, **naming the closest row** |` |
| OpenAI 的 `sora` skill | `**Otherwise → create**` |

> 「the agent must **say which row was closest** rather than silently guess.」

**我們的 SKILL.md 有兜底入口，但要確認編出來的版本真的有。**

---

# 第四個發現：🔴 有實證數據，而且不好看

從一篇論文（透過兩個 linter 的文件轉引，arxiv.org 被這個環境擋住）：

| 問題 | 盛行率 |
|---|---|
| **沒有驗證步驟** | **69%** |
| 流程寫成一整塊散文（沒有分步） | **32%**（238 個市集 skill） |
| 缺範例 | 34% |
| 缺範本 | 25% |

另一份（55,315 個公開 skill）：
- **26.4% 完全沒有路由描述**
- 🔴 **超過 60% 的本體內容是不可執行的**

還有一個最值得記的：
> 「curated skills 讓平均通過率**提升 16.2 個百分點**；
> 🔴 **模型自己寫給自己的 skill，平均沒有效益（-1.3）。**」

**以及一個警告**：
> 「skills authored against one model's execution failures can leave a stronger model
> performing **worse than with no skill at all**.」
> （針對某個模型的失敗寫的 skill，換到更強的模型可能**比完全沒有 skill 還糟**。）

---

# 第五個發現：官方的硬性規矩

| 規矩 | 出處 |
|---|---|
| **SKILL.md 主體 500 行以內** | Anthropic 官方 |
| 🔴 **引用只能一層深**——「Keep references one level deep from SKILL.md」 | Anthropic 官方。理由是機制面的：**巢狀引用的檔案 Claude 可能只讀一部分** |
| 超過 100 行的參考檔要加目錄 | Anthropic 官方 |
| **先寫評測再寫文件**——「Create evaluations BEFORE writing extensive documentation」 | Anthropic 官方 |

**我們的 `CLAUDE.md` 已經有 500 行那條。** 「一層深」那條要查。

---

# 路由器這個形狀有多普遍（GitHub 程式碼搜尋）

| 在 `SKILL.md` 裡搜 | 命中 |
|---|---|
| `"decision tree"` | **150,272** |
| `"Routing table"` | 33,408 |
| `"## Routing" "references/"` | 32,864 |
| `"| Task | Approach |"`（Anthropic 自己的 pptx/docx 格式被抄） | 3,680 |

**（GitHub 的全文搜尋很寬鬆，這些數字只能當「很普遍」看，不是精確普查。）**

---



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

**第二輪讀到的 24 個來源**（找「skill 該怎麼組織」）：

*官方文件*
- [Anthropic：Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)　← **最有用的一份**
- [Anthropic Engineering：Equipping agents with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
- [`anthropics/skills`](https://github.com/anthropics/skills) 的 README、`skill-creator`、`pptx`、`docx`

*🔴 有「中心思想在路由之上」的生產 skill*
- [`apache/incubator` 的 `tools/concierge/SKILL.md`](https://github.com/apache/incubator)
- [`metabase/metabase` 的 `.claude/skills/fe-modularization/SKILL.md`](https://github.com/metabase/metabase)
- [`oracle/skills` 的 `graal/SKILL.md`](https://github.com/oracle/skills)（純路由，**每個葉子都在表裡，結構上不可能有孤兒**）
- [`JetBrains/skills` 的 `sora/SKILL.md`](https://github.com/JetBrains/skills)（OpenAI 寫的，**決策樹 ＋ 工作流並列**）

*🔴 孤兒檢查*
- [`letsloose501/sqs-skills`](https://github.com/letsloose501/sqs-skills)（107 條規則，`ST005 — Orphan file`）
- [`himself65/skill-lint`](https://github.com/himself65/skill-lint)（Unreferenced reference file）
- [`skillland-io/skill-validator`](https://github.com/skillland-io/skill-validator)
- [`dndungu/agent-skills` 的 `lint/SKILL.md`](https://github.com/dndungu/agent-skills)

*寫 skill 的方法論*
- [`obra/superpowers`](https://github.com/obra/superpowers)（含 `writing-skills`、`flowcharts.md`、`discovery.md`）
- [`addyosmani/agent-skills`](https://github.com/addyosmani/agent-skills)（含 `docs/skill-anatomy.md`、`using-agent-skills/SKILL.md`）
- [`e9tgldr/skill-router`](https://github.com/e9tgldr/skill-router)
- [`yann-lauwers/skills` PR #38](https://github.com/yann-lauwers/skills)（把 SKILL.md **砍到只剩路由表**）
- [一篇踩到路由互搶觸發的實作紀錄](https://dev.to/fonecc)
- `agent-sh/agnix`、`NeoLabHQ/context-engineering-kit`（查過，沒提到這些主題）

**網路擋掉、只拿到搜尋摘要或轉引的**：
`arxiv.org`（那幾個盛行率數字是**透過兩個 linter 的文件轉引的**，沒讀到論文原文）、
`simonwillison.net`、`marcuyyy.com`、builderhustle.com、pierresabbagh.com、
genaiuniversity.com、x.com、substack.com、skillvault.md、mcpmarket.com。

**一個失效的連結**：`dotagent-ai/awesome-claude-skills` 已 404。

**另有一批抽驗與一致性的研究**，見 [`../verification/METHOD-sampling.md`](../verification/METHOD-sampling.md)。
