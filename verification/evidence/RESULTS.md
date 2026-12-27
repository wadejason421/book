# 查證結果：15 項逐項

27 輪搜尋、約 240 則來源。每一項標「有幾個來源、可不可靠、有沒有反證」。
**找不到背書的誠實標出來。**

---

## ✅ 有 3 個以上來源背書（12 項）

### 1　三檔規則（夠就推論／一半一半就攤開／沒有就說沒有）　**4 源**

| 來源 | 說什麼 |
|---|---|
| [IEEE 11573952](https://ieeexplore.ieee.org/document/11573952/) | 三選一：直接答／**謹慎答**／拒答。「謹慎回答提供可能有用的資訊，同時明確傳達不確定性」比直接拒答有用 |
| [arXiv 2506.00195](https://arxiv.org/pdf/2506.00195) | 五級分類，**partial compliance 接受度最好**，比直接拒絕減少 50% 以上負面觀感 |
| [programmer.ie](https://www.programmer.ie/books/hallucination-from-first-principles/11-chapter/) | 「**部分答案通常比全有全無的棄答好，因為單一不支撐的子主張不該污染整個回答**」 |
| [arXiv 2611.33428](https://arxiv.org/pdf/2611.33428) | **逐段評**，而且同時追蹤 `unnecessary_withhold_rate`（過度拒答也要測） |

**最後一條要納進來**：不只測「該停有沒有停」，也要測「**不該停卻停了**」。

### 2　60% 當門檻　**3 源，但要修正說法**

- [arXiv 2607.12447](https://arxiv.org/html/2607.12447)：**直接用 60%**（「除非你判斷有至少 60% 的正確機率，否則棄答」），並說這個值是**經驗選的**
- GPT-4o 研究：提高門檻 → 答題正確率 63.7% → 69.1%，棄答率 56.6%
- [promptlabster 2601.07767](https://promptlabster.io/papers/2601.07767/calibrated-confidence-no-strategy-why-llms-don-t-abstain-even-when-they-should)：最佳門檻 = λ/(1+λ)；λ=1.5 ⇒ 60%。而且「**模型本來就常在 60–70% 信心下作答**」

⚠️ **修正**：來源明說「60% 和 70% 是常見的**指示**門檻，不是普世最佳值」。
所以要寫成「**這是一個經驗門檻，不是推導出來的最佳值**」。

### 3　用卡前先讀「不適用」　**4 源，而且源頭是 1984 年**

- **[MYCIN](https://people.dbmi.columbia.edu/~ehs7001/Buchanan-Shortliffe-1984/Chapter-05.pdf)**：contraindication 檢查是一個**在推薦之前就跑的 filter**
  （「確保四環素在骨骼牙齒仍在發育的幼童身上被排除」）
- MYCIN 的 FINDOUT：**預先評估規則的條件，為假就標記規則失敗並跳過**
- [專利 WO2003003273A2](https://patents.google.com/patent/WO2003003273A2/en)：檢查禁忌症後才接受治療建議
- 企業知識管理專利：**分開的規則**推論「公式適不適用」與「禁忌條件成不成立」

**這是專家系統 40 年前就有的設計，不是我發明的。**

### 5　規則要配程式檢查　**4 源**

- [arXiv 2607.08028](https://arxiv.org/pdf/2607.08028)：做了 ablation 比較 **prompt-only vs code-owned enforcement layer**
- [agentautopsies](https://agentautopsies.substack.com/p/every-guardrail-we-built-was-made)：「prompt 層的護欄**全部仰賴同一個模型**去執行」
- [codefarm](https://codefarm.in/guides/system-design/06-gen-ai-systems/guardrails-output-validation)：prompt 是 guidance 不是 enforcement
- 加上前面查到的 [arXiv 2511.11500](https://arxiv.org/html/2511.11500v1)：前沿模型**幾乎從不棄答，即使明確警告會被重罰**

⚠️ **反面警告**（[RLOps survey](https://arxiv.org/pdf/2611.23357)）：程式檢查器只有在「**它自己跑對、驗收標準符合任務、而且 policy 不能竄改 verifier**」時才可靠。

### 6　裁判只判三件事（判準數量 3–7）　**4 源**

- 「超過七個維度會讓 judge 表現下降」（vendor blog，**rule of thumb 無實驗**）
- [arXiv 2606.08625](https://arxiv.org/pdf/2606.08625)：rubric 維度越多，**維度之間的干擾路徑越多**
- 據稱來自 Anthropic 工程團隊：**每個維度用獨立的裁判分開評**
- **最重要**：「**criterion clarity（判準能多明確地被評估）才是裁判一致性的主要驅動力**」——清晰度比數量重要

### 7　判 pass/fail 不打分數　**3 源**

- [Microsoft 實測](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/evaluating-ai-agents-can-llm%E2%80%91as%E2%80%91a%E2%80%91judge-evaluators-be-trusted/4480110)：Likert 跟人一致 **60–70%**，binary **89–93%**
- [BinEval arXiv 2606.27226](https://arxiv.org/html/2606.27226v1)：拆成原子 yes/no，在 SummEval 上**勝過單一整體分數也勝過單一 yes/no**
- [Prosa arXiv 2605.01630](https://arxiv.org/pdf/2605.01630)：rubric 評成獨立 YES/NO 再彙總

⚠️ **限制**：「binary 最適合**具體、可查核**的判準，**主觀品質抗拒拆解**」。
我的三條都是可查核的（有沒有用到某張卡、卡裡有沒有排除、有沒有標明），**不是主觀品質**，所以適用。

### 8　跑之前先封答案　**3 源**

- [PNAS 預註冊革命](https://www.pnas.org/doi/10.1073/pnas.1708274114)：在觀察結果前定義問題與分析計畫是有效對策
- [UX research](https://uxpsychology.substack.com/p/when-stakeholders-say-we-knew-that)：寫下預測能減少後見之明偏誤
- [chartcoach](https://chartcoach.dev/guidelines/show-prior-expectations-separately-from-outcomes/)：「**如果先前的預期和結果被合併回一個摘要，後見之明就回來了**」

### 10　停止條件＝新案例不帶出新類型　**4 源，而且有可操作的規則**

- [Hennink et al.](https://escholarship.org/content/qt2q0136v7/qt2q0136v7_noSplash_55041ffc42fa99e82f2f4f1e5265288d.pdf)：
  **code saturation 9 次、meaning saturation 16–24 次**（這兩個不一樣！）
- Guest et al. 2006：主題飽和在**第 12 次**
- 操作化的規則：「初始樣本 10 個，停止標準是**連續三個沒有新主題**」
- ⚠️ **Braun & Clarke 的批評**：飽和適合 coding-reliability 取向，不適合詮釋性分析

**這一項改變了我的計畫**：「知道有哪些失敗類型」（code）約 9 個案例，
「真正理解為什麼這樣失敗」（meaning）要 16–24 個。**我們只有 1 個，連第一關都還很遠。**

### 11　修規則不修個案　**4 源，軟體工程有整個研究領域**

- [Smith et al. FSE'15](https://people.cs.umass.edu/~brun/pubs/pubs/Smith15fse.pdf)「Is the Cure Worse Than the Disease? Overfitting in Automated Program Repair」
- [The Undecidability of Overfitting in APR](https://dl.acm.org/doi/10.1145/3786582.3786802)：對 test-driven 工具**大致無法避免**
- [On Reliability of Patch Correctness](https://xin-xia.github.io/publication/icse192.pdf)：**要用獨立的測試套件**評估
- [Root-Cause-Driven](https://arxiv.org/pdf/2605.04251)：明確區分 **root-cause fix vs symptom fix**

### 12　人設來自真人貼文　**4 源，但有一個殘酷的發現**

- [RealUserSim](https://arxiv.org/pdf/2605.20204)：從真實 log 抽行為剖面，7,275 個可執行剖面
- **[ICML 2026 Persona Fidelity Gap](https://icml.cc/virtual/2026/75683)：接地的人設大幅縮小分布距離，
  但對真實使用者**仍只有 4.6%–9.4% 的 coverage**。
  「**item-level 分數看起來很好，掩蓋了這個崩塌。**」**
- [MatrAIx](https://matraix.ai/research/survey-from-personas-to-simulated-users.html)：該用「**適不適合這個目的**」判斷，不是「像不像人」
- [AgentPersonaBench](https://arxiv.org/pdf/2610.04379)：要測人設有沒有真的在驅動行為

**所以即使人設來自真人，它仍然只覆蓋真實使用者的一小部分。** 這要寫進每份報告。

### 13　裁判要能讀原檔　**4 源，而且差距驚人**

- **[ASD arXiv 2612.41116](https://arxiv.org/pdf/2612.41116)：裁判沒有原始論文時只通過 **4.9%** 的參考答案；
  有原文時 **52.5%**。**
- [arXiv 2610.15938](https://arxiv.org/pdf/2610.15938)：**只給參考答案不夠，要給完整原文**
  （「單獨使用時，參考答案不比盲判好」）
- [arXiv 2601.07506](https://arxiv.org/pdf/2601.07506)：裁判**不一定真的用了**參考——換掉參考答案，判決不一定跟著變
- [Braintrust](https://www.braintrust.dev/articles/what-is-llm-as-a-judge)：沒有參考脈絡的事實查核是最常見的失敗

**P1 那一輪抓到真缺陷，正是因為裁判能讀 repo 原檔。這不是運氣。**

### 14　人當最後一層　**3 源，而且有一條關鍵警告**

- 「senior reviewer 解決審查者之間的分歧」
- **「LLM rater 可能跟被研究的 LLM judges **共享失敗模式**，所以它跟人類標註者的一致
  **不是獨立性的證據**」——一個 LLM adjudicator 不能驗證一個 LLM judge**
- 「如果第二個審查者看得到第一個的標籤，你測的是**從眾**，不是一致」

⚠️ **這條對我不利**：我自己也是同一個模型。所以「我當第四層」**不等於獨立驗證**，
只等於「多一次用不同任務框架去看」。這要誠實寫。

### 15　漏答跟答錯分開計　**3 源**

- [arXiv 2510.07083](https://arxiv.org/pdf/2510.07083)：「**以前的 precision 和 recall 方法對這些關鍵錯誤不敏感**」，提出分開的 VITAL metrics
- recall 是針對參考集定義的，所以「什麼算 relevant」要先定義
- 「**哪種錯誤成本高，就決定你 gate 在哪個分母**：假警報→precision，漏掉→recall」

### 4　引用補丁要標明　**3 源**（併入第 5、13 項的證據）

claim-level grounding 的通行做法就是分「supported / partially supported /
contradicted / not in source」四級，而不是只分真假。

---

## ⚠️ 找不到 3 個來源背書的（1 項）

### 9　只跑一回合，不每次跑三回合　**0 個直接來源**

搜尋結果**明說**：「沒有找到直接測量『大部分錯誤出現在對話早期』的研究」。

能找到的只有間接的：

- [TRACER](https://arxiv.org/pdf/2607.03974)：**只看對話的前四分之一，AUC-ROC 已達 .666**——失敗訊號在任務結束前就出現
- AWS：turn 2 的一個早期錯誤會串聯到 turn 3–5，**turn-level 評估能把根因從下游效應中分離**
- 建議的做法是：「**記錄每個對話的第一個失敗輪次，測它的分布**」——這是方法，不是結論

**所以我要改口**：不能說「只跑一回合就夠」。正確的說法是
**「每一輪都記錄第一個失敗輪次，累積夠了再回答『要不要跑三輪』這個問題」**。

而且前面查到多輪確實測得到不同的東西（自我修正、脈絡漂移），只是**成本是單輪的 10–50 倍**。

**修正後的做法**：P2 跑一輪先看，**如果三條判準都過才加第二輪**——
因為第一輪就掛的話，後面兩輪只是在看同一個錯誤延續。
