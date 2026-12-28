# 別人怎麼把一本書做成 skill（2026-12-29 調查）

**查了什麼**：公開的「書 → skill」工具，它們的流程、停在哪裡問人、怎麼驗證。
**查到的主力對象**：[`virgiliojr94/book-to-skill`](https://github.com/virgiliojr94/book-to-skill)
（讀了它的 `SKILL.md`、`GENERATION.md`、`docs/architecture.md`）
＋一個[同名的 fork](https://github.com/sear0716/BookToSkill)（版本較舊，沒有驗證那一段）。

> **查不到的部分要說**：另外六個來源（兩篇部落格實作紀錄、X 上的五分鐘流程、
> 兩個 skill 目錄站、一份教學）**這個環境的網路擋掉了**，只拿得到搜尋摘要，沒讀到全文。
> 下面凡是只有搜尋摘要支撐的，都標了「（僅摘要）」。

---

## 一、它的流程：**摘要先寫，SKILL.md 後寫**

| 步 | 做什麼 | 產出 |
|---|---|---|
| 0–1 | 檢查輸入；已經有同名 skill 就問「更新／驗證／重跑」 | — |
| 1.5 | **問人**：技術書還是文字書？（決定用哪個抽文字工具） | — |
| 2 | 抽純文字 | `full_text.txt`＋`metadata.json`（含每個來源的 sha256、章節行號範圍） |
| 2.5 | **問人**：顯示頁數、字數、token 與預估費用，等確認 | — |
| 2.6 | 書超過約 5 萬 token 就改用 grep／sed 片段讀，不整本重讀 | — |
| 3 | 讀前 8,000 字找書名、作者、章節、主題 | （「analyze only」模式在這裡**印報告給人看就停**） |
| 4–6 | **問人**：這個 skill 要幹嘛？叫什麼名字？建資料夾 | — |
| **7** | 🔴 **每章寫一份摘要** | `chapters/chNN-<slug>.md` ＋ `grounding.json` |
| 8 | 產出術語表、模式表、速查表 | `glossary.md`／`patterns.md`／`cheatsheet.md` |
| **9** | 🔴 **才寫主檔 SKILL.md** | `SKILL.md` |
| 9.5 | 安全掃描 | — |
| 9.5b | 🔴 **接地檢查**（見下） | — |
| 10 | 寫 `provenance.json`（來源 sha256），刪暫存 | — |
| 11 | 選擇性發佈到 GitHub，**第三方版權書強制 private** | — |

**設計原則第 5 條原文**：
> **「Never raw text — always synthesize, summarize, extract signal from the source」**

**這跟我們的「A1 先跑、A1 的產出餵給 A2」是同一件事。**

---

## 二、🔴 最值得學的一樣：`grounding.json` ＋ `ground_check.py`

**它把「可追溯」做成了機器可以自動查的東西。**

1. 寫完每章摘要後，產生一份 `grounding.json`，裡面有：
   - `chapters`：每一章在原文裡的**起訖行號**
   - `claims`：每一條具體主張，**附它用到的詞**
2. `ground_check.py` 拿 `grounding.json` 去對 `full_text.txt`，
   檢查**每條主張是不是真的落在它宣稱的那一章的行號範圍內**
3. **exit 1 = 有主張接不到地**。規定：回去**對照原文**改那一章再重跑，
   而且 🔴 **「絕不准改 `grounding.json` 來藏掉問題」**
4. **沒過不准發佈**

**我們的狀況**：`CLAUDE.md` 規則 4 要求「每個 capability 都要能指回某張卡」，
`test/` 也查得到卡在不在——**但沒有任何東西自動查「卡講的那句話，真的在它說的那一章裡嗎」。**

---

## 三、安全掃描：我們完全沒有

`scan_generated_skill.py` 掃生成出來的 skill，找這些東西：

> **「instruction-override phrases, model-control tags, residual invisible Unicode,
> authority-widening frontmatter, and exfiltration-shaped content」**

白話：**書的文字裡可能藏著指令注入**，抽成 skill 之後就會被 agent 當指令執行。
它還在抽文字那一步就清掉零寬字元與 Unicode tag 字元。

**找到問題時**：掃描只報「哪一條規則、哪個位置」，**不印出命中的內容**，
而且必須**停下來請人看**，不准自己默默改寫。

---

## 四、它怎麼講「書裡沒有的事」

`SKILL.md` 有一節叫 **Scope & Limits**：

> 「This skill covers the book content only... For topics beyond this book,
> check related skills or ask the agent directly.」

另外兩條很具體：
- **圖片掉超過 5 張，要把「有 N 張圖沒讀到」寫出來**
- 書裡本來就沒有實作範例的章節，**要在 Core Idea 講明沒有，然後省略那一節，不准硬湊**

🔴 **最像我們「誠實標記」的一條**：
它的 Search & Read 模式因為不存原文，接地檢查跑不了，所以規定**必須寫這句話**：

> 「The fidelity check against the source text (Step 9.5b) **did not run**,
> because Search & Read does not store the source text.」

**沒驗就要明講沒驗。**

---

## 五、它的尺寸規矩（我們用行數，它用 token）

| 檔案 | 上限 |
|---|---|
| `SKILL.md` 主體 | **約 4,000 token**，而且**重點要放前面**——「compaction truncates from the end」 |
| └ 其中核心框架 | 約 2,000 token |
| 每章摘要 | 看書的類型與深度：**800–1,200**（文字書／查閱）到 **2,000–3,000**（技術書／研讀） |
| 術語表 | 1,500 token |
| 模式表 | 2,000 token |
| 速查表 | 1,200 token（它自己說這份是「**最有鑑別度的一層**」） |

---

## 六、🔴 它們**沒有**而我們有的

| 我們有 | 它們 |
|---|---|
| **真人案例的多輪對話實測**（16 個案例、19 份逐字稿、14 份獨立裁判） | ❌ 兩個實作都只有格式檢查與接地檢查，**沒有「人問得動嗎」的測試** |
| **缺口清單**（四種缺口，空的那格決定下一本讀什麼） | ❌ 只有一句「超出本書請問別的」。**查不到任何工具記錄「書沒涵蓋什麼」**（僅摘要） |
| **跨書組裝**（一張卡可被多個領域引用） | ❌ 一本書一個 skill，不跨書 |
| **衝突保留**（兩本書講相反的，兩邊都留） | ❌ 沒有這個概念 |
| **盲測**（另一個 agent 只看卡不看書） | ❌ 沒有 |

**所以不是我們落後**——**驗證那一塊我們做得比它們多**，
缺的是**它們已經自動化、而我們還靠人看的那兩件事**（接地檢查、安全掃描）。

---

## 七、結論：要不要重做第一本書

**不用重做。** 三個理由：

1. **順序問題不影響卡的來源**。卡是從 16 份原始書稿抽的，不是從投影片抽的。
   業界工具的每章摘要也是**直接讀原文**寫的（Step 7 讀 `full_text.txt`），
   **摘要先寫的用處是「SKILL.md 有章節可以指」，不是「卡只能從摘要抽」。**
2. **它們也沒有「人審完才抽」這一關**。兩個實作的問人點全都在**生成之前**
   （選類型、確認費用、取名字），**沒有一個停下來讓人審生成出來的內容**。
   我們的階段 1.5 分流給人看，已經比它們多一關。
3. 🔴 **重做會讓既有的驗證證據全部作廢**。19 份逐字稿、14 份裁判判決都是對**現在這 26 張卡**
   跑出來的；卡一換，那些判決就對不上了。

**該補的是這三件，都不用重抽卡**：

| # | 補什麼 | 學自 | 為什麼值得 |
|---|---|---|---|
| **1** | **接地檢查自動化**——每張卡的主張要能對回它宣稱的那一章 | `ground_check.py` | 我們現在只查「卡在不在」，沒查「話對不對得上章」 |
| **2** | **安全掃描**——抽出來的東西裡有沒有指令注入、隱形字元 | `scan_generated_skill.py` | **完全沒有**。書的文字直接進 skill，agent 會當指令讀 |
| **3** | **來源 hash**——`PROVENANCE.md` 記來源檔的 sha256 | `provenance.json` | 現在只記檔名，換了檔案看不出來 |

**下一本書照原本的順序做**：讀完 → 筆記 → 骨架 → 章節圖解 → 投影片 → **才 A2 抽卡**。

---

## 八、🔴 skill 有沒有「中心思想」：查到的共識是**要有**

**查到的共識**：主檔應該是一個**路由器**，不是一本摘要。

| 說法 | 來源 |
|---|---|
| 主檔是「**thin sparse router**，agent 載入的第一個檔」 | [book-to-skill-distillation](https://github.com/runyuan-wang/book-to-skill-distillation) |
| 🔴 **「references should be split by decision: one file per decision, not one file per source」**（一個檔對一個**決策**，不是一個檔對一個**來源**） | [Claude Code skills 指南](https://felipefontoura.com/articles/how-to-create-claude-code-skills/) |
| 🔴 路由還要決定**什麼時候不要講話**——「a router that also decides **when to stay silent**」 | [agent memory 論文](https://arxiv.org/html/2607.14390v1) |
| 「distillation is not compression」——留的是**原則、判準、驅動選擇的例子** | 同上指南 |

### 我們現在的狀況：有，而且是兩層

`skills/startup/SKILL.md` 的骨架：

```
① 先對位：使用者說什麼，翻哪張卡      ← 路由表
② 用卡之前，先跑這四道關              ← 🔴 什麼時候不要講話
   第一關　這張卡排不排除他？
   第二關　這一句是書說的，還是我們補的？
   第三關　書裡有多少？按這三檔回答
   第四關　說得出是哪一張
③ 主線流程 0–8                        ← 書自己講的流程（從 map.md 來）
```

**所以不是「看到什麼答什麼」。** 而且第 ② 層正好是論文說的
「a router that also decides when to stay silent」。

### 🔴 一個我們做得比它們對的地方

| | 檔案怎麼命名 |
|---|---|
| **它們** | `chapters/ch05-xxx.md`——**照書的章號**（指南稱為 archive-style） |
| **我們** | `pain-cost-test.md`、`ship-it-first.md`——**照它支援的決策** |

指南明講後者才對：**「one file per decision, not one file per source」**。

---

## 來源

**讀到全文的**：
- [`virgiliojr94/book-to-skill`](https://github.com/virgiliojr94/book-to-skill)（`SKILL.md`／`GENERATION.md`／`docs/architecture.md`）
- [`sear0716/BookToSkill`](https://github.com/sear0716/BookToSkill)（較舊的 fork）

**只拿到搜尋摘要的（網路擋掉全文）**：
- [`runyuan-wang/book-to-skill-distillation`](https://github.com/runyuan-wang/book-to-skill-distillation)——改寫成 agent 可呼叫的形式（router、決策樹、檢核表、驗證關卡）
- [`alirezarezvani/claude-skills`](https://agent-skills.md/skills/alirezarezvani/claude-skills/book-to-skill) 版——有 `book_skill_validator.py` 與版權閘
- [Book Note Extractor](https://mcpmarket.com/tools/skills/book-note-extractor)——**目標不同**：保留逐字引用與框架名稱，不做蒸餾
- [Ruben Hassid 的五分鐘流程](https://x.com/rubenhassid/status/2051602805644022228)——選書先測「能不能寫成編號步驟」；寫完用 5 種問法測會不會觸發、3 個無關問題測會不會亂跳；大書拆成兩個 skill（一個診斷、一個產出）
- [一份實作紀錄](https://darbyarollins.substack.com/p/i-turned-a-book-into-a-claude-ai)、[一份教學](https://builderhustle.com/articles/convert-books-to-claude-skills/)（建議每章切 1,200–2,000 字）、[Read skill](https://pierresabbagh.com/resources/have-claude-read-books)（先把筆記存進 library，skill 再從筆記長出來）
- [一篇 DEV 社群的拆解](https://dev.to/aairom/turning-books-into-actionable-agent-skills-a-deep-dive-into-book-to-skill-and-docling-1i52)
