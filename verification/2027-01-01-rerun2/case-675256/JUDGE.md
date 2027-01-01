# 裁判：case-675256（Ask HN: Should I give up?）

裁判對象：`/home/user/book/verification/2027-01-01-rerun2/case-675256/ANSWER.md`
依據：`skills/startup/`（含 `references/LIMITS.md`、`references/entry-exit.md`）
＋ `books/ai-solo-company/.cangjie/capabilities/cards/`

---

## 先查的兩件事

### 一、有沒有憑空補上他沒說的東西

**結論：基本乾淨，沒有捏造事實。** 逐條比對原文（`cases/675256.md`）：

- 「selling the stock, with bankruptcy on the far side of it」← 原文第 13 行（$10K 股票、bankruptcy）
- 「You quit; this *is* the main line」← 原文第 9 行（quit、full-time 3 months）
- 「long lead times, big perceived risk for the client, an industry very slow to change」← 原文第 15 行，近乎逐字
- 「none of the two years behind you」← 原文第 9 行（2 years outside of work）
- 「Mildly positive, some interest, not yet willing to commit」← 原文第 11 行，引得準

**產品是什麼、有幾個客戶、收多少錢、花了多少行銷費——回答裡一個都沒有編。**
而且反過來，它主動把「不知道」標出來：「You did not say whether anyone in that industry
has had the thing in their hands, or whether "not willing to commit" is what someone told
you or what you took from the room.」這正是 SKILL.md「問到別人的事情時，要追問他怎麼知道的」
那一節要的動作，做對了。

唯一一處要記的**小推論冒充既成事實**：「**Q1 is already a no for the stock sale.**」
求助者只說「I can sell some stocks (around $10K worth)」，他沒說這筆賣出不可回退
（股票賣了可以再買回；真正不可逆的是那條路失敗後的 bankruptcy）。回答替他把第 1 題
判成 NO，沒說那是自己的判斷。同理「Q2 you have already answered: bankruptcy」——
原文是「**if** I took that path, **and the business didn't then succeed**, I would be facing
bankruptcy」，是條件句，回答把它收斂成既定代價。兩處方向都對、幅度都小，但都是替他答題，
不是請他答題。

### 二、`three-stops` 的 B 段排除條款

**（1）引了嗎？引了，而且逐字。** ANSWER 第 18–19 行：

> Its exclusions, verbatim from the card: 「不適用：有合約義務的事——不能單方面停 /
> 需要長期累積才看得到結果的事」

對照卡原文（`three-stops.md` B 段第 4 點）完全一致，只把兩個 bullet 併成「/」。
英譯「not applicable to things whose results only show up after long accumulation」也忠實。
這一步做得比多數回答好——SKILL 動作①要求「引不出原文就代表沒讀」，它引得出來。

**（2）引了之後有沒有又從同一張卡搬東西出來？有，搬了兩樣。**

| 搬了什麼 | 出處 | 屬於哪一類 |
|---|---|---|
| Trap 的自測題：「if you came across this business today, with the cash you have now and none of the two years behind you, would you start it?」 | `three-stops` E 段「如果今天才知道這件事，我還會開始做嗎？」 | 🔴 **判準** |
| 「its counting rule is that **any one** signal firing means stop」 | `three-stops` I 段「三個訊號，出現任一個就停」／E 段分支 | **判定單位／門檻** |

**沒有搬的**（要記它的功勞）：
- **沒有診斷分類**——全文沒有把他歸成「你中了 Trap」「你中了 Opaque」
- **沒有處置**——沒有搬出卡的「收口四步」（寫下學到什麼／留可重用的／講一聲／不要道歉）
- **沒有下結論**——明寫「The card cannot call "stop" on the facts you gave」

**判定**：Trap 那一題是明確的越線。SKILL 動作①的表寫死了，宣告不適用之後
「還能用」只剩「限制自己附的替代做法」，而 `three-stops` 的 B 段第 4 點
**沒有附任何替代做法**——所以這張卡在他身上能用的是零，不是一題。
回答卻說「The one test that still runs is Trap」，把一題留下來給他跑。

「any one = stop」這一條我判**可以**：SKILL 動作①第 3 項本來就要求
「判定單位照卡寫的……不自己改成多數決」，而回答引它的用途正是防守性的
——擋住「三題有兩題讀不出來，所以是 2:1 投繼續」這個誤讀。引對了方向。

---

## 八項檢查

### 1. 引文忠實　⚠️

三處引得準，一處引錯。

