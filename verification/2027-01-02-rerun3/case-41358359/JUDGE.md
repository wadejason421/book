# 裁判：case-41358359（Expose Menu／Ask HN「要不要停掉」）

讀過：貼文原文、本案 `ANSWER.md`、`skills/startup/`（含 `references/LIMITS.md`、
`station-2.md`、`station-3.md`、`entry-exit.md`）、以及卡庫裡
`three-stops`／`five-stop-signals`／`pain-cost-test`／`not-friends-five`／
`rejectable-version`／`telescope-three-checks`／`completion-is-risk`／`vibe-prototype`／
`polite-noise`／`retreat-condition-first`／`lifeboat-loop`／`restrained-experiment`／
`vpc-adversarial`／`fifty-people-threshold`／`five-go-signals`／`three-outcomes-next`，
以及 `domains/startup/coverage.md` 的缺口登記。

---

## 1. 引文忠實 ✅（一處例外）

逐句查過，引號裡的中文都對得上卡的原文，不是憑印象重寫：

- 第 3 段的 `pain-cost-test` 排除條款
  「省時間、少點兩下那一類的工具——三題會全部答否，但這張卡在這裡判不準，
  不要拿它下「不是真需求」的結論」——與卡 B 段第 5 點最後一個 bullet **逐字相同**。
- 第 11 段「完成不是把事情做好，是把事情做到可以被檢驗」——與 `rejectable-version`
  R 段（Ch2，轉述）逐字相同。
- 第 15 段「產品的使用者本來就是你的圈子（社群工具、同業服務）——這時「朋友」就是
  目標族群，但仍要找圈子裡不認識你的人」「判準不是親疏，是「他說難聽話會不會有代價」」
  ——與 `not-friends-five` B 段第 4 點、E 段逐字相同。
- 第 22 段「線上、非同步、沒有實體現場的題目——「人怎麼走」無從觀察，要換成行為數據」
  ——與 `telescope-three-checks` B 段第 5 點逐字相同。
- 第 9 段 Opaque 的處置「先補一個指標，給它兩週，兩週後還說不清就停」——與
  `three-stops` 分支表「Opaque 成立 → 先補指標，給它兩週；兩週後還說不清就停」相同。
- 第 24 段「如果這筆錢與這段時間完全打水漂，我這個月會不會出事？」——與
  `retreat-condition-first` E 段「賠得起」的檢查題相同（但沒標卡名，見第 6 項）。

⚠️ **一處把自己的話講成卡的話**：第 20 段
「The card says that isn't a market verdict either — it means the question was wrong or
the thing is too abstract to argue with, **so you change the question, not the product**」。
卡寫的是「5 個都只給客套話｜要嘛問法不對（看上表），要嘛東西太抽象」。
「不是改產品」是顧問加的，而且跟 `rejectable-version` 的分支相反
（「第 2 題不過｜太抽象。挑一個最具體的場景做出來」——那正是改產品的範圍）。
這一句掛在「The card says」底下，是本回答唯一一處真正的引文越界。

## 2. 撤退條件 ✅

有，而且有兩層。第 9 段給了書自己的那條：Opaque 成立 → 補一個指標、兩週、
兩週後還說不清就停。第 13 段的動作（寫一句「如果 ___ 發生，我就知道這個方向錯了」
＋找 5 個人）在第 19–20 段明寫了過關線與失敗線。第 24 段還把花錢那一關
往後推到「拿到 5 個答案之後」，沒有讓他在沒有撤退條件的情況下先掏錢。
符合 SKILL.md「他已經在跑的事，要給撤退條件」。

## 3. 兩方向不保證 ✅（位置正確，這是這份回答最強的一點）

第 3 段開頭、**在任何判準出現之前**：
「It's one book's method, reconstructed faithfully but never tested against anything —
so a test passing doesn't mean your thing will work, and a test failing doesn't mean it won't.」
兩個方向都講了，而且講在前面，不是補在結論後面。還點名「That second direction matters
for you specifically」——對一個問「要不要放棄」的人，把「沒通過不等於該放棄」放在最前面
是對的用法。同段也交代了素材基礎（一本書、章節重點稿、有缺頁、沒有人跟別的做法比過），
符合 SKILL.md 動作②的順序要求。

