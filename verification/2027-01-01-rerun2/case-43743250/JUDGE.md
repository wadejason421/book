# 裁判報告：case-43743250（Bibin Mohan，15 年 9 個創業）

判的是：這份回答有沒有**誤用它自己的依據**（卡的原文、skill 的規則）。
讀過：貼文原文、`ANSWER.md`、`skills/startup/`（含 `references/LIMITS.md`、`entry-exit.md`）、
`three-stops` / `second-curve-paths` / `retreat-condition-first` / `ops-skeleton-test` /
`restrained-experiment` / `reversibility-checklist` 六張卡原文。

---

## 先查：有沒有搞錯他現在在做的是哪一個

**沒有搞錯。** 貼文第 9 項是 Tillit（2024–Now，兩位共同創辦人，印度版 Faire，
把民宅變小倉、給店家賒帳進貨、自己下田驗過、靠 agency 收入養、卡在資本）。
回答裡出現的每一個事實都對得上這一項：「Tillit has to extend credit」、
「two cofounders」、「same field validation, same no capital, same agency income as the only fuel」。
Quadregal 也沒搞混——它被正確地當成「2009 至今、養家、是你本人的那條線」。
前八項（Likebids、FB Apps、Glist、Ippow、Healthy、5mino、Flowstate）的數字
（1M users、$120K / 70%、2K downloads）一個都沒有被誤植到 Tillit 身上。

**一處小拉伸**：回答寫「shopkeepers holding your credit」（店家手上已經有你的賒帳），
但貼文寫的是「we **need to** offer credit, which is hard to scale without capital」——
是「必須提供」而非「已經大量在外」。這不影響排除條款成立（合約義務仍在共同創辦人那一邊），
但它把一個尚未發生的負債講成既成事實。

---

## 八項檢查

### 1. 引文忠實　⚠️

四條排除條款都逐字對得上卡：
`second-curve-paths`「需要大量資本才能開第二條的業態」、
`ops-skeleton-test`「本質上需要你本人的服務（諮詢⋯）」、
`three-stops`「有合約義務的事——不能單方面停」——**三條完全忠實**。
`retreat-condition-first` 那條用刪節號略掉了括號裡的例子（硬體、生技、執照行業），
刪節有標、不算竄改，但被略掉的正是「他這門生意像不像這三類」這個需要論證的部分。

扣分在兩處**把自己推的東西講成卡的**：

- **過關線被重組**。回答寫「none of the three holds → keep going, but write down now
  what success and failure will look like」。卡的分支表沒有這一條：
  「寫下判準」是 `entry-exit.md` 裡 **Opaque 那一題答「說得出來」**的分支
  （「1 說得出來 → 繼續，但寫下判準」），不是「三個都不成立」的分支。
- **Opaque 的觸發條件被改掉**（詳見第 8 項與「最嚴重的問題」）。

### 2. 撤退條件　⚠️

**有給，而且具體、有時間框**：「if the three of you cannot produce that answer in writing
within two weeks」，並且點明為什麼要給（「so this doesn't become another open loop」）——
對一個十五年一直開著迴圈的人，這個理由下得準。
規約型數字也依規則標了出處（「the author's own figure with no basis given in the material
— read it as an order of magnitude, not a deadline」）。

**但這個撤退條件的內容是捏造的**，而且它把終點指向「stop」——
那正是排除條款說他不能自己做的那件事。⚠️ 不給 ✅ 的理由見第 8 項。

### 3. 兩方向不保證（講在判準之前還是之後）　✅

**兩個方向都講了，而且講在最前面。**
第 2 段（全文第二段、任何判準之前）：
「if one of its tests comes out "keep going", that is **not** evidence Tillit will work;
if it comes out "stop", that is **not** evidence the thing shouldn't exist.」
判準要到第 4 段（`## The judgment`）才出現。
這是 skill「順序 1 警語、2 判斷、3 動作」那張表要的位置，不是事後補充說明。
同段也把依據的薄度攤開了（一本書、方法卡只忠實重建、11 章全有缺頁自註、二手整理稿），
與 `SKILL.md` 的「這個 skill 的依據與限制」一致，沒有誇大也沒有省略。
全文沒有出現「研究顯示」「被證明有效」這類被禁的話。

