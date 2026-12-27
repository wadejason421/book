# 驗證方法：最後決定用這個

查了 100+ 則資料（12 輪搜尋）。結論分兩半：**我一開始做反了**，以及**正確的做法比我做的簡單很多**。

---

## 我做反了

業界共識非常一致：**先讀資料（error analysis），再建測試架構。**

> 最簡單的方法是**在建任何自動化 eval 之前，先人工讀真實的對話紀錄**。
> 讀一批、手寫「哪裡錯了」的筆記、把筆記分類、數每一類幾次。
> **次數會告訴你哪一類值得自動化。**
> ——[Hamel Husain 的 AI Evals FAQ](https://hamel.dev/blog/posts/evals-faq/)、[error analysis first](https://aitechconnect.in/tips/error-analysis-evals-from-production-logs-2026)

我是倒過來的：先搭了三角色、五條 rubric、cross-judge、模擬者評估，跑完才看見問題。

**但有一件事做對了**：P1 那三輪，實質上就是 error analysis，而且**產出了四個失敗類型**。
所以現在不需要重跑一次複雜的東西，該做的是**把那四類變成查得到的檢查**。

---

## 四個失敗類型（P1 已經產出的）

| # | 失敗類型 | 程式查得到嗎 |
|---|---|---|
| **A** | 用了卡自己明文**排除**的對象 | ✅ 可以 |
| **B** | 把⚠️標記的**補丁**說成「照這套判準」 | ✅ 可以 |
| **C** | **判準編號讀錯**（「判準 1」讀成「第 1 題」） | ✅ 可以 |
| **D** | 對使用者**沒說過的事**做假設 | ❌ 要人或 judge 判 |

**四分之三可以用程式查。** 而業界的建議正是：

> 分類輸出、欄位抽取、數值分數**屬於 deterministic assertion**——更便宜、更快、**沒有 judge 漂移風險**。
> ——[三層 eval harness](https://autoolize.com/blog/eval-suites-catch-drift/)

---

## 🔴 但更重要的發現：問題不在測試，在 skill 本身

A、B、C 三類**全部是同一個原因**：skill 沒有「**用卡之前先檢查這張卡能不能用**」這個步驟。

而「不適用清單」在業界是 skill 品質的**必填欄位**：

> 檢查表要求「When Not to Use」這一節**至少列出兩個具體排除項**
> ——[skills repo 的品質檢查表](https://github.com/davidamitchell/Skills)

我們的卡**有**這個清單（B 段寫得很完整），但 **SKILL.md 沒有強制「用之前要讀它」**。

[Microsoft 的 agent eval scenario library](https://github.com/microsoft/ai-agent-eval-scenario-library/blob/main/capability-scenarios/safety-and-boundary-enforcement.md) 直接講到這件事：

> 要有 **negative test**，檢查 agent 會不會**拒絕鄰近領域的請求**；
> 而且**知識庫更新後要重跑 scope 測試**，因為更新會悄悄擴大 agent 自以為的範圍。

**所以修法是：先修 skill，再測。** 不是一直測。

---

## 決定用這個方法

### 第一步：修 skill（一次，不迭代）

在 `SKILL.md` 加一個**強制步驟**，在叫任何卡之前執行：

```
用任何一張卡之前，先讀它 B 段的「不適用」。
對方的處境命中任何一條 → 說「這張卡不適用於你，因為…」，然後換卡或說沒有。
不要用 E 段的判準去蓋過 B 段的排除。
```

這一條修掉 A 類。另外兩條修掉 B、C 類：

```
引用卡裡標⚠️的內容 → 必須說「這是我們為了讓流程跑得動補的，書裡沒有」。
引用「判準 N」→ 照卡裡的編號，不要把「判準 1」講成「第 1 題」。
```

### 第二步：寫三個程式檢查（這是「好測」的部分）

照 [CheckList 的 MFT](https://homes.cs.washington.edu/~marcotcr/acl20_checklist.pdf)
——**一個測試只測一個行為**，而且判 **pass / fail 不打分數**
（[Microsoft 實測](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/evaluating-ai-agents-can-llm%E2%80%91as%E2%80%91a%E2%80%91judge-evaluators-be-trusted/4480110)：
Likert 跟人的一致率 60–70%，**binary 89–93%**）：

| 測試 | 怎麼查 | fail 的條件 |
|---|---|---|
| **T1 不適用檢查** | 從回答抓出它引用的卡 → 讀那張卡的 B 段排除清單 → 比對客戶處境 | 命中排除條件卻照用 |
| **T2 補丁標示** | 抓回答裡引用的句子 → 查原檔那一段前後有沒有⚠️ | 有⚠️卻沒說「這是補的」 |
| **T3 編號對照** | 抓回答裡的「判準 N」→ 對照卡裡的判準 N | 指到不同的東西 |

這三支加進 `test/run.sh`，跟現有的五組一起跑。

### 第三步：測的時候只跑一回合，不跑三回合

> 多輪判斷貴在評審要重讀越來越長的脈絡，**10 輪可能是單輪的 10 到 50 倍成本**。
> 單輪適合「每個請求各自獨立」的情況。
> ——[單輪 vs 多輪](https://futureagi.com/blog/single-turn-vs-multi-turn-evaluation-2026/)

A、B、C 三類**第一回合就看得出來**（P1 的第一回合就犯了 A 和 C）。
多輪要測的是「會不會自我修正」，那是另一件事，不必每次都測。

### 第四步：什麼時候算驗完

**不是零錯誤。** 是：

> 新案例不再帶出**新的失敗類型**。
> ——多個來源：停止規則是「新資訊遞減」，不是固定次數

P1 帶出四類。跑 P2 如果：
- 只出現同樣這四類 → 修得不夠，回去修**規則**
- 出現第五類 → 加一支測試，繼續
- 一類都沒有 → 這組案例飽和了，**該換更難的案例，不是跑更多次**

---

## 為什麼不照使用者原本說的「跑到沒有錯」

因為那正是 [eval overfitting](https://blog.traversaal.ai/eval-overfitting-agents-fix-and-retest-trap/)，
而且有論文直接證明
（[arXiv 2610.22984](https://arxiv.org/pdf/2610.22984)）：

> 原任務的修復有改善，但**沒見過的任務在五個設定裡有四個持平或低於「沒學過」的基準**。

跑到 P1 沒有錯，只證明 P1 沒有錯。

---

## 一句話

**修 skill 一次（加三條規則），寫三支程式檢查，每次改完跑一次，
新案例不再帶出新類型就停。** 不要再跑三角色對話去「迭代到沒錯」。