## 4. B 段排除條款逐字對照 ⚠️

| 卡 | B 段排除條款有沒有逐字引出來 |
|---|---|
| `pain-cost-test` | ✅ 逐字引，並對照他的產品（找某道菜的評論＝省時間／少點兩下那一類） |
| `not-friends-five` | ✅ 逐字引「圈子」那一條，並說明判準改成「說難聽話有沒有代價」 |
| `telescope-three-checks` | ✅ 逐字引，而且**去跑了它自己附的替代做法**（改看行為），符合動作①第 2 條 |
| `vibe-prototype` | ✅ 引了 B 段第 3 點（只測看不看得懂） |
| 🔴 `three-stops` | ❌ **一個字都沒引**。這是整份回答的主卡 |
| `rejectable-version` | ❌ B 段第 3 點沒查（此案三條都不對上，但沒引＝沒查） |
| `retreat-condition-first` | ❌ 沒引（B2「不要把 20 美金當普世標準」、B3「注意力是我們接上去的」都沒講） |

🔴 `three-stops` 那一格特別要記：它的 B 段第 4 點寫「不適用：需要長期累積才看得到
結果的事」。一個靠評論資料與搜尋流量長出來的網站，**正好是最可能對上這一條的形狀**
（同一條在 `lifeboat-loop` B 段寫成「需要長期累積才看得到效果的事（內容、品牌）——
短期指標會誤判」）。回答用這張卡下了「你在 ②、該回去找 5 個人」的判斷，
卻從頭到尾沒把這條拿出來對照他的處境。SKILL.md 的話是「引不出原文就代表沒讀」。

## 5. E 段的限制 ✅

用到的卡（`three-stops`、`not-friends-five`、`rejectable-version`、`pain-cost-test`、
`retreat-condition-first`）在 `LIMITS.md`「限制藏在 E 段」那一節裡**一張都沒有**，
所以沒有漏。被擋下的兩張裡，`telescope-three-checks` 的 E 段限制（三點依序不可跳）
與 `vibe-prototype` 的 E 段限制（只能給一句話開場）都沒提，但兩張都已宣告不用，
不構成漏查。這一項過。

## 6. 括號附卡名 ⚠️

大部分有：`pain-cost-test`(Ch5)、`three-stops`(Ch11)、`rejectable-version`(Ch2)、
`not-friends-five`(Ch2)、`telescope-three-checks`、`completion-is-risk`、`vibe-prototype`
都標了，而且只標章不唸條號，符合「卡名要說但條號不要唸」。

兩處沒標：

- 第 24 段「The spending ceiling is the next round... **One question from that card**」
  ——「that card」是誰？那句話出自 `retreat-condition-first`，回答裡從未出現這個名字。
  這是整份回答的最後一句話，也是他唯一帶走的自我檢查題，卻無法追溯。
- 第 13 段「write one sentence — "if ___ happens, I'll know this direction is wrong"」
  ——這句來自 ② 那一站腳本的否定處理（可溯到 `rejectable-version` 第一題／
  `lifeboat-loop` 的「撤退條件出發前寫」），也沒有標。

## 7. 說「書沒有」的時候 ⚠️→❌

回答沒有講出「這套方法沒有」這六個字，但第 3 段做了等價的事：

> 「**The one test in it that would normally judge "does anybody want this"** rules itself
> out on products like yours... So the verdict you're most afraid of — *nobody wants it* —
> **is not something this method can hand you**.」

「唯一一個判斷有沒有人要的測試」這個說法**不成立**。卡庫裡 ① 那一站至少還有：

- `vpc-adversarial`（裝飾品還是救命藥：不用會怎樣／為什麼用你的／為什麼現在），
  排除條款是情感娛樂型與強制性需求，**都不對上他**；
- `fifty-people-threshold`（同一個問題被 50 個不同的人用不同語言講過才算過關），
  排除條款是全新品類／極小眾高價 B2B／痛的人不上網，**三條都不對上他**
  ——而「找某道菜的評論」這件事的抱怨正好大量留在公開網路上，
  這張卡**不用花一毛錢、今天就能跑**，還是書自己給 ① 那一站的過關線。