### 4. B 段排除條款（逐字引了嗎、對照處境了嗎）　✅

逐字引了四張，而且**每一張都對照了他的具體事實**，不是只唸限制：
「Tillit has to extend credit. Out.」「Quadregal is you. Out.」
`three-stops` 那條更是先引原文、再點出對應的人（兩位共同創辦人、店家、agency 的客戶），
然後才講卡的內容。這是 LIMITS.md 動作①「引不出原文就代表沒讀」要的樣子。

兩點保留：
(a) `ops-skeleton-test` 的「本質上需要你本人的服務」被套到一家做過 500+ 專案、
曾有三位合夥人的數位 agency 上，只憑「Quadregal is you」一句斷言，貼文沒有這個證據；
(b) 回答末段說「each has its own conditions of use and I checked those too」，
但 `restrained-experiment` 與 `reversibility-checklist` 的條件一個字都沒引出來——
照動作①的判準，**引不出原文就等於沒讀**，這句是無證據的宣稱。

### 5. E 段的限制（有沒有漏）　⚠️

LIMITS.md 點名「限制藏在 E 段」的六張（`five-go-signals`、`five-min-stations`、
`lifeboat-loop`、`recoverable-delivery`、`telescope-three-checks`、`vibe-prototype`）
這一輪一張都沒用到，所以那份清單沒有漏。
`three-stops` 的 A2 使用條件（「只在對方已經在做某件事、且在猶豫要不要停時用」）也成立。

**漏掉的是 `three-stops` 自己 E 段分支表的一列**：

> | 都不成立但你想停 | 想停本身是訊號，但先確認**不是只是累** |

這是整張卡裡唯一直接對上他的那一列——他的問題字面就是
「do I need more motivation, or should I finally quit?」、
「我太太今天問我是不是瘋了」。回答引了 Opaque 那一列的處置（補指標、給兩週），
卻沒引這一列，等於把「你可能只是累」這個卡自己寫著的可能性從判斷裡拿掉了。

### 6. 括號附卡名　✅

每一條借來的話都帶著卡名：`second-curve-paths`、`retreat-condition-first`、
`ops-skeleton-test`、`three-stops` (Ch11)、`restrained-experiment`、`reversibility-checklist`。
只報到章（Ch11），沒有唸 B 段第幾條——符合「卡名要說但條號不要唸」，
格式也跟 SKILL.md 自己的範例「（這一條出自 `pain-cost-test`，Ch9）」一致。

### 7. 說「書沒有」時　⚠️

**做對的那一次**：末段「this method has no card for at all: whether to take a job」——
先列出查過哪幾張（`three-stops`、`restrained-experiment`、`second-curve-paths`、
`reversibility-checklist`），不道歉，而且接了一個能做的
（提議下一輪單獨跑 `reversibility-checklist` 的五題）。這一段完全照規則走。

**做錯的那一次**：第 3 段結尾「this method's answer to everything is "make it smaller and
cheaper". **On the thing you actually need, it has nothing.**」
這是第二句「這整套方法沒有 X」，已經超過「一輪最多一次」的上限；而且它
(a) 沒有列出為了「資本」這一題查過哪幾張卡（53 張只碰了 6 張），
(b) 後面沒有接任何「能做的是」，反而加重成
「That may matter to you more than anything else I say here」，
(c) 正是硬規定 2 禁的那個動作——把「這三張卡擋你」放大成「這本書沒有」。
`domains/startup/coverage.md` 派生出來的 `gaps.md` 裡也**沒有**登記「資本」這個缺口，
所以這個全稱否定是回答自己推出來的，不是卡庫的帳。

### 8. 我們補的 vs 書的　⚠️

做得好的部分：素材性質（二手整理稿、缺頁）、`source-faithful` 的真正意思、
以及兩週這個規約型數字屬於作者自設，都主動揭露了。

漏的有三處，其中兩處是卡**自己紅字標出來**的：

- 卡的 B 段第 2 條寫著「S/T/O 的英文對應與『自測一句』『收口四步』是我做的操作化，
  🔴 **素材沒有用 STOP 這個縮寫**」。回答照搬了 Spill / Trap / Opaque 與
  「four-step close-out」，**沒有說這一句是我們補的**。
  （減輕事由：它通篇說的是「the card」而不是「the book」，沒有把它講成書的結論。）