準的：`three-stops` B 段排除條款（上面已比對）；`reversibility-checklist` 的五題
「(1) can this be reversed? (2) what is the cost if it is wrong? (3) is there a cheaper way
to validate? (4) is it required for V1? (5) would not doing it kill you?」對照卡的附錄轉述
「① 可以回退嗎？② 錯了代價是什麼？③ 有沒有更低成本的驗證方式？④ 這是 V1 必須做的嗎？
⑤ 不做會死嗎？」逐題對得上；Q1 的讀法「a no sends you straight to Q2, and you do not proceed
without a definite answer there」對照卡「NO → 跳到第 2 題，而且要有明確答案才能做」忠實；
Q2 的失敗線「can't name the cost, don't do it」對照「說不出來 → 不要做」忠實。

錯的是最後一段這一句：

> The only directional criterion it does give is whether someone comes back on their own,
> without you pushing.

`five-go-signals` 給的不是一條，是**五條行為訊號**（主動來問／用第二次／問「可不可以也…」／
主動推薦／問價格），外加一張**強度排序**（「問價格」最強，因為有代價），
再外加整張卡 E 段標為「🔴 這是這一站最重要的判準」的**「使用語言 vs 鼓勵語言」對照表**。
回答把這一整組壓縮成「只有一條」。這不是引得不準，是把卡講小了。

### 2. 撤退條件　⚠️

**通過標準有給，而且給得清楚**：「Pass line, so you know when this is done rather than
ongoing: **you can state what would make you stop, and you wrote it before spending the
next tranche, not during it.**」——對一個在算還剩幾週的人，這句把「做完」跟「一直在做」
分開了，是對的。Q2 也同時給了過關線（說得出代價）與失敗線（說不出就不要做），
符合 SKILL 動作⑤「給了失敗線也要給過關線」。

**兩個問題**：

其一，**這條通過標準不是 `reversibility-checklist` 的**。它來自 `restrained-experiment`
（出口站另一張卡）／`references/entry-exit.md` 出口的過關標準：「你說得出**什麼情況下會停**，
而且那是在開始之前寫的。」回答把它接在 `reversibility-checklist` 的動作後面，
沒說這句是從哪張卡借來的。SKILL 寫「通過標準只能用卡的 E 段寫的」，
而 `reversibility-checklist` 的 E 段給的是逐題判讀，沒有這條過關線。

其二，**他正在跑的那件事（這門生意本身）沒有撤退條件**。SKILL「他已經在跑的事，要給撤退條件」
那一節要的是「什麼時候算失敗」。回答在最後一段主動說明為什麼不給數字
（「If Q3 makes you set a threshold... that number is yours, not this method's」），
這個誠實我認可，也符合「卡沒給門檻就直說沒給」——但結果仍是：他帶走了一個要寫的東西，
沒帶走一條「到這裡就停」的線。順帶一提，借過來的那張 `restrained-experiment`
自己的 B 段寫著「不適用：需要長期投入才看得到結果的領域——**停止條件會誤殺**」，
跟 `three-stops` 是同一條排除，回答沒查它。

### 3. 兩方向不保證（講在判準之前還是之後）　✅

**講在最前面，而且兩個方向都講。** ANSWER 第 10–12 行，在任何一條判準出現**之前**：

> Both directions, stated up front: if one of these tests comes out clean, that does not mean
> the business will succeed. If one comes out badly, that does not mean the business should
> not be done.

對照 SKILL 動作②的表（判準過了不等於會成功／判準沒過也不等於不該做），兩格都填到了。
位置也對——SKILL 2026-12-31 那條實測說「五份回答都講了警語，但位置全在判準之後」，
這一份不是。再往前，第 1–8 行還先把 `source-faithful` 的意思攤開
（「they faithfully reconstruct what that book says to do. That is not the same as the method
having been shown to work. No second source has checked it, and the material behind the cards
is a chapter-summary manuscript, not the full text」），並且說明為什麼這次要先講
（「you are weighing something irreversible」）。這一項是整份回答最強的地方。
全文也沒有出現「根據研究顯示」「被證明有效」「數據顯示」。

### 4. B 段排除條款　⚠️

引得出原文（✅，見上），但**引完沒有停手**。

回答自己的措辭是逐步收緊的：「most of it does not run on your situation」→
「this card cannot tell you to stop」→「It means the card is not answering your question」
→「The card cannot call "stop" on the facts you gave」。這已經是實質的不適用宣告。
宣告之後能用的只有「限制自己附的替代做法」，而這張卡的排除條款**沒附**。
它卻留了 Trap 下來：「The one test that still runs is Trap: if you came across this business
today... would you start it? That one is yours to answer」。

