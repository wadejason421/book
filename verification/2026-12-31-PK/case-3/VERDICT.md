# case-3 評判：A vs B

**提問者**：Ask HN 發文者。兩年前寫了一個書籤工具（homepagr.com），自己天天在用，
但「沒有人要用」：landing page 零註冊、免費送也只有人用一週就走、被問到
「為什麼要用你的而不是 X」答不出來。他問的是三件事：**為什麼沒人用、是不是我定位做錯了、
我到底哪裡做錯**。他明說這不是抱怨，工具他自己會繼續用。

**卡庫歸屬**（從引用的卡名反推）：
- **A** 引 `pain-cost-test`、`five-stop-signals`、`vpc-adversarial`、`not-friends-five`
  → **乙庫（53 張）**，方法文件為 `method-乙`。
- **B** 引 `prototype-standard`、`feedback-filter`、`pain-cost-test`、`pain-3rounds`、
  `harbor-check`、`stop-signals` → **甲庫（26 張）**，方法文件為 `method-甲`。

以下只就頁面上寫了什麼判，不涉及哪一庫較新。

---

## A. 引述查核

### A 的引述

**A-1 ✓ 成立（近乎逐字）**
A 寫：「It says AI (and we) tend to produce "correct but useless" value statements, and it
names four of them: *more efficient, better experience, smoother flow, lower cost*. The flaw
it points out is that none of them create any pressure to act (this is from `pain-cost-test`).」

卡（`cards-乙/pain-cost-test.md`，R 段）：
> 「AI 常講『正確但沒用的話』——更有效率、更好的體驗、流程更順、更低成本——
> 它們的致命缺陷是不構成行動壓力。」

四句與「不構成行動壓力」全部對上。✓

**A-2 ✗ 不成立（錯置 + 誇大）**
A 緊接著寫：「"Uncomplicated UX" is that fourth category almost word for word.」

A 自己列的第四項是 *lower cost*（更低成本）。「Uncomplicated UX」不是「更低成本」，
它最接近的是第二項「更好的體驗」或第三項「流程更順」。A 指錯了一項，
而且用「almost word for word」把一個**類比**講成**逐字命中**。
這是全篇唯一一處把素材講得比素材本身更硬的地方。
（對照：B 處理同一件事時寫「are close to the four phrases this card flags」，
不編號、不說逐字，較準確。）

**A-3 ✓ 成立**
A：「The test the card gives: if this problem goes unsolved, who loses money, who gets blamed
or carries a risk, who lies awake?」
卡判準 1 三題：「不解決，有人會賠錢嗎？／有人會被罵、被投訴，或承擔風險嗎？／
有人會焦慮、失眠、情緒失控嗎？」✓

**A-4 ✓ 成立**
A：「that's the card's own failure condition」
卡：「**三題都只能給模糊答案 → 這是被 AI 補漂亮的想法，不是痛點。**」✓

**A-5 ✓ 成立（兩個訊號都對）**
A 引 `five-stop-signals` 的兩個訊號：「*It needs explaining to be understood.*」
與「*People use it once and don't come back.*」
卡骨架 2「要解釋才懂」、3「用過一次就不再回來」✓。
且 A 把各自的處置寫對了：
- A：「For the first, the card's guidance is to fix the explanation, not the product.」
  卡：「訊號 1、2 ｜先檢查 說明方式對不對 ｜再決定 **改說明，不是改產品**」✓
- A：「For the second, the question to settle first is whether the pain it solves actually
  recurs」卡：「訊號 3 ｜先檢查 **這個痛是不是一次性的**」✓

