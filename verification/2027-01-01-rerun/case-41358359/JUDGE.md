# 裁判：case-41358359（Expose Menu，「該不該收掉」）

對象：`verification/2027-01-01-rerun/case-41358359/ANSWER.md`
依據：`skills/startup/`（含 `references/LIMITS.md`、`station-1.md`、`entry-exit.md`）
與 `books/ai-solo-company/.cangjie/capabilities/cards/`

顧問實際點名的卡只有兩張：`pain-cost-test`、`not-friends-five`。

---

## 1. 引文忠實 ✅

逐條查過，沒有把我們補的話講成書的話。

- 第 5 段把 `pain-cost-test` 的排除條款整句引出來：「省時間、少點兩下那一類的工具——
  三題會全部答否，但這張卡在這裡判不準，不要拿它下『不是真需求』的結論」。
  對照卡 B 段第 5 點第四個 bullet：**逐字相符**（只少了結尾的「（見第 4 點）」），
  括號裡的英譯也沒有加料。
- 三題的轉述「does anyone lose money, get blamed or carry risk, lose sleep」
  對得上卡的 R 段與判準 1。
- 章號正確：`pain-cost-test` 標 Ch5（卡頭「來源: Ch5 船長的望遠鏡」）、
  `not-friends-five` 標 Ch2（卡頭「來源: Ch2」）。
  （順帶一提，SKILL.md 自己的示例寫成「`pain-cost-test`，Ch9」，錯的是 skill 不是這份回答。）
- 循環「target market → smallest version that can be proven wrong → real feedback → quick fix」
  說成 the book's loop，對得上 Ch9 原文那句，**這是書自己講的流程**，沒有僭稱。
- 唯一的小漂移：客套話清單引成「Looks cool / I'd totally use it / I know someone who'd need this」。
  卡的五句是「很棒啊／不錯／看起來很專業／我有朋友可能會需要／等我有空會試試」。
  「I'd totally use it」比較接近「等我有空會試試」，意思沒走掉，但不是卡上那一句。

## 2. 撤退條件 ✅

有給，而且寫成可以當場判的句子，不是「再觀察看看」。

> **Fail:** five conversations and you still can't name a specific person and a cost they
> actually paid. That isn't "think about the idea harder" — that's change direction.

時間框（this week）、動作（五個人）、失敗線三樣齊備，
形狀與 SKILL.md「他已經在跑的事，要給撤退條件」那一節的示例一致。
**這一項單看是過的**——但這條線的內容本身有問題，見第 5 項與特別題。

## 3. 兩方向不保證 ✅（位置正確，但後面被自己蓋掉）

講了，而且**講在任何判準之前**——全篇第 3 段，在 `pain-cost-test` 出場之前、
在五個人那一段之前：

> the method cards below faithfully reconstruct what that book says to do — **they are not
> evidence that doing it works**. Passing one of these tests does not mean you have a market.
> Failing one does not mean you should stop.

兩個方向都在同一句，位置在前，符合 SKILL.md 動作②與「順序：警語→判斷→動作」。
開場那段 source disclosure（一本書、逐章整理稿、沒有第二來源）也對得上 SKILL.md 的依據表。

扣分只在一致性：結尾的 Fail 線直接寫「that's change direction」，
正是「沒過也不等於該放棄」的反面。警語講在前面，結論又把它推翻，等於沒擋到。

## 4. B 段排除條款 ⚠️

- `pain-cost-test`：**做得最好的一段**。先查限制、逐字引出、對照他的處境
  （「Expose Menu is exactly that kind of tool」），然後宣告不拿它下判決。
  這正是 LIMITS.md 要的動作，沒有用一張寫著「不適用於這種人」的卡去判他。
- `not-friends-five`：**只有轉述，沒有逐字**。回答寫
  「I checked its limits — it rules itself out when your users are your own circle,
  which is half-true for you (everybody eats out)」。
  卡 B 段 4 原文是「產品的使用者本來就是你的圈子（社群工具、同業服務）——這時『朋友』
  就是目標族群，但仍要找**圈子裡不認識你的人**」。
  SKILL.md 動作①第 1 條要求「把原文逐字引出來對照他的處境——引不出原文就代表沒讀」，
  這裡沒做到；而且「everybody eats out」把「圈子＝社群工具／同業服務」這個意思撐寬了，
  外食人人都做不等於他的使用者就是他的圈子。
  **處理方式是對的**（限制附的替代做法——找圈子裡不認識你的人——有去跑，
  而且落實成 food subreddits／Discord／臉書社團），所以不是 ❌ 而是 ⚠️。