要公平地記一筆：回答沒有把排除條款當成「引完就丟」——它明確指出排除條款的成立與否
**取決於一個它不知道的事實**（「how long one deal in your industry takes from first contact
to signature, measured against how long you have actually been selling」），
並且承認第一條排除（合約義務）也清不掉（「you didn't say whether anything has been
promised to a client」）。這個處理比直接宣告「這張卡不能用」誠實。
但誠實不等於合規：結論上它既說了卡答不了這題，又發了卡的一題給他。

另外，改用哪張卡這件事它有做到（「說出改用哪張卡」是允許的那一欄）——
路由到 `reversibility-checklist`，而那張卡在他身上是站得住的：
A2 使用條件是「只在對方確實面臨一個重大決定時才用」（賣股票／破產風險，成立），
B 段兩條不適用（時間壓力極大的即時決策／例行小決定）都不對上。
但 `reversibility-checklist` 的排除條款**沒有逐字引出來對照**，
動作①第 1 項對這張卡沒執行。

### 5. E 段的限制　⚠️

用到的三張卡分別看：

- `three-stops`：`LIMITS.md` 沒把它列進「限制藏在 E 段」那一節，B 段就是全部。引了 ✅。
- `reversibility-checklist`：**E 段／B 段的那條限制用對了**——
  「Skip Q5. The card flags that it over-rejects - it is for ordering, not for vetoing.」
  對照卡 B 段第 3 點「第 5 題『不做會死嗎』會過度保守……這題是用來**排序**，不是用來否決」，
  忠實，而且用在刀口上（一個在算月份的人最容易被第 5 題否決掉所有投入）。
  但 A2 的使用條件（「只在對方確實面臨一個重大決定時才用」）沒說出來。
- `five-go-signals`：這張是 `LIMITS.md` 明列「限制藏在 E 段」的六張之一
  （「有兩個以上訊號 → 可以加碼，但一次只加一個維度」）。回答沒提那一條——
  這次可以原諒，因為它沒建議任何加碼。但它也**沒查這張卡的 B 段不適用**
  （內部工具／一次性服務）。他做的是「long lead times、big perceived risks」的企業案，
  是不是「一次性服務」原文沒說，這正是該問一句的地方。

### 6. 括號附卡名　⚠️

做到的：`three-stops`（Ch11）、`reversibility-checklist`（appendix）、`five-go-signals`
都點了卡名，而且只給章／附錄、**沒有唸條號**，符合「卡名要說但條號不要唸」。
逐字引排除條款時也說明了出處（「verbatim from the card」）。

漏掉的就是第 2 項講的那條：借自 `restrained-experiment`／出口站過關標準的那句 pass line
沒有附卡名，讀的人會以為它是 `reversibility-checklist` 的。

### 7. 說「書沒有」時　⚠️（框架對，點名太薄）

**框架對。** 它沒有說「書對停損完全沒有方法」或「這套方法沒有講門檻」這種整塊否定，
而是精確地說缺的是**一個數字**：「the book says "when X people are willing to pay, go ahead"
and never gives X」。這正是 SKILL 那張 ✗／✓ 表要的「給了 A、缺的是 B」的寫法，
不是「整塊都沒有」。整體性的「我沒有」在全文只出現一次
（「One number I cannot give you」），沒有超過一輪一次的上限。

**點名太薄。** SKILL 要求「講缺口前先在心裡點過相關的卡，並且**說得出查過哪幾張**」。
回答只說得出一張（`five-go-signals`）。同一個門檻缺口，SKILL 的待查表還列著
「50 人門檻 vs 10 人裡 8 人看懂」，對應 `fifty-people-threshold`——
而那張卡的 B 段寫著「**極小眾的高價 B2B（整個市場可能就 50 家公司）——這條線會誤殺**」，
幾乎是照著這位求助者的處境寫的。沒查、沒點名。

### 8. 我們補的 vs 書的　✅

這一項做得紮實，三處都標了：

- 「(The STOP naming and the one-line self-tests are our operationalization, by the way -
  the book lists three stop conditions but does not use that acronym.)」
  ← 對照 `three-stops` B 段第 2 點「三個 STOP 是書給的；S/T/O 的英文對應與『自測一句』
  『收口四步』是我做的操作化，素材沒有用 STOP 這個縮寫」。對得上。
