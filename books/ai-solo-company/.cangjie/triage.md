# 階段 1.5：三重驗證分流

358 條 → 四類。**通過的才做成卡。**

## 判準（先寫死，再逐條套）

| 驗證 | 問什麼 | 不過就是 |
|---|---|---|
| **V1 來源** | 指得回原文的哪一章嗎？ | 淘汰 |
| **V2 可執行** | agent 能照著**判斷或執行**嗎？（有門檻／有步驟／有對照） | 參考 |
| **V3 有用** | 真有人會問到這題嗎？ | 參考 |

**額外兩條**：
- 兩條講同一件事 → 併成一條，留**判準比較具體**的那條
- 書裡只講一半、或跟別處矛盾 → **待查**，不要自己補完

---

## 一、通過（做成卡）：53 張

### ① 目標市場（7 張卡）

| 卡 | 來源條 | 為什麼過 |
|---|---|---|
| `pain-cost-test` | P01+F38+P56 | 三題自測 + 五種代價，可直接問 |
| `telescope-three-checks` | F36 | 三檢查點各有正反對照，判得出來 |
| `three-round-dialogue` | F37+C13+C14 | 60/70/80 分三輪，有兩個完整案例示範 |
| `fifty-people-threshold` | F63+F62+F64 | **50 人門檻**是硬數字 |
| `vpc-adversarial` | F39+F40 | 三輪攻防 + 裝飾品/救命藥對照 |
| `wrong-lane-match` | F27 | 三種錯配，可對位自測 |
| `ai-watertest-three-asks` | F29 | 三個提問各有產出 |

### ② 最小可被否定的假設（18 張卡）

**交付束（6）**：`rejectable-version`（F19+F20）／`harbor-checklist`（F21 三關九題）／
`recoverable-delivery`（F22）／`completion-is-risk`（P23+P26）／
`delivery-today`（F24）／`not-friends-five`（N14）

**溝通束（6）**：`intent-translation`（F32 意圖轉譯）／`boundary-setting`（F32 邊界）／
`dod-definition`（F32 DoD）／`five-fields`（F35）／`mate-quality-three`（F34）／
`adjective-to-condition`（P42+N20）

**試航束（6）**：`lifeboat-loop`（F48 四步）／`fleet-roster`（F48b 五艦）／
`short-voyage-60-80-90`（F48c）／`retreat-condition-first`（F48a）／
`vibe-prototype-8-of-10`（F66+F67+F68）／`seven-day-rhythm`（F49）

### ③ 真實回饋（5 張卡）

`five-stop-signals`（F42）／`five-go-signals`（F43）／
`feedback-classifier`（F41）／`three-outcomes-next`（F23）／`polite-noise`（N24）

### ④ 快速修正（9 張卡）

`two-iron-rules`（F71 重複→自動化／判斷→模板化）／
`ops-skeleton-test`（F72 消失三天還會動嗎）／`four-pillars`（F73）／
`five-min-stations`（F69）／`brain-dump`（F57）／`six-layer-matrix`（F56）／
`red-green-zone`（F58+F59）／`three-capsize-points`（F54）／`version-meeting-3min`（F53）

### 貫穿（9 張卡）

`captain-seat-three-tests`（F17 角色錯位三題）／`three-disorder-traps`（F16）／
`captain-three-questions`（F18）／`position-ladder`（F26 四階梯）／
`one-piece-three-checks`（F28）／`three-stations`（F8+F55）／
`unoutsourceable-20`（F82）／`reserved-five-decisions`（F85）／
`reversibility-checklist`（F102）

### 入口（1 張）／出口（3 張）

`first-domino`（F96+F97+F98）／`restrained-experiment`（F90+F91）／
`three-stops`（F93）／`second-curve-paths`（F89）

### 🔴 格外（不進預設路徑，但仍做卡）

`security-checklist`（F86+F87+F88+N33）——**只在對方自己提到 AI 開發、金鑰、部署、
雲端帳單時才可以用**。卡的 B 段要寫死這個條件。

---

## 二、參考（不做卡，但 skill 可以引用）：168 條

**金句與觀念**，講得對但沒有可操作動作。例如：
P07 船長不是資格是決定／P21 AI 幫你少做錯事／P49 前進不等於進步／
P112 90 天變基本配備／P117 你願意為了什麼選擇不做什麼／P131 行動是最好的思考工具／
P150 判斷是我下的責任是我扛的

**用法**：回答時可以當一句話的收尾，**不能當判斷依據**。

---

## 三、待查：6 條

| 條 | 為什麼待查 |
|---|---|
| F02 三條航線的金額（$50,000×20 等） | 書明說「可替換成自己的目標金額與幣別」，但沒給換算判準 |
| F84 決策密度 80%/7% | 兩個數字加起來不到 100%，中間那段（Vibe Coding）沒給比例 |
| P35 價值密度 | 講了重要性，沒給怎麼算 |
| F63 50 人門檻 vs F66 10 人裡 8 人 | 兩個門檻在不同階段，但書沒說中間怎麼過渡 |
| F78 三層信任階梯 | 只有三層名稱與一句說明，沒有每層的判準 |
| P108 控制規模是最被低估的競爭力 | 沒給「規模失控」的訊號 |

**待查的不做卡**，但要寫進 `coverage.md`。

---

## 四、淘汰：132 條

**三種情形**：
1. **重複**（約 70 條）：同一件事在大綱與章節各出現一次，留章節版
2. **過場**（約 40 條）：章節定位、船長日誌、銜接下一章的句子
3. **太泛**（約 22 條）：「要建立系統」「要有判斷力」這種沒有抓手的話

淘汰的存在 `candidates/` 原檔裡，**不刪**（CLAUDE.md 規則 2：淘汰的不准偷渡回投影片）。

---

## 比對：跟 V1 的 26 張卡差在哪

| | V1 | V3 |
|---|---|---|
| 卡數 | 26 | **53** |
| 怎麼來的 | 全量掃描直接挑 | 全量掃描 → **先分格** → 再挑 |
| 分布 | 事後硬分（①5 ②12 ③2 ④7） | **抽之前就知道哪格厚哪格薄** |
| ③ 真實回饋 | 2 張 | **5 張**（書只有 17 條，但該有的都收了） |
| 格外的卡 | 混在一起，一命中關鍵字就翻出來 | **標出來，B 段寫死使用條件** |
| 貫穿的卡 | 沒有這個概念 | **9 張，不進預設路徑** |