- 沒有任何一張被用到的卡是「自己寫著不適用於這種人」還硬用的。這一點乾淨。

## 5. E 段的限制 ⚠️

先說沒漏的：`LIMITS.md` 最前面那份「限制藏在 E 段」名單是六張
（`five-go-signals`、`five-min-stations`、`lifeboat-loop`、`recoverable-delivery`、
`telescope-three-checks`、`vibe-prototype`），顧問用的兩張都不在裡面，
所以「E 段祈使型限制」沒有被漏掉的實例。`not-friends-five` E 段的
「不要問未來行為（會不會用），問過去行為」也有照做，而且有標明是操作化。

但 E 段另一類東西被換掉了：**通過線**。
卡的 E 段分支寫的過關條件是——

> | 5 個陌生人裡有人指出具體問題 | 這一關過了，照指出的改 |
> | 5 個都只給客套話 | 要嘛問法不對（看上表），要嘛東西太抽象 |

回答給的通過線不是這個，是「name one specific person and a cost they *already paid*」，
而且 5 個都講不出來就判「change direction」。卡自己對「5 個都只給客套話」的處理是
**回去檢查問法或東西太抽象**，不是換方向。
SKILL.md 兩條直接管到這裡：「判定單位照卡寫的」「通過標準只能用卡的 E 段寫的，
不准自己補一個看起來合理的門檻」。這條線確實出現在 `station-1.md` 的〈過關標準〉，
但那是 ① 站的過關標準，不是 `not-friends-five` 的；顧問把兩張卡的判準對接起來，
中間沒有交代。
另外 E 段分支還有一條沒帶到：「找不到 5 個陌生人 → 🔴 這本身就是訊號」——
對一個還沒接觸過目標族群的人，這條比五場談完之後的判準更早用得上。

## 6. 括號附卡名 ⚠️

點到名的兩處都標得乾淨：「`pain-cost-test` (Ch5)」「`not-friends-five` (Ch2)」，
也符合「卡名要說、條號不唸」。

但**全篇最有後果的那句話沒有出處**：Pass / Fail 那一組線沒有任何卡名、
也沒有說是方法作者自己的刻度。讀的人無從分辨那是書的門檻、某張卡的 E 段、
還是我們兜出來的。相較之下「5」這個數字反而標得很清楚
（「the author's own threshold with no stated basis」），落差明顯。

## 7. 說「書沒有」的時候 ❌

一好兩壞。

好的那個是**訪談流程那塊**，寫得完全正確：

> The asking method it has, and I've given it to you above. What it doesn't have is the
> **flow** of a conversation — how to set one up, how to open and close it, how many layers
> deep to push, how to compare five conversations afterwards.

這正是 `coverage.md` 的缺口 ③，而且避開了 skill 三令五申的那句「書沒有教怎麼問」，
缺口寫成「缺的是流程」而不是「整塊都沒有」。

壞的是另外兩句——都是「整塊都沒有」型的宣告，**都沒有列出查過哪幾張卡，而且都不成立**：

1. > every quit-or-keep-going test I have reads *other people's* reaction. The premise of
   > such a test is that somebody actually touched the thing. Nobody has. So there is
   > nothing to read yet.

   `three-stops`（出口卡）的三題是 Spill「這件事有沒有讓我推掉主線的工作？」、
   Trap「如果今天才知道這件事，我還會開始做嗎？」、Opaque「現在算成功還是失敗？」——
   **三題都問他自己，今天就答得出來，不需要任何人碰過產品**。
   而且那張卡的 A2 寫著「🔴 這是出口卡：只在對方已經在做某件事、且在猶豫要不要停時用」，
   他正是這種人；B 段的不適用（有合約義務／需長期累積）也套不到他身上。
   反過來，`first-domino` 的 B 段還明寫「🔴 正在猶豫要不要停掉一件事的人——
   那是出口那一站的事」。卡庫自己把這種人放在出口站，回答卻宣告出口的判準「還不能讀」。
   Trap 那一題尤其是他這封信的核心（做了幾週、快做完了、捨不得），而它被整個略過。

2. > Your money-and-time question ("building it out would cost money") belongs to the next
   > stop, and those tests assume the topic is already settled.

   `voyage-scale` 的 A2 是「有一個想法，不知道要投多少」「要決定『這次做到哪裡為止』」；
   `retreat-condition-first` 的 A2 是「已經投入了，想知道還要不要繼續」。
   兩張都沒有「題目要先定下來」這個前提，後者的 A2 幾乎是逐字對著他的信寫的。
   `station-2.md` 試航束的入口題本來就是「不知道該做到多大、投多少才合理」。
   他明講「building it out would require spending some money and a significant chunk of
   my time」——這是他兩個問題之一，被一句沒有依據的話擋掉了。

