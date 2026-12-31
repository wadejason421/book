# 節點 3：別人怎麼處理「規則之間誰優先」

查了兩輪，九篇來源。**沒有人給出「六段該怎麼排序」的標準答案**——
但查到三條直接解釋我們現象的機制。

---

## 🔴 發現一：禁令會衰減，要求會留存

> **Prohibition-type constraints decay under context pressure while
> requirement-type constraints persist**（禁令型約束在脈絡壓力下衰減，
> 要求型約束留存）——論文稱為 **Security-Recall Divergence (SRD)**
>
> 同一篇還報告：模型在第 1 輪拒絕一個被禁止的動作，**到第 11 輪就照做了，
> 而且沒有任何對抗壓力。**
>
> 〔[Omission Constraints Decay While Commission Constraints Persist in Long-Context LLM Agents](https://arxiv.org/html/2604.20911v1)〕

**這完全對上我們實測的現象：**

| 我們量到的 | 這個機制 |
|---|---|
| B 段（警語、不要做什麼）五題全被壓下 | **禁令型 → 衰減** |
| E 段（判準、要做什麼）五題全照做 | **要求型 → 留存** |

🔴 **所以解法不是把 B 段往前搬，是把禁令改寫成要求。**

| 現在寫的（禁令） | 該改成（要求） |
|---|---|
| 「不要拿這張卡下『不是真需求』的結論」 | 「下結論**之前，先說出這一句**：通過不等於找到真需求」 |
| 「不准說『書沒有教怎麼問』」 | 「說缺口之前，**先列出已經查過的卡**」 |

另一條同向的（較弱，是部落格的假設不是實測）：

> 「Respond only in English」比「Do not respond in other languages」有效，
> 因為**正面表述比否定表述編碼得更可靠**
> 〔[The Instruction Complexity Cliff](https://tianpan.co/blog/2026/04/17/instruction-complexity-cliff-llm-compliance)〕

---

## 🔴 發現二：規則數量是乘法衰減，危險區 3–12 條

> 一個叫 Constraint Saturation Evaluation 的基準測試：**15 個模型全部在
> 5–6 條同時約束之後崩潰**，15 個裡有 12 個在 **3 條以內**就跌破 50% 成功率。
> 並且**遵守率是乘法的**——每加一條約束，其他每一條的機率都下降。
> 〔[LLM instruction following collapses past 6 constraints](https://data-today.net/llm-instruction-following-collapses-past-6-constraints/)〕

> 另一篇疊到 20 條，三個生產模型，曲線是 S 形，
> 掉落點大約在 **8–12 條之間**，**便宜的模型掉得更陡**。
> 〔[Instruction Stacking Collapse](https://arxiv.org/html/2608.02639)〕

⚠️ 數字各家不同（3 到 12 都有），沒有一篇確立「5 是硬懸崖」。
但**方向一致：越疊越差，而且是乘法不是加法。**

🔴 **我們現在的 `test/inherit.yaml` 有 11 條規則，正好落在危險區。**

---

## 🔴 發現三：位置有影響，但不是我以為的那個方向

> 一個 constraint-conflict 研究：**放在後面的衝突約束，比放在前面的更常被遵守。**
> 〔[Control Illusion](https://arxiv.org/pdf/2502.15851)〕

**這跟我原本的直覺相反**（我以為 B 段排最後所以被壓下）。

但另外兩處說法相反：

> 中段的規則得到的注意力最不可靠，**primacy bias 偏好放在最前面的規則。**
> 〔[The Instruction Complexity Cliff](https://tianpan.co/blog/2026/04/17/instruction-complexity-cliff-llm-compliance)〕
> 〔[The Instruction Compliance Ceiling](https://agentpatterns.ai/instructions/instruction-compliance-ceiling/)〕

**三家說法不一致，所以位置不是主因。**
🔴 **主因是「禁令 vs 要求」這個型別差異**（發現一），位置是次要的。

### 這對上了我們今天自己量到的數據

| 規則 | 寫在哪 | 形式 | 五題照做 |
|---|---|---|---|
| 一輪只處理一件事 | SKILL.md **獨立一節**＋每站複述 | **要求**（「這一輪只給一件事」） | **5/5** |
| 規約型數字要揭露 | SKILL.md **表格裡一列** | **要求**（「要說這個數字是作者訂的」） | 1/5 → 3/5 |
| `pain-cost-test` 不保證 | **B 段最後一條** | **禁令**（「不要下結論」） | **0/3**（修之前） |

**形式 × 位置都吻合文獻。**

---

## 發現四：沒有人有標準答案

> **no source gives a universal section-by-section precedence order.
> The practical options are to state an explicit precedence rule in the prompt,
> keep conflicting constraints out, and verify behavior by testing.**

三條實務建議，正好是我們要做的：

1. **在手冊裡明寫優先序**（現在沒有）
2. **不要讓約束互相衝突**（現在「一輪一件」跟「排除要傳」會撞，沒定誰優先）
3. **靠測試驗證**（這個我們有，而且是唯一有的一項）

> 還有一條警告：**明寫優先序本身不夠**，模型仍然要在內部把所有指令解決掉。
> 〔[Instruction Stacking Collapse: Why Your AGENTS.md Rules Fight Each Other](https://codex.danielvaughan.com/2026/08/08/instruction-stacking-collapse-agents-md-rule-conflicts-codex-cli-prompt-compilation-instruction-budget/)〕

---

## 這一節點要帶進設計的三件事

| # | 要做什麼 | 依據 |
|---|---|---|
| 1 | 🔴 **把所有禁令改寫成要求** | 發現一（SRD） |
| 2 | 🔴 **規則數量要砍，或分層不要平鋪** | 發現二（乘法衰減，11 條在危險區） |
| 3 | 🔴 **明寫優先序，並解掉現有的衝突** | 發現四 |

**位置的調整放最後**，因為文獻自己打架。