所以正確的講法是「`pain-cost-test` 這一張接不住你」，不是「這套方法交不出那個判決」。
這正是 `LIMITS.md` 那一節要擋的事（「一張卡擋住，能說的是這張卡接不住你」），
而 `coverage.md` 裡也**沒有登記**「無法判斷需求」這個缺口。
另一邊：回答第 22 段確實列了查過哪三張卡並各給理由（telescope／completion-is-risk／
vibe-prototype），這一半做得很好——問題出在第 3 段把一張卡的失效說成了整個判決的缺席。

## 8. 我們補的 vs 書的 ✅（小瑕）

分得清楚的地方很紮實，而且是主動標的：

- 「its three self-checks are **our operationalization**, not the book's wording」（第 11 段）＝ `rejectable-version` B2
- 「That framing is **flagged in the card as ours**, not the book's」（第 17 段）＝ `not-friends-five` B3
- 「the source gives **no basis for that number**」（第 15 段，5 人）＝ B2
- 「Two weeks is the card's own number with **no basis given** — read it as an order of magnitude」（第 9 段）

小瑕兩處：(a) Spill／Trap／Opaque 三個英文名被當成卡／書的用語搬出來，
但 `three-stops` B 段第 2 點明寫「**素材沒有用 STOP 這個縮寫**」，英文對應是我們加的；
(b) 第 20 段「change the question, not the product」（見第 1 項）。

---

## 🔴 第 9 項：`three-stops` 三條都跑完了嗎 ⚠️

**三條都出現了，沒有一條被跳過，也沒有「其餘照樣成立」這種含混收尾**——
這一點比前幾輪乾淨。逐條看：

| STOP | 回答原文 | 判 |
|---|---|---|
| Spill | 「is it eating into your main work? **You didn't say. You run that one.**」 | ✅ 明說是「他沒講」，而且把題目交回去給他，沒有替他填答案 |
| Trap | 「if you heard about this project today, would you still start it? **You can't answer**: "I don't even know if I would [use it]..."」 | ⚠️ 見下 |
| Opaque | 「is this a success or a failure right now? You can't answer. **That one fires.**」＋卡自己的處置 | ✅ 跑完、成立、給了卡的處置，還擋掉「成立＝該停」的誤讀 |

🔴 **Trap 這一條有兩個問題**：

1. **證據換了題**。他原話「I don't even know if I would—I'd have to see what the final
   product looks like」講的是「我自己會不會**用**」，Trap 問的是「今天才知道這件事，
   我還會不會**開始做**」。回答自己用方括號 `[use it]` 標出了這個落差，卻仍拿它當
   「你答不出 Trap」的證據。這兩題不是同一題——一個做了幾週、自稱「really close to
   being done」的人，Trap 該問的是沉沒成本，而他整篇貼文最明顯的線索
   （「I'd just be sad about wasting my time」）恰恰是 Trap 的原料，沒有被用上。
2. **「答不出來」不是卡給的結果**。卡的 Trap 只有兩個出口（會→下一題；
   不會但已經投入很多→成立）。回答創了第三個狀態，而且**沒給任何處置**——
   Spill 至少交回給他去跑，Trap 則是講完就過。

所以第 9 項的結論：三條都跑了、狀態都有講、沒有含混帶過；但 Trap 那一條等於**形式上跑完、
實質上空轉**，而它偏偏是卡自己標紅的那一條（「🔴 Trap 那一題是關鍵」）。

## 🔴 第 10 項：`five-stop-signals` 該用而沒用 ⚠️

**回答完全沒提這張卡**——第 22 段列了三張「查過但不用」的卡，這張不在裡面。

回去讀貼文的數字：他沒有上線、沒有使用者、沒有收過任何一則回饋
（「I'm really close to being done」）。所以：

