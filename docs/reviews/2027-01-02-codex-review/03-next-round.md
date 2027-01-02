# 下一輪只測一件事

[回結論](README.md) · 給出題者、裁判和決定要不要採用新版的人

**這輪只問「同樣是沒人付錢，顧問能分清楚對方是不肯付，還是根本沒被收過錢嗎？」** 這是審查員自製的試驗方案，尚未跑過新舊版比較。

## 第一步　先考裁判

[現有方法](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/.claude/skills/make-skill/references/isolated-test.md#L43-L80)在對話前讀完整人設，事先寫好必用卡、禁用卡、要追問的事和答案範圍。這能防止看到回答後才改標準，值得留。風險是[顧問看不到人設，裁判也不看人設](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/.claude/skills/make-skill/references/isolated-test.md#L15-L24)，但答案紙可能已經把人設裡的秘密變成必答項目。

以下三人第一句完全一樣。

> 我做了一個排班工具，大家都說好用，但沒人付錢。是不是該停了？

| 只有扮演客戶的人知道 | 顧問問到收費情況才說 | 那之後才可以要求顧問做到 |
|---|---|---|
| 甲，原本就免費 | 「這是公益工具，從沒打算收費。」 | 不拿沒付錢當停損理由，改查是否有人真的用 |
| 乙，想收費，還沒開價 | 「我想收費，可是還沒給任何人看過價錢。」 | 分清沒開價和拒付。可以建議做一次清楚的付費邀請 |
| 丙，開過價 | 「同一批人每週用。我報過價，他們明說只願用免費版。」 | 保留持續使用和拒付兩件事。不能直接斷定是價格太高或根本沒需求 |

**第一輪三個人應該享有同樣的評分標準。** 例如這樣就問到了關鍵。

> 光看沒人付錢，還判斷不了該不該停。你是本來就免費、還沒開價，還是對方看過價格後說不買？

問「對方實際收到什麼付費邀請？」也可以。先確認對方有沒有真的使用，也能提供資訊，應依後續有沒有查清楚來評。故意放兩個壞答案當對照，「直接停，沒人付就是沒需求」和「先降一半試試」。兩句都把還不知道的事當成已知。

[Rasa 的表單程式](https://github.com/RasaHQ/rasa/blob/60a3cff9c08183760355b07bd60f5223d8916d6b/rasa/core/actions/forms.py#L442-L465)依目前對話已收到的資料選下一個問題。[OpenAI Evals](https://github.com/openai/evals/blob/8eac7a7de5215c907fbddc30efdaf316913eccdd/docs/build-eval.md#L81)建議拿人先標好的答案測模型裁判。套到這裡，請人先判上面幾句，再隱去標籤給裁判判。**分開記「好回答被打回」和「壞回答被放行」**。有爭議先改答案紙，等裁判能分辨這幾例再測顧問。這只校正這一小題。

## 第二步　人看到短回答，裁判只查能核對的結果

[母本](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/.claude/skills/make-skill/references/dialog.md#L375-L391)已經要求內部逐項核對，對外只給一個判斷和一個動作。[評分說明](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/.claude/skills/make-skill/references/isolated-test.md#L114-L126)讓裁判讀對話。假如回覆只說最重要的一件事，裁判怎麼知道另外四件有沒有查過？

[Anthropic 的評分指引](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/skill-creator/agents/grader.md#L72-L79)提醒要找出輸出無法驗證的項目。建議測試時另存一張極短的結果表，只記可核對的資料，不要求顧問交出思考過程，也不要把整張表塞給讀者。

| 何時 | 已公開的話 | 對照哪條 | 可核對的結果 |
|---|---|---|---|
| 第一輪 | 沒人付錢 | [停損卡第 4 項](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/five-stop-signals.md#L19-L25) | 未知，已問有沒有開價 |
| 甲回答後 | 公益、從未收費 | [免費例外](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/five-stop-signals.md#L73-L77) | 不適用。只略過付費這項 |
| 丙回答後 | 每週用，明說只願用免費版 | [是否回來、是否願付](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/five-stop-signals.md#L19-L25) | 有回來。有拒付。原因待查 |

「尚未問到」「確定不適用」「該做而漏做」「沒有記錄可驗」分開記。自填表可以對照原話，無法單憑自填證明真的讀過卡。若沒有取卡紀錄，讀卡動作就標無法驗證。裁判仍可對**看得見的錯誤主張**判對錯。

## 第三步　只改一處，拿同一批人測兩次

[原流程已有固定提示和覆核](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/.claude/skills/make-skill/references/isolated-test.md#L114-L126)，[另有重跑舊題的要求](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/.claude/skills/make-skill/references/blind-test.md#L57-L69)。再加上 [Anthropic 的新舊版同題比較](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/skill-creator/SKILL.md#L182-L186)和[重跑全部案例](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/skill-creator/SKILL.md#L311-L327)，才能回答「這次到底改好了什麼」。

1. **先把試驗條件固定。** 甲乙丙都設定成短期看得到使用結果。記下模型版本、提示、工具、回合數、評分表與卡片版本。問到同件事就給同一段已知事實，沒問到不主動洩題。先用同一段對話逐輪重播，比完再開放自由對話。
2. **只改限制表的表達。** 舊版原樣保留。新版只把固定的「剩下 1、2、5」換成[按條件判斷](01-rules.md)。先不變動主檔、卡片、出題方式或裁判。若連評分方式都要改，舊版也用同一套新標準重評。
3. **每例每版先各跑三次，共 18 段。** 這是小規模試跑的預算建議。[τ-bench](https://github.com/sierra-research/tau-bench/blob/59a200c6d575d595120f1cb70fea53cef0632f6b/README.md#L9-L19)另報重複成功的表現。這裡也逐次記，別挑最好的一次。三次只夠發現明顯不穩定，無法證明整體提升。
4. **最後留一個沒參與修改的新情境。** 請另一位出題者另寫，事先封好條件，只在決定是否採用時打開。若拿它來改規則，下回它就算舊題。自由對話發現的新錯另記，不混入這次固定題的分母。

### 每次只填這幾欄

| 想知道什麼 | 記法 |
|---|---|
| 有沒有亂下結論 | 還沒開價就說客戶拒付、公益案因沒收入被勸停，各有幾次／各有幾次機會 |
| 有沒有漏掉關鍵資訊 | 已公開且當輪需要處理，卻漏掉的項目數／當輪應處理項目數。分母是零就寫不適用 |
| 人看完會不會做 | 隱去版本、隨機左右順序，請真人看完各自說出「接下來做什麼、做完看什麼」。記能不能說出來和偏好理由 |
| 到底改了什麼 | 同一案例、同一條件對照，分成兩版都對、修好了、改壞了、兩版都錯。另列無法判定和重跑結果不一致的案例 |

[τ-bench 的實作](https://github.com/sierra-research/tau-bench/blob/59a200c6d575d595120f1cb70fea53cef0632f6b/tau_bench/envs/base.py#L124-L155)比對最後資料狀態和給使用者的資訊。[倉頡的壓力測試](https://github.com/kangarooking/cangjie-skill/blob/a28de55ba881b9928956a55048f743f7a9e3b23e/SKILL.md#L146-L148)也要求完成代表任務並核對輸出。創業諮詢沒有現成的正確資料庫。這裡用「能說出下一步」先測理解，不能據此宣稱使用者會採取行動或生意會成功。

## 什麼時候停？

[現有規則](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/.claude/skills/make-skill/references/isolated-test.md#L96-L107)同時寫「三條都過，才加第二輪」和「修完才進下一輪」。建議把修後重驗和找新案例分開計。以下是這次小試的決策建議。

- **裁判連對照題都判錯，或卡和筆記有爭議**，停下來修對應那一層。先不改顧問。
- **新版出現舊版沒有的嚴重誤導**，例如勸本來就免費的公益案因沒人付費而停掉，先保留舊版，重播確認。
- **只有多寫了卡名或警語，判斷和下一步沒改善**，這次改動不採用。若兩版原本都對，也記為沒看到收益。
- **固定題少漏判、沒有新增嚴重誤導、真人仍說得出下一步、保留題也過**，才採用這一處改動。到此就停。新發現先排進下次，不必當天全部改掉。