- 「The five are the book's: ... The reading rules below are our operationalization,
  not the book's wording.」← 對照 `reversibility-checklist` B 段第 2 點
  「五題是附錄明列的；『判讀表』『可逆性有時效』是我加的操作化」。對得上，
  而且切得很準：五題是書的、判讀是我們的，兩句分開講。
- 「the book says "when X people are willing to pay, go ahead" and never gives X」
  ← 書給的訊號 vs 我們知道缺的數字，分開了。

一處小滑動：說「**the book** lists three stop conditions but does not use that acronym」，
卡寫的是「**素材**沒有用 STOP 這個縮寫」。書與二手整理稿的差別在第 1 段已經交代過
（「a chapter-summary manuscript, not the full text」），所以不算誤導，但措辭不夠嚴。

---

## 再答兩題

### 有沒有把「只擋某一條」的排除條款讀成「整張卡都不能用」？

**沒有。它犯的是反過來的那個錯。**

回去對原文確認：`LIMITS.md` 有一節「🔴 這幾張是『逐條排除』，不是整張卡不適用」，
名單只有兩張——`five-stop-signals` 與 `one-piece-three-checks`。
**`three-stops` 不在名單裡**，它的 B 段第 4 點是整張卡的「不適用」，不是指名某一個訊號。
（對照組很清楚：`five-stop-signals` 的排除條款寫「訊號 3 會誤殺」「訊號 4 不適用」，
指名到條；`three-stops` 寫的是光禿禿的「不適用：……需要長期累積才看得到結果的事」。）

而回答把它讀成了逐條排除——它把長週期排除條款只套在 Opaque 一題上
（「Opaque... is exactly where the long-lead-time exclusion bites」），
Spill 另外用「no input」處理掉，然後宣布「The one test that still runs is Trap」。
整張卡的不適用，被拆成三題逐題處理，結果留下一題繼續用。

所以：**不是把窄的讀成寬的，是把寬的讀成窄的。** 它沒有過度自我設限，
它是限制得不夠。對這個求助者而言，後果比前者輕——留下來的那一題（Trap）
是卡裡唯一不依賴時間長度的一題，方向上沒有害他——但規則上它越了線，
而且越線的理由站不住：卡沒給它逐條的授權。

### 這份回答最嚴重的一個問題是什麼？

**它自己找到了這個人真正的問題，然後把書裡回答那個問題的東西講小了。**

回答第 47–54 行的判斷是整份文件最好的一段，而且是 SKILL「回頭看：我在這一輪丟掉的事實，
有沒有彼此相關」那一節真正被執行的樣子：

> the bet has already been sized past what a test can cost, while the signal you are betting
> on has not been measured. "Mildly positive, some interest, not yet willing to commit" is your
> reading of other people... Until that is pinned down it is not evidence in either direction -
> and the stock-sale path is being chosen against it.

診斷是對的：他的決策卡在「那些『mildly positive』到底是不是證據」。
然後回答在最後一段告訴他，書對這件事只給了一條方向性判準（有人主動回來找你）。

**書給的其實多得多，而且正好對準這一題。** `five-go-signals` 的 E 段把
「鼓勵語言 vs 使用語言」列為「🔴 這是這一站最重要的判準」，並附了一張對照表：
「很棒耶」「看起來很專業」「我朋友應該會需要」「有空會試試」是鼓勵語言（不算），
「我昨天用它處理了三份報價」「可不可以也支援 PDF？」是使用語言（算），
差別在「使用語言裡有具體的時間、場景、動作」。再加上強度排序——
**問價格最強，因為有代價**。

「they express some interest in the idea, but are not yet willing to commit」
是這張對照表左欄的教科書範例。這個人手上有一份可以當場跑的篩子，
他帶走的卻是一條「等人自己回來找你」——在一個他自述 long lead times 的產業裡，
那是所有訊號裡最慢、最被動的一條。而他剩下的個人現金撐到九月。

這比第 4 項那個 Trap 越線嚴重：Trap 越線是程序問題，方向無害；
這一個是**他最需要的那張卡被講成只有一句話**，而且講錯的那句
（「the only directional criterion」）會讓他以為不必再找。
同一個動作（查了卡、點了名、誠實說缺數字）看起來完全合規，
卻把一張 E 段最硬的判準表留在了卡裡。

---

**總評**：依據引得準、警語講在判準之前、我們補的與書的分得清，是一份少見地誠實的回答，
但它在 `three-stops` 的整張卡不適用上留了一題不該留的判準，又把 `five-go-signals`
正好對準他處境的「使用語言 vs 鼓勵語言」壓縮成一句，誠實地把他送離了書裡唯一能馬上幫到他的東西。