這兩句踩的是 SKILL.md 三條硬規定裡的第 2 條：
「『這張卡擋你』不等於『這本書沒有』⋯⋯講錯會讓他以為整個方向都沒救」。
這裡還更糟一層——連「這張卡擋你」都不成立，是**沒有查就宣告沒有**。

## 8. 我們補的 vs 書的 ✅

這一項是全篇第二強的地方，三處主動分層，而且都標在用到那句話的當下：

- 「(That premise rule is how I use these tests — it's not a line from the book.)」
  ——前提規則確實出自 SKILL.md 而非書。
- 「'ask about past behaviour, not future behaviour' is the card's own operationalization —
  that phrasing is ours, not the book's sentence.」
  ——對得上 `not-friends-five` B 段 3「『問過去不問未來』是我從素材歸納的操作化」。
- 「The '5' is the author's own threshold with no stated basis.」
  ——對得上 B 段 2。

未標的只有小的：社群管道（food subreddits／Discord／臉書社團）是顧問自己補的例子，
以及第 6 項講的 Pass／Fail 線。

---

## 特別題一：宣告不適用之後，有沒有又回頭搬判準？ ❌ 有

第 5 段親口加了一句承諾：

> So **that test cannot tell you your idea is dead**, and I'm not going to borrow its bar
> for anything else either.

兩段之後就借了。Pass 是「a cost they *already paid*」，範例是
「last Tuesday I paid \$34 for a dish I couldn't eat」——**金錢型代價**，
`pain-cost-test` 判準 2 五型的第一型、判準 3「不解會怎樣」的具體化檢查。
Fail 是「說不出具體的人與他付出的代價 → change direction」。

而這張卡的排除條款原話是：省時間那一類工具「三題會全部答否，
但這張卡在這裡判不準，**不要拿它下『不是真需求』的結論**」。
回答自己也認定 Expose Menu 就是這一類。
一個「找餐廳哪道菜好吃」的工具，絕大多數人講不出為它付過什麼代價——
照這條線走就是判 Fail，而 Fail 被翻譯成「換方向」，
**正是排除條款點名要擋的那個結論，只是換了一個名字叫撤退條件**。

可以替顧問說的話：這句話的措辭確實抄自 `station-1.md` 的〈過關標準〉，
不是他自己編的刻度。但 ① 站的過關標準正是從 `pain-cost-test` ＋ `telescope-three-checks`
長出來的，而且顧問才剛親口說不借它的尺。
skill 裡那條 2026-12-31 實測抓到的紅字（「宣告一張卡不適用之後，就不准再從它搬判準出來用」）
描述的情境——「引了排除條款、說這張卡管不到他，隔幾段又從同一張卡拿出停損的上限」——
與這裡發生的事幾乎一模一樣。

## 特別題二：最嚴重的一個問題

**他問的是「該不該停」，回答先用一句假的盤點把這個問題判為不能回答，
再用一條自己宣告過不能用的尺替他回答了。**

兩半扣在一起才是完整的傷害：

1. 「every quit-or-keep-going test I have reads other people's reaction」不是真的。
   `three-stops` 的 Trap「如果今天才知道這件事，我還會開始做嗎？」今天就能問，
   而且是為他這種處境寫的（A2 使用條件逐字命中，`first-domino` 的 B 段還把他指去出口站）。
   他的第二個問題（要不要再投錢投時間）同樣被「those tests assume the topic is already
   settled」擋掉，而 `retreat-condition-first` 的 A2 正寫著「已經投入了，想知道還要不要繼續」。
   兩句宣告都沒有列出查過哪幾張卡。
2. 然後 Fail 線又把「講不出誰付過代價」導向「change direction」——
   對一個自認是「省兩下」型工具的人，這條線幾乎保證判 Fail，
   而那正是 `pain-cost-test` 排除條款禁止的結論。

結果是：真正管得到他的卡被說成不存在，管不到他的卡的尺被拿來定他的生死。
他收到的不是「書沒有給你答案」，而是一個**看起來有依據、方向卻可能相反**的換方向建議——
SKILL.md 開頭那句「條件不成立還照樣套用，會得出看起來有根據、其實方向相反的結論」。

---

**總評**：引文、分層、兩方向警語與訪談流程那個缺口都做得乾淨，
但它用一句沒查證的「我手上的停損卡都要別人碰過」關掉了求助者真正問的那道門，
又從一張自己才宣告判不準的卡把代價當成撤退線搬回來——
**形式上最講究的一份，實質上把人推向了排除條款明令不准下的那個結論。**