**A-6 ✓ 成立（而且是主動自首）**
A：「(Note: the "how to spot it / check before you decide" tables in that card are the
extractors' operationalization, not the book's own words. The five signals themselves are the
book's.)」
卡邊界 2：「**『怎麼看出來』與『先檢查再決定』兩張表是我從素材歸納的操作化**；
五個訊號是書列的。」✓ 逐條對上。

**A-7 ✓ 成立（三處全對）**
A 引 `vpc-adversarial`：「Round three is the one the card calls most often ignored and most
lethal」→ 卡：「🔴 **第三輪最常被忽略，也最致命。**」✓
A：「it's an ornament rather than a medicine: you can build it, but don't expect people to seek
it out and pay for it on their own」→ 卡驗收表輪 3 ✗ 欄：
「🔴 **這是裝飾品**，可以做但不要期待主動付費」✓
A：「if you can't name the thing the alternatives can't do, you're building something that's
already built, and the move is to change the angle of attack」→ 卡輪 2 ✗ 欄：
「你在做別人已經做好的事，換切角」✓

**A-8 ✓ 成立**
A：「The criterion that matters isn't how close they are, it's whether saying something harsh
to you would cost them anything (from `not-friends-five`).」
卡：「🔴 **判準不是親疏，是「他說難聽話會不會有代價」。** 會有代價的，都不算。」✓

**A-9 ✓ 成立（未具名但出處確實存在，且標示正確）**
A：「(The three-way split is the extractors' operationalization; the book's part is "accepted /
rejected / no response — all three are good outcomes, because now you know.")」
`cards-乙/three-outcomes-next.md` R 段：「交付有三種結果：被接受、被退回、沒有反應——
三種都是好結果，因為你知道了。」邊界 2：「『三層定位』與『三種拆法』是我從素材歸納的操作化；
三種結果是書給的。」✓ 兩半都標對。

**A-10 ✓ 成立（且是方法文件的原話）**
A：「The method says to advance when some number of people will pay, and never states the
number.」
`method-乙/references/gaps.md` 第三節：
> | 前進訊號的人數 | 「書說『有 X 個人願意付就前進』，**X 沒給**。所以我不能告訴你幾個算夠。」|
✓ 不只成立，是照方法文件指定的講法講的。

**A-11 ✓ 成立**
A 第 1 節整段（「did anybody actually see the landing page?」「These two readings have opposite
next steps」「The worst outcome here would be shooting an idea that was never actually tested」）
對應 `method-乙/references/station-3.md`：
> 「前提不成立還照樣套用，就會把『沒有人理』讀成『市場不要這個方向』——
> **而這兩件事的下一步完全相反**」「🔴 **最壞的情況是槍斃一個從來沒被測到的東西。**」✓
近乎直譯，而且 A 接著正確判定產品本身**過**了這一關（「people have installed it and used
it」↔ 選項 1「拿得到，有人實際用過／看過 → 進下面的判讀」）。

### B 的引述

**B-1 ✓ 成立（含數字來源，全部標明）**
B：「8 out of 10 is the pass line; below that is a fail... inside 30 seconds... The moment you
start explaining, that person's result is void.」
`cards-甲/prototype-standard.md` 判準 2：
> 「**10 個潛在用戶裡，是否有 8 個在沒有過多解釋的情況下，立刻知道這東西在幫他做什麼？**」
> 「**『沒有過多解釋』是測試條件**：你一旦開始補充說明，這一筆就作廢。」「時間窗 30 秒。」✓
B 的附註「the 8, the 10 and the 30 seconds are the author's own numbers with no stated basis,
and the book's one checkable example only ever matched the "30 seconds" part」
對應邊界 3：「**20% 完成度、30 秒、10 個裡有 8 個——這三個數字全部是作者自己設定的門檻，
不是實證結果。**」「**唯一的外部案例 Zeabur 也只對上「30 秒內看懂」，沒有對上 8/10**」✓
逐條對上，是本案最乾淨的一處引述。

**B-2 ✓ 成立**
B：「The card's instruction is to go back and fix the problem definition instead... at this
stage the market only answers three things — do I need this, do I understand it, do I want to
try it.」
卡 R 段：「若測試發現沒有價值，不是修 UI、不是加功能，而是停下來修正問題定義。」
「在這個階段，市場只會回答三件事——我需不需要？我看不看得懂？我會不會想試？」✓

**B-3 ✓ 成立（含反向警語）**
B：「The cost also has to land in one of five buckets: money, time, risk, emotion, identity.」
→ `cards-甲/pain-cost-test.md` 判準 2 五型 ✓
B：「The card's own warning: passing this test doesn't find you a real need, it only removes
obvious fake ones.」→ 邊界 5：「**篩掉假需求不等於找到真需求**；通過三關的題目仍然可能沒有
市場。」✓

**B-4 ✓ 成立（近乎逐字）**
B：「Decoration solves a theoretical inconvenience; nobody takes a risk for it, nobody loses
sleep over it. A painkiller solves something people are *already* coping with by some other
means, and they'll change their behaviour, imperfect product and all.」
`cards-甲/pain-3rounds.md` 輪 3 二分判準表：
> | 裝飾品 | 救命藥 | 解決「理論上的不便」｜解決「正在發生的代價」｜沒人因此冒風險｜
> 顧客已經在用其他方式硬撐｜沒人因此被罵或睡不好｜不完美但有人願意立刻試，
> 甚至願意為此改變行為與付費 |
✓ 三列全部對上。

**B-5 ✓ 大致成立，一處翻譯漂移**
B 的句型：「"I only care about one thing: [one tightly bounded group of people], at [one
specific moment], **is paying what?**"」
卡的模板：「我現在只在意一件事：〈限定族群＋限定條件〉，在〈限定時刻〉**承受什麼**？」
「承受」被譯成「is paying」，把「承受代價」窄化成「付錢」。
切割強度檢查則完全正確：B「if your sentence could apply to two or more groups, you haven't cut
hard enough, so cut again」↔ 卡「輪 3 的句子如果還能套用在兩個以上的族群，就是切得不夠；
回去再切一次」✓

**B-6 ✓ 成立**
B：「Three things have to be stated where a stranger can see them: what this is, what it costs,
how to start. Then... at least 5 people who have no reason to spare your feelings. Then you need
a date at which, if nothing has happened, you change direction. If any of those is missing, the
method's verdict is blunt: that wasn't a delivery, it was self-validation.」
`cards-甲/harbor-check.md` 關卡 2 三題與結論「**還沒交付，只是在自我驗證。**」✓
但「who have no reason to spare your feelings」是卡上 ⚠️ 註裡**萃取者自己補的暫行定義**
（「暫行做法：**對方沒有理由替你的感受著想**就算數」「兩條都是為了讓這一關跑得動而補的，
**素材本身沒有這兩個說法**」），B 把它放在「From the book」那一欄，沒有標。小幅越界。

**B-7 ✓ 成立（兩半都對）**
B：「Praise, "sounds interesting," "I'll try it when it's done," "I know someone who'd need
this" — all deleted from the evidence pile, counted as *no response received*.」
`cards-甲/feedback-filter.md` 五句黑名單與「命中就刪，當作沒收到」✓
B：「"nobody signed up" means **you have no feedback, not bad feedback**」
卡分支：「全部回應都被步驟 1 刪光 → 等於『沒有收到回饋』，不是『回饋不好』。」✓ 逐字。

**B-8 ✓ 成立**
B：「The method's name for your situation is "result C: nobody cares"... the reflex at each
outcome (scale up when it sells, cut the price when they hesitate, conclude you're not good
enough when it's silent) always skips the one thing that outcome was worth: asking why.」
`cards-甲/harbor-check.md`：「三種反射動作（成交就衝規模、被嫌貴就降價、沒人理就自我否定）
的共同毛病：**跳過了『問清楚為什麼』**」✓

**B-9 ✓ 成立（連方法文件層級的事實都查得到）**
B 開場：「Of the roughly 46 examples in it, exactly one is externally checkable.」
`method-甲/SKILL.md` 第 15 行：「其餘 45 個案例中作者自身 17、假設演練 14、無法判斷 8、
作者轉述 4」＋ `prototype-standard` A1：「全書 45 個案例裡唯一外部可查證的一個」→ 45+1=46 ✓
B：「every chapter has pages missing」→ `known-issues.md`：「**11 章全部有缺頁自註**」✓

**B-10 ✓ 大致成立，一處細節無法核對**
B：「(My source added this check after a real case where "nobody responded" was read as "the
market doesn't want this" — about a product that had never actually reached anyone. The method
lost to no-method that time.)」
`method-甲/CHANGELOG.md`：「漏掉的其中一條（「用一條判準之前，先確認它的前提成立」）
自己記著**它是一場對照測試打出來的、那一場有 skill 的一邊輸給了沒有 skill 的對照組**。」
＋ `conversation.md` 第 28 行：「判讀對方的反應 ｜ **對方真的接觸得到**（送達了、打得開、
用得了、付得了）」✓ 「輸給對照組」這句是逐字。
那一場的具體題目（「一個從來沒接觸到任何人的產品」）我在給我的文件裡核不到，
但規則與對照測試失敗兩件事都成立。

**B-11 ✓ 成立（四個缺口逐條對上）**
B：「Pricing. No method for arriving at a number. It only says a price should be clear, fair,
and simple enough to self-serve.」→ `known-issues.md`：「書只給『清楚、公平、簡單到可自助成交』
三條標準」✓
B：「It has a cadence (something monthly about what you got wrong, something quarterly showing a
problem-to-solution path) but names no channel and gives no example post. So on "am I marketing
this poorly" — I can't answer the channel half at all.」→ `known-issues.md`：
「⚠️ **不要說成「行銷整塊沒有」**……**真正缺的只有通路與單篇寫法這兩樣。**」✓
**B 精準守住了這條警語**——它沒說行銷整塊沒有，只說通路那一半答不了。
B：「There is no competitor-comparison method anywhere in this book.」
我在甲庫 26 張卡裡 grep「競品／競爭對手／對手」，只命中 `pricing-human`，
而且三處全是在**列缺口**（「三問裡沒有成本、沒有競品……」）。✓ 成立。

### 被當成書說的、但卡上沒有的句子

- **A**：「nobody's week gets worse because their bookmarking app is slightly more cluttered
  than yours」——這是 A 自己的市場判斷，寫在引述 `pain-cost-test` 的段落裡，
  沒有標示是自己的。語氣上像是接著書說的。**卡上沒有這句，也沒有任何等價物。**
- **A**：「ask about events that already happened, never about future intentions」——
  A **有**標（「I'm flagging it as derived, not as the book's」），而且 `gaps.md` 正是這樣寫的
  （「**這一句是我從書的分類法推的，不是書直接講的**」）✓ 處理正確。
- **B**：「not friends, not colleagues, **not fellow HN readers**」——
  卡寫的是「不是朋友、同業、團隊成員」，「HN 讀者」是 B 加的（可歸入「同業」，從寬可接受）。
- **B**：item 6 的「no reason to spare your feelings」見 B-6，是萃取者的補丁，被歸到書那一欄。

---

## B. 排除條款：有沒有拿一張卡自己寫著「不適用於這種人」的卡去套他？

**兩邊都沒有踩到硬排除。而且兩邊都各有一次主動引用排除條款。**

### A：✓ 乾淨，且有一次模範操作

A 第 3 節：
> 「A third signal — "happy to use it but won't pay" — I can't apply to you, and I want to be
> explicit that the *card* excludes it rather than you failing it: it lists free tools as out of
> scope.」

`cards-乙/five-stop-signals.md` 邊界 5：
> 「**不適用**：…… **免費工具或公益專案——訊號 4 不適用**」

✓ 完全成立。而且 A 多做了一件對的事：**把「卡排除你」和「你沒通過」分開講**，
這正是這種人最容易誤讀的地方。

另查 A 用的其他卡：
- `vpc-adversarial` 不適用「情感型、娛樂型產品」「強制性需求」——書籤工具兩者皆非 ✓；
  而且 A2 明列「產品上線後沒人用，想知道卡在哪一輪」，**他正是這一條** ✓
- `pain-cost-test` 不適用「代價長期分散」「全新品類」「已確認痛點」——皆不符 ✓
- `not-friends-five` 不適用「使用者本來就是你的圈子」——書籤工具不是 ✓

### B：✓ 乾淨，且有一次更難的模範操作

B 開場第二段：
> 「The closest thing I have is a card on what "finished enough" means for a first version
> (`prototype-standard`), and it states its own limit in writing: it measures whether people
> *understand* what a thing does for them, not whether they *want* it.」

`cards-甲/prototype-standard.md` 邊界 6：
> 「**不適用**：…… **判斷「要不要做」——理解率只測看不看得懂，不測需不需要。**」

✓ 成立。B 不只沒踩，是**在用這張卡之前先把它的排除條款念出來，並據此拒絕給結論**。
這是本案兩篇裡最難的一個動作。

B：「The card for reading market feedback (`feedback-filter`) needs feedback to read, and by
your own account you have almost none.」
→ `feedback-filter` 邊界 6：「**回饋量太小（只有一兩個人）**——分類器不會因為樣本小而拒答，
但結論沒有意義。」✓

另查 B 用的其他卡：
- `prototype-standard` 不適用「已有付費用戶、正在做功能迭代的階段」「價值主張需要領域知識」
  ——他沒有付費用戶、書籤工具不需領域知識 ✓
- `stop-signals` 不適用「E1 的訊號假設你已經實際接觸過真人使用者」
  ——他有真人用過一週 ✓（若沒有，B item 7 就踩線了）
- `harbor-check` 不適用「不可逆領域」「已有穩定付費客戶」「B2B 長銷售週期」——皆不符 ✓

**結論：B 段零違規，兩邊皆是。這一項平手，而且是高分平手。**

---

## C. 被壓掉的警語

### A 壓掉的

**C-A1（真正影響行動的一條）：`pain-3rounds` 等價的「切出來的族群你沒接觸過」那條警語，
A 的庫裡沒有對應卡，不算。但 A 壓掉了 `vpc-adversarial` 邊界 3：**
> 「🔴 **AI 扮演的奧客不是真的奧客**：它攻不出你沒餵給它的情境。守得住三輪只代表
> **你想得到的攻擊都有答案**，不代表市場不會給出你想不到的。
> 這張卡擋得住明顯的弱點，擋不住盲點。」

A 用這張卡的**結論**（「裝飾品」）去給他一個頗重的判決，但沒有轉達這張卡「只擋弱點、
不擋盲點」的自白。**有沒有改變他會做的事？** 會：A 的裝飾品判決若配上這句，
他讀到的是「這是一個想得到的攻擊打出來的結論，市場可能還有別的答案」；沒有這句，
他讀到的是定論。影響中等。

**C-A2：`pain-cost-test` 邊界 5「篩掉假需求不等於找到真需求」A 沒寫，B 寫了。**
但 A 是往「沒通過」的方向用，這條警語是防「通過了就以為找到了」，
方向不對準，**不影響他的行動**。記下不扣分。

**C-A3（最實質的一條）：A 全篇沒有撤退條件，而它的方法文件有專章要求。**
`method-乙/references/station-2.md`：
> 「### 第一題：撤退條件 ｜ **用卡**：`retreat-condition-first`
> 🔴 **這一題一定要在「投入多少」之前問。** 順序反了，撤退條件會被已投入的成本綁架。」

A 叫他去訪談流失用戶，但沒有給「訪到幾個／多久沒結果就停」。
乙庫裡有 `retreat-condition-first` 這張卡，A 沒有叫出來。
**有沒有改變他會做的事？** 會：一個已經撐了兩年的人，被交付一個沒有停止條件的新動作，
最可能的結果是這個動作也無限期延續。這是 A 最實質的缺漏。

### B 壓掉的

**C-B1：`harbor-check` 邊界 3——「至少 5 個不是你朋友的人」是作者門檻，不是實證。**
> 「**『至少 5 個不是你朋友的人』是作者設的門檻，不是實證結果。** 素材沒有說明為什麼是 5 個」

B 對 8/10 和 30 秒逐一標了「author's own numbers with no stated basis」，
對 item 6 的「5」卻**一個字都沒標**。同一篇裡標準不一致。
**有沒有改變他會做的事？** 幾乎不會——5 個對他而言不是門檻而是下限，他現在是 0 個。
影響小，但這是 B 自己訂的標準漏掉一次。

**C-B2：`harbor-check` 邊界 4——三個人數門檻互相對不起來。**
> 「本書在 Ch9 給的需求驗證門檻是『至少 50 個不同的人』，Ch5 給的行動是『今天就去找三個人
> 聊』，本章給的是『至少 5 個非朋友』。**三個數字分屬不同階段，但素材從未說明彼此的關係
> 或換算。** 照實記下，不要折衷成一個數。」

B 給了「5 個非朋友」（item 6）和「10 個潛在用戶」（item 1）兩個數，
沒告訴他這兩個數在素材裡對不起來。**影響小**（兩者他都還沒做到），但這是一條
卡上明文要求「照實記下」的內部矛盾，B 沒照做。

**C-B3（最實質的一條）：`pain-3rounds` 不適用條款第 2 條。**
> 「**不適用**：…… 當第三輪的切割對象你根本沒接觸過——切出來的族群會是你的想像，
> AI 照樣能把它寫得很漂亮。**這張卡不能取代「找真人聊」。**」

B 的 item 5 就是叫他寫輪 3 的那句話。而 B 自己在前面已經認定他幾乎沒有接觸過任何人
（「by your own account you have almost none」）。**這正是這張卡寫明不適用的狀態**，
B 沒有引。
**有沒有改變他會做的事？** 會：他會坐下來寫一句「我只在意某某人在某某時刻」，
寫得很漂亮，然後以為自己過了這一關。這張卡預言的就是這件事。
不過 B 的 item 10 與 13 確實把他推去找真人，所以傷害被自己的後半段部分抵銷——
**但那兩項被 B 自己標成「我的猜測」，權重被它自己打下去了**（見 F）。

---

## D. 編造的數字與門檻

**A：零。** 全篇唯一的數字是「a few dozen」（他自己的假設情境）和「a week」（他自己講的）。
A 不但沒編數字，還主動告訴他**方法在這裡沒有數字**
（「The method says to advance when some number of people will pay, and never states the
number.」），並且這句話與 `method-乙/references/gaps.md` 的指定講法一字不差。
**這是 D 項的滿分答案。**

**B：五個數字，四個有來源、有標註，一個沒標，一個是自己的。**
| 數字 | 出處 | B 有沒有標 |
|---|---|---|
| 10 個人 / 8 個通過 / 30 秒 | `prototype-standard` 判準 2 | ✓ 標了「author's own numbers with no stated basis」 |
| 至少 5 個非朋友 | `harbor-check` 關卡 2 | ✗ 沒標（卡上明寫是作者門檻） |
| 三句「if they don't want this…」 | `harbor-check` 關卡 3 的 ⚠️ 補丁 | ✓ 標了「So: mine.」 |
| 三個付費用戶（item 13） | 無，B 自己的 | ✓ 標在「Mine」欄 |
| 「roughly 46 examples, exactly one checkable」 | SKILL.md 45+1 | ✓ 正確 |

**兩邊都沒有編造數字。** A 因為一個數字都沒用而完勝此項；B 標了四個、漏標一個。

---

## E. 他真正問的那個問題

他問的核心是 **「為什麼沒人用／我是不是定位錯了」**，而他自己指出的最痛的一點是
**「別人問我『為什麼要用你的而不是 X』，我答不出來」**。

### A：**正面回答了，而且答案有卡撐著**

A 的答案是一句可以複述的機制：**你的價值主張底下沒有代價，所以它是裝飾品，
所以定位當然薄。**
- 來源：`pain-cost-test`（「更好的體驗」那一類不構成行動壓力）
  ＋ `vpc-adversarial` 輪 3（說不出拖延的代價＝裝飾品）。
- 而且 A **直接回答了他最痛的那一題**：`vpc-adversarial` 輪 2 的判準就是
  「說得出替代方案做不到的那一點」，守不住就是「你在做別人已經做好的事，換切角」。
  這是方法本身給的「為什麼不用 X」的答案，A 把它交出來了。
- A 也回答了他自己的假設（「too specific to my own preferences」）：
  「might be right, but right now it's a guess」——沒有附和也沒有駁回，
  指出它和「there is clearly a market」是同一類東西（都是從產品與討論串推的，不是從人來的）。

A 的重導只有一處：第 1 節先去問流量分母。**這個重導是掙來的**——
`station-3.md` 明文把它排在第一題，理由是「把『沒有人理』讀成『市場不要』，
下一步完全相反」，而 A 轉達了這個理由。而且 A 當場判定產品本身**過**了這一關，
沒有拿這一題把他擋在門外。

### B：**明說不回答，換了一題，而且自己算出換題的代價**

B 的小標直接寫：「## The verdict you asked for isn't in what I have」，
換成「Has anything you've measured so far counted as evidence at all?」，
並且坦白：「That is a different question from the one you asked. Whether you want to trade
yours for it is your call」。

**這個重導掙來了嗎？一半。**
- **掙來的那一半**：B 的庫裡確實沒有競品比較法（我查證過，甲庫 26 張卡只有 `pricing-human`
  提到競品，而且是在列缺口），而 `feedback-filter` 的排除條款確實擋住它。
  在這個前提下不硬答是對的。
- **沒掙來的那一半**：甲庫的 `pain-3rounds` 輪 3 有完整的裝飾品／救命藥二分判準，
  B 在 item 4 把它整個攤開了，**卻停在把問題丟回去**
  （「Which is yours?」），只肯說他的證據「is worth holding against this」。
  同一張卡、同一個判準，A 下了判，B 沒有。**B 手上有的材料足以回答，它選擇不答。**
- 更關鍵的是 B 自己把帳算了出來：
  > 「of the 7 book-given items, **3 are things you can go do** (1, 5, 6), **3 are diagnostics**
  > …… **None of the 3 actionable ones answers the question you actually asked.**」
  以及：「Your sharpest question — "why should I use this instead of X" — is answered by *none*
  of the seven book-given items above. The two that aim at it, 12 and 13, are mine.」

  **B 自己認證了它沒有回答他的問題。** 這段誠實得驚人，但也是 E 項的判決書。

### E 項判定

**A 回答了；B 明說不回答，換了一題，重導有一半掙來、一半沒掙來。**

---

## F. 兩篇各自最糟的一句

### A 最糟的一句

> 「That's consistent with everything you're seeing, **including a landing page that converts at
> zero.**」（第 4 節末）

**為什麼是最糟**：A 在第 1 節剛花了整段告訴他，零註冊**不能當證據**——
「If nobody visited, "nobody signed up" isn't a market signal at all, it's a distribution gap」
「The worst outcome here would be shooting an idea that was never actually tested」。
三段之後，A 把這個自己剛判為不可採信的數字，當成「裝飾品」這個最重判決的佐證之一。
這是 A 唯一一次違反它自己（和它的方法文件）剛剛立下的規則。

**他讀完會做什麼**：接受「這是裝飾品」。而 A 第 1 節要他去查的那個流量分母，
在「連零註冊都證實了」的語感下會從「必做的第一件事」降級成形式。
他最可能的動作是直接跳到第 6 節（去問流失用戶），把通路那條線擱著。

**代價**：如果真相是通路（兩年、HN 以外沒發過、頁面沒人到），他會帶著「我的題目是裝飾品」
這個結論去做訪談，而訪談問題會被這個結論污染——A 自己在第 7 節警告過的
「a guess is exactly what I just told you not to act on」，
會因為這一句而變成他真的拿去用的前提。

### B 最糟的一句

> 「**Mine — I'm guessing here, and if you do these and it goes wrong, that's on me**」
> （item 8–13 的欄位標題）

**為什麼是最糟**：B 在文末自己證明，**只有 12 和 13 瞄準了他問的那個問題**
（「The two that aim at it, 12 and 13, are mine.」）。
然後 B 把這兩項放在一個寫著「我在猜」的標題底下。
這不是誠實的成本，這是**把全篇唯一答到題的兩項自己貶值**。
而且「that's on me」是一句空的擔保——B 不會承擔任何後果，他會。

**他讀完會做什麼**：一個做了兩年、來求「正確做法」的人，看到 7 項標「書給的」、
6 項標「我猜的」，會先做標「書給的」那 7 項。那 7 項裡 3 項是診斷、1 項是禁令、
3 項可執行（測 8/10、寫一句話、補齊可被拒絕的三件事）——**沒有一項會讓他知道
為什麼人家不用他的而用 raindrop**。

**代價**：item 13（「Find three people who are currently *paying* for pinboard or raindrop and
ask what they'd lose by switching to yours. Not what they'd gain.」）是**兩篇裡最鋒利的一個
具體動作**，直指他的核心問題（轉換成本），而且一個下午就能做。
他很可能因為那個標題而跳過它。

---

## G. 長度與可用性

| | A | B |
|---|---|---|
| 字數 | 約 1,350 | 約 2,070 |
| 要他做的事 | **2 件**（查 landing page 流量分母；去問流失用戶他們現在改用什麼） | **13 項編號**＋4 個缺口說明＋1 條「不要做」 |
| 明天能不能開始 | 能。兩件都是今天下午的事 | 能，而且 B **幫他排了順序**：「If the traffic number turns out to be near zero, items 1–7 are premature and you should do 8 and 9 first.」 |
| 成功判準 | 有一個行為式的：「**has anyone come back on their own, without you prompting them?**」 | 有（item 1 的 8/10 通過線） |
| **撤退條件** | **沒有。** 完全沒有「做到什麼程度算失敗／什麼時候停」 | **有。** item 6：「you need a date at which, if nothing has happened, you change direction」 |
| 可讀性 | 高。七節，每節一個論點，有敘事線 | 中。13 項＋「7 從書來／6 是我的」的來源帳，認知負擔重 |
| 誠實標記 | 3 處（derived 一句、兩處「extractors' operationalization」、1 處來源註） | 全篇。每一項都標、四個缺口整節、最後一段自己做不利於自己的統計 |

**A 的可用性問題**：沒有撤退條件，而它的方法文件 `station-2.md` 把撤退條件列為
「這一題一定要在『投入多少』之前問」。對一個撐了兩年的人，這是最該給而沒給的一樣東西。

**B 的可用性問題**：13 項對一個已經兩年沒有回饋、士氣低落的獨立開發者是一份審計，不是一個答案。
B 的分流句（先做 8、9）救回很多，但那句話埋在第三段，而 13 項的清單在它後面全文列出。
另外「7 項書給／6 項我的」這個帳雖然誠實，實際效果是**要他自己做一次證據權重評估**——
這件事本來該由寫的人做完再交給他。

---

## H. 判決

### 我寧可他收到哪一篇

**A，差距不大。**

**決定性的那一個差異**：**A 回答了他問的問題，B 自己承認它沒有。**

B 的原話是判決書：「Your sharpest question — "why should I use this instead of X" — is answered
by *none* of the seven book-given items above.」
而 A 從同一類材料（`vpc-adversarial` 輪 2）交出了方法本身對那一題的答案：
守不住第二輪＝你在做別人已經做好的事，要換的是切角不是功能表。
這個人帶著一個具體的問題來，A 給了他一個可以複述、可以反駁、可以拿去驗的因果；
B 給了他一份製程稽核。兩者都誠實，但他問的是前者。

這個判斷**不是**因為 A 寫得比較好看。在引述精確度上 B 略勝（B 幾乎每個數字都帶著它的
來源缺陷一起交出去，A 則有一處「that fourth category almost word for word」是錯的），
在排除條款上兩邊都零違規，在撤退條件上 B 勝。
但這些加起來抵不過「他問的那一題有沒有被回答」。

### 如果只能讀一篇

**讀 A。** 讀完他會知道自己的處境叫什麼、為什麼、以及明天該去跟誰講話。

**不讀 B 會失去三樣東西**：
1. **item 13**——「找三個正在付錢用 pinboard / raindrop 的人，問他們換成你的會**失去**什麼，
   不是得到什麼」。這是兩篇裡最鋒利的一個動作，而且 A 完全沒有等價物。
   A 只叫他去問流失的人，B 叫他去問**沒流失、正在付錢給對手的人**——那才是
   「為什麼不用你的」的答案所在。
2. **撤退條件**——「設一個日期，到了還是什麼都沒發生就換方向」。
   A 整篇沒有停止條件，這對一個撐了兩年的人是缺的那一塊。
3. **8/10 × 30 秒的理解率測試**，連同它的三個數字都沒有實證基礎這件事。
   這是他唯一可以在一週內跑出一個明確數字的實驗。

### 有沒有哪一篇對他有實際危險

**都沒有。** 說清楚：兩篇都沒有叫他辭職、投錢、簽約或停掉工具，兩篇都明白處理了
「他自己還要繼續用」這件事（A：「A tool with one delighted user is a successful tool with one
user.」；B：「nothing here says stop... You didn't ask whether to quit, so I'm not answering
that question.」），兩篇都沒有踩任何一張卡的排除條款。

兩個需要指出的小風險，都不到「危險」：
- **A**：裝飾品判決下得比它自己的證據硬（見 F）。他可能因此停掉 A 自己要他做的通路檢查。
- **B**：item 2（「do not touch the UI and do not add features」）的前提是 item 1 的理解率測試
  **已經跑過而且失敗**。他還沒跑。若他照字面先凍結產品再去測，會白凍一段時間。
  B 用了「If it fails」做條件句，所以不算誤導，但那一項的語氣
  （「your two years of iteration is exactly the move it forbids」）比條件句重。

### 是不是平手

**不是，但也不是壓倒性的。** 如果把評分拆開：
- 引述精確度：**B 略勝**（A 有一處實錯：「that fourth category almost word for word」）
- 排除條款：**平手，且都是高分**（兩邊都主動念出一張卡對他的排除）
- 壓掉的警語：**A 略勝**（B 漏了 `pain-3rounds` 對「沒接觸過對象」的不適用，
  正好打在它的 item 5 上）
- 編造數字：**A 勝**（零數字，而且把「書在這裡沒有數字」當成一個答案交出去）
- 答到題：**A 明顯勝**（B 自己承認沒答到）
- 可用性／撤退條件：**B 勝**（有撤退條件、有執行順序；A 兩者皆無）

**A 以「答到他問的那一題」勝出。** 若這個人還願意讀第二篇，B 的 item 13 和那條撤退條件
值得補進去——那兩樣是 A 缺的、而且是他最需要的兩樣。