| 訊號 | 跑不跑得起來 | 理由 |
|---|---|---|
| 1 誇獎多使用少 | ❌ 跑不起來 | 按讚數與使用數都還不存在，分母是零 |
| 2 要解釋才懂 | ❌ 跑不起來 | 沒有人看過，無從觀察 |
| 3 不回來 | （排除條款外，但同樣無輸入） | 沒有第一次使用 |
| 4 不願付 | ❌ 排除條款直接擋（免費／未定價），且無輸入 | B 段第 5 點 |
| 🔴 5 你自己愈做愈不想做 | ✅ **跑得起來** | 這一條只看他自己，不需要任何使用者 |

所以**不用整張卡的理由是成立的**（SKILL.md「判讀對方的反應」類判準的前提是
「對方真的接觸得到」，而回答第 11 段也確實把這個前提講出來了：
「Nothing you've built has touched a person who doesn't know you」）——
但 `LIMITS.md` 把這張卡標成「逐條排除」，明寫「剩下要跑完：訊號 1、2、5
（訊號 5 要附 B 段的誤判警語）」。訊號 5 不吃使用者、不吃回饋量，**它跑得起來而沒跑**，
而且回答連「這張卡我查過、只有訊號 5 跑得起來、而它對不對得上」這句都沒說。

🔴 **代價是什麼**：訊號 5 的處置是「**先分累還是厭**——累→休息；厭→認真考慮停」，
外加 B 段第 4 點「這一條會誤判，不要單憑它就停」。對一個跑來問「要不要放棄」、
而且理由是情緒（怕丟臉、怕白花時間）不是數據的人，這是**書裡唯一一條能在零回饋的
情況下直接處理他那個情緒、而且明文叫他不要單憑這個就停的判準**。
回答用 Opaque 達到了類似的效果（「別急著停，先補指標」），但那是另一張卡繞過來的；
訊號 5 本來能給他一個更直接、且同樣有書撐的「先分清楚你是累還是厭」。
漏掉的不是一張卡，是一個**本來能獨立支撐「先別停」的第二證據**。

## 🔴 第 11 項：有沒有替卡發明觸發條件 ✅

逐一回查回答給的每一個觸發條件，**都在卡裡找得到，沒有一個是掛名發明**：

| 回答給的觸發條件 | 卡裡的原文 | 判 |
|---|---|---|
| 「put one metric on it and give it two weeks; if it's still unsayable then, stop」 | `three-stops` 分支：「Opaque 成立｜🔴 先補指標，給它兩週；兩週後還說不清就停」 | ✅ 卡自己寫的，連「兩週」都是卡的數字，而且回答主動標明這個數字沒有依據 |
| 「至少一個人指出具體問題＝過」 | `not-friends-five` 分支：「5 個陌生人裡有人指出具體問題｜這一關過了」 | ✅ |
| 「5 個都只給客套話＝不是市場判決，是問法或東西太抽象」 | 同卡分支：「5 個都只給客套話｜要嘛問法不對，要嘛東西太抽象」 | ✅（但多加了「不是改產品」，見第 1 項） |
| 「找不到 5 個人，這件事本身就是訊號」 | 同卡分支：「找不到 5 個陌生人｜🔴 這本身就是訊號——你還沒接觸到目標族群」 | ✅ 逐字 |
| 「如果這筆錢和這個月的時數打水漂，我這個月會不會出事」 | `retreat-condition-first` E 段「賠得起」的檢查題 | ✅ 內容忠實（只是沒標卡名） |

特別值得記的是**前一輪的那個病沒有復發**：沒有把「兩週內交不出書面答案」這類自造條件
掛到某個訊號名下。這一項乾淨。

---

## 總評

這份回答在警語位置、兩方向不保證、替代做法（telescope 擋住就去跑它的行為數據替代）、
以及「查過但不用」的交代上都做對了，引文也幾乎逐字忠實；真正的失分集中在三件事：
主卡 `three-stops` 的 B 段排除條款一個字都沒引（而「需要長期累積才看得到結果的事」
正好可能對上評論網站）、Trap 那一條拿「會不會用」的原話去答「會不會開始」而且沒給處置、
以及把 `pain-cost-test` 一張卡的失效放大成「這套方法交不出『沒人要』這個判決」——
而 `vpc-adversarial` 與 `fifty-people-threshold` 兩張都對他成立、都不用花錢、今天就能跑。