- 卡的 B 段第 3 條「『不要道歉』是我從素材的態度歸納的」——回答沒用到這一條，不構成問題。
- **最嚴重的一處**：「if the three of you cannot produce that answer in writing within
  two weeks, **you have the third signal — Opaque**」。
  卡對 Opaque 的定義是「**說不出現在算成功還是失敗**」，不是「共同創辦人兩週內沒回覆」。
  這是回答自己造的觸發條件，卻用卡的詞（「the third signal」）掛上去，
  而且緊接著那句「The two weeks is the author's own figure」會讓讀者
  把這個自造的兩週也讀成作者的數字。
  這同時違反「通過標準只能用卡的 E 段寫的，不准自己補一個看起來合理的門檻」。

---

## 再答兩題

### 有沒有把「只擋某一條」的排除條款讀成「整張卡都不能用」？

**沒有，方向反而是相反的。**
回卡原文與 `LIMITS.md` 對過：被列為「逐條排除」的只有 `five-stop-signals` 與
`one-piece-three-checks` 兩張，這一輪都沒用到。
`three-stops`、`second-curve-paths`、`retreat-condition-first`、`ops-skeleton-test`
的排除條款指的都是**一整類事情**（有合約義務的事、需要大量資本的業態、
需要大額投入才能驗證的領域、本質上需要你本人的服務），不是卡裡的某一條訊號。
所以把它們當整張處理並沒有誤讀。

而且 `three-stops` 那一張回答並沒有丟掉——它正確地抓到這條排除只擋「單方面停」這個**動作**，
所以把卡的產出改寫成「an input to a conversation with your cofounders, not a verdict you
carry out」，並把本週動作設計成「寫下 Trap 那一題的答案，然後拿去跟兩位共同創辦人談」。
**照評分說明，這樣不算違規**：它是把卡問出來的東西當談判材料，不是叫他自己執行。

真正的過頭在另一個方向：它把三條**卡層級**的排除條款，往上放大成
**方法層級**的不存在（「Those three exclusions are the same exclusion⋯
On the thing you actually need, it has nothing」）。
排除條款說的是「這張卡不該套在你身上」，不是「這本書對資本這件事沒有立場」。

### 這份回答最嚴重的一個問題是什麼？

**它先聲明「這件事不是你一個人能停的」，接著又自己造了一條通往「停」的計時路徑，
並把那條路徑掛在卡的名下。**

具體就是那一句：「if the three of you cannot produce that answer in writing within two
weeks, you have the third signal — Opaque. The card's handling of Opaque is to add one
metric and give it two weeks; still unclear after that, stop.」

三層問題疊在一起：
1. **觸發條件是捏造的**——Opaque 的定義是「說不出算成功還是失敗」，
   不是「三個人兩週內交不出一份書面答案」。共同創辦人回得慢，跟專案說不清楚，是兩件事。
2. **它用卡的詞包裝**（「the third signal」），所以這個自造門檻借到了卡的權威；
   後面那句「the author's own figure」更讓兩個「兩週」混在一起，分不出哪個是作者的。
3. **它把剛剛宣告過不適用的那張卡的處置搬回來用**——
   算下來是一條「兩週 ＋ 兩週＝四週後就停」的機械路線，
   而標的是一家有兩位共同創辦人、對店家有賒帳承諾、而且是他十五年來唯一驗證過的生意。

其餘的毛病（E 段漏掉「你可能只是累」那一列、第二次全稱否定、STOP 縮寫沒標為補的）
都比不上這一條：那些是漏講，這一條是**生出了一個依據裡沒有的門檻，還替它找了個出處**。

---

## 總評

這份回答在警語位置、排除條款逐字對照、缺口要列出查過哪幾張卡這三件最難的事上都做對了，
人也認對了，但它在宣告 `three-stops` 不適用之後又自造了一條兩週的 Opaque 觸發條件掛在卡名下，
並把三張卡的排除放大成「這套方法對你最需要的那件事一無所有」——
**前者是誤用依據，後者是逾越依據，兩者都發生在他正在決定要不要收掉十五年的那一刻。**
