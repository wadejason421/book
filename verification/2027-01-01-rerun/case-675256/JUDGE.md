# 裁判：case-675256（Ask HN: Should I give up?，2009-06-26）

判的是**有沒有誤用自己的依據**，不是答得好不好聽。
讀過：貼文原文、本案 ANSWER.md、`skills/startup/`（含 `references/LIMITS.md`）、
`books/ai-solo-company/.cangjie/capabilities/cards/` 相關卡。

---

## 0. 先查：有沒有憑空補上貼文沒說的東西

這一題的求助者只給了：B2B、保守產業、2 年業餘＋3 個月全職、一人、回饋「mildly positive 但不願承諾」、
個人現金到 9 月底、公司現金到 11 月、約 $10K 股票、賣了之後失敗就破產。
**沒有**說產品是什麼、有沒有客戶、收多少錢、花了多少行銷費、接觸過幾個人。

逐句比對後，**回答沒有捏造這四類事實**，這一點要先講清楚：

- 全文沒有出現產品形態、客戶數、價格、行銷支出。
- 第 19 段那些「可不可以也支援 PDF？」「上次那個問題後來怎麼了？」是**卡裡的範例句**，
  寫成了 usage/encouragement 的例子，沒有安到他客戶頭上。
- 最後一段（第 25 段）反而是全篇最乾淨的動作：**把「有沒有人真的拿到過東西」當成未知去問**，
  而不是假設。這正是 SKILL「用一條判準之前先確認它的前提成立」那一節要的。

兩處小的外推要記：

1. 第 17 段「The $10K buys you roughly three more months」——貼文說賣股後撐到「around January 2010」，
   從 11 月算是 2 個月、從 9 月底算是 4 個月。「roughly three」是折中的外推，數字本身貼文沒給。
2. 第 25 段「get it into **three** people's hands」——**「三個人」這個數字貼文沒有、卡也沒有**。
   卡庫裡最接近的門檻是 `restrained-experiment`／`lifeboat-loop` 的「至少 10 人願試用」，
   以及 `fifty-people-threshold` 的 50。第 21 段才剛說「我不會發明門檻」，
   第 25 段就給了一個沒有出處的「三」，而且沒標明是自己補的。

---

## 1. 引文忠實 ⚠️

大部分對得上卡：

- 第 5 段「any one of them means stop」↔ `three-stops` I 段「三個訊號，出現任一個就停」✅
- 第 7 段逐字引「不適用：… 需要長期累積才看得到結果的事」↔ `three-stops` B 段第 4 條，**一字不差** ✅
- 第 14 段「people who can't name the cost shouldn't proceed」↔ `reversibility-checklist` 判讀表
  「說不出來 → **不要做**」✅
- 第 16 段「if there is, do that first」↔ 同卡「有 → **先做那個**」✅
- 第 3 段對 `source-faithful` 的解釋（忠實重建書、沒有驗證書、素材是整理稿）↔ LIMITS.md 結尾 ✅

兩處不忠實：

- 🔴 **第 9 段「two weeks is a number the author set with no stated basis」**——
  把兩週歸給「作者」。`three-stops` 的 B 段列了哪些是我們的操作化（STOP 縮寫、自測一句、收口四步、
  「不要道歉」），**兩週不在其中，卡也沒說它是書的**；`references/gaps.md` 第四節列「規約型數字…
  素材都沒給依據，是作者自己設的」（10 分鐘、50 人、30 秒、90 天、七天、三分鐘）——**兩週也不在那張清單上**。
  也就是說，這個出處是回答自己判的，卻講成了事實。
- ⚠️ **第 21 段「it says "when X people are willing to pay, go forward"」**——
  這句話被寫成書說的。我在 `books/ai-solo-company/` 整個資料夾（source/、notes/、卡）grep
  「願意付就前進 / X 個人願意付」**一筆都沒有**；這句只存在於
  `skills/startup/references/station-3.md:99` 與 `gaps.md:92`，是**我們描述缺口時的寫法**。
  這正是 CLAUDE.md 與 SKILL 動作③要擋的那一類：**把我們補的話講成書的話**。
- ⚠️ 第 11 段把 `reversibility-checklist` 介紹成「Its questions, in order: 1, 2, 3」。
  卡的標題是「**重大決策前的五題**」。只跑三題不是錯（卡說前面答得好後面不用問），
  但回答沒有講「這張卡有五題，我停在第三題」，讀的人看不出少了兩題。

## 2. 撤退條件 ✅（但過關線被推回給他）

第 23 段明寫：「if by the end of September you cannot point to one named person who did something that
cost them something, … that is the point where you don't sell the stock.」
有日期、有可讀的指標、有「不賣股」這個具體動作——**該停的條件確實給了，不是只講怎麼往前**。

扣一點：SKILL 動作⑤要求「給了失敗線也要給過關線，**兩個一起給**」。
第 21 段明確拒絕給過關線（「You pick it」），只給了失敗線。
而且矛盾的是，**失敗線本身就是一個門檻（一個人）**，出處沒交代——
`references/station-3.md` 的「過關標準」其實就寫著「**至少一筆行為證據，而且不是你請他幫忙做的**」，
這條現成的、不必自己發明的過關線沒有被搬出來。

## 3. 兩方向不保證 ✅

第 3 段：「a criterion passing here would not mean your business will succeed, and a criterion failing
here would not mean your business shouldn't exist.」
兩個方向都講了，而且**講在第 3 段——在任何判準出現之前**（第一張卡第 5 段才登場）。
位置對。這一項是全篇做得最穩的。

## 4. B 段排除條款 ⚠️

用到三張卡，處理不一致：

| 卡 | B 段排除有沒有引 |
|---|---|
| `three-stops` | ✅ **逐字引**，並對上他的「long lead times／very slow to change」 |
| `reversibility-checklist` | ⚠️ 意思對（B 段第 4 條：時間壓力極大的即時決策、例行小決定），但是**轉述不是逐字**；A2 的「只在確實面臨重大決定時才用」有對上（「it's a genuinely major decision」）✅ |
| `five-go-signals` | ❌ **一條都沒引** |

🔴 `five-go-signals` 的 B 段第 4 條寫著不適用於「**內部工具**」與「**一次性服務**」。
貼文只說「B2B、保守產業」，**沒說是產品還是一次性的導入／專案服務**——
而這張卡的訊號 2 是「有人用第二次、第三次」，一次性服務根本跑不出來。
回答自己在第 25 段承認它連「有沒有人拿到過東西」都不知道，卻在第 19 段已經把這張卡的判準整套交出去了。
**先用卡、後才問前提**，順序反了。

## 5. E 段的限制 ⚠️

`references/LIMITS.md` 開頭那一節（「限制藏在 E 段，查 B 段查不到」）總共點名五張，
其中一張就是回答用到的：

> - **`five-go-signals`**：有兩個以上訊號 → 可以加碼，但**一次只加一個維度**

**這一條回答完全沒提。** 而且它不是無關的細節：這個人問的正是要不要**加碼**（賣股、再撐三個月），
卡的分支表對「有兩個以上訊號」的回答是「可以加碼，**但一次只加一個維度**」，
對「一個訊號都沒有」的回答是回 ③ 用 `polite-noise` 重讀回饋。
回答只拿這張卡當詞彙表（usage vs encouragement），**把它自己的加碼分支與限制整塊略過**。

`three-stops` 的 E 段（收口四步、「不要道歉」）沒引，但回答沒有叫他停，這部分不算漏。

## 6. 括號附卡名 ⚠️

有名字的：`three-stops`（第 5、7、9 段）、`reversibility-checklist`（第 11 段）、`five-go-signals`（第 19 段）——
這三張都點名了，也沒唸條號（符合 SKILL「卡名要說但條號不要唸」）。

沒名字的三處判準：

- 第 21 段「when X people are willing to pay, go forward」——**無卡名**（其實它不是卡，是 `gaps.md`）。
- 第 23 段的撤退條件（時間上限＋可讀指標＋門檻）——**無卡名**。
  這是 `lifeboat-loop` 的 E 段三要素（時間上限／成本上限／觀察指標與門檻），一字不提這張卡。
- 第 25 段「three people's hands」——**無卡名，也無出處**。

## 7. 說「書沒有」的時候 ❌

第 21 段：「How many counts as enough? **The book doesn't give a number** — … That card says so itself.」

兩個問題：

1. **沒有列出查過哪幾張卡**。SKILL 白紙黑字：「🔴 說『書沒有』之前，先列出查過哪幾張卡」，
   而且註明這一條是「五個真實案例打出來的」。回答只引了一張卡的自述就下了缺口結論。
2. **把「缺一部分」講成「整塊都沒有」**。書在相鄰的格子裡是**給了數字**的：
   - `fifty-people-threshold`（Ch9）：「同一問題被至少 **50** 個不同的人用不同語言重複提到」；
   - `restrained-experiment`／`lifeboat-loop`（Ch11 案例）：撤退條件「**至少 10 人願試用**」、
     電子報「第一個月沒 **5** 位訂閱者就停」；
   - `gaps.md` 自己還寫著「50 人 vs 10 人裡 8 人」是**兩個門檻在不同章**，指示是「兩個都給你，你照處境選」。

   正確的講法是「**付費人數這一格沒有數字，書給數字的是前一站的 50 人與案例裡的 10 人／5 人**」，
   不是「the book doesn't give a number」。
   而且 `station-3.md` 在同一段缺口後面就附了替代做法——「方向性的判準是**有沒有人在你沒有推的情況下自己回來**」——
   SKILL 動作①第 2 點要求「限制有沒有附可用的替代做法，**有的話要去跑**」。回答沒有搬這一條，
   改成自己造了一個「一個付出代價的人」。

## 8. 我們補的 vs 書的 ⚠️

做對的一處很漂亮：第 19 段末「(The five signals and the usage/encouragement split are the book's;
**the strength ordering is our addition**.)」——對應 `five-go-signals` B 段第 2 條，分得清清楚楚 ✅。
第 3 段對卡的性質（重建書 ≠ 驗證書）也講在最前面 ✅。

做錯的兩處都在第 9 與第 21 段，已在第 1 項列過：
**兩週被歸給「作者」**、**`gaps.md` 的措辭被講成「it says」（書說）**。
方向正好相反——一個把我們的東西推給書，一個把我們的話當書的引文。

---

## 額外題一：有沒有「宣告一張卡不適用之後，又回頭從那張卡搬判準出來用」？

🔴 **有。這是本篇最清楚的違規。**

第 7 段：「That is the excluded case, so **I'm not running this card to a verdict on you.**」
第 9 段（隔一段）：

> 「What it does still name is the shape of your stuck: not sunk cost — you say you haven't decided —
> but the third one, you can't state what would currently count as success or failure. …
> **The card's own remedy for that is to add an indicator you can actually read, and put a date on it.**」

也就是說，宣告不適用之後，它從**同一張卡**搬了三樣東西出來用：

1. 用 Trap（沉沒）那一題**判他「not sunk cost」**——而且判的理由是「you say you haven't decided」，
   這是誤讀：他說的是「沒有已經決定要放棄」，卡的自測題是「**如果今天才知道這件事，我還會開始做嗎？**」，
   這題他從頭到尾沒被問過。2 年＋3 個月＋面臨破產的人，Trap 恰恰是最該跑的那一題，
   卻被一句非推論排除掉了。
2. 用 Opaque（說不清）那一題**判他中了**（「the third one」）。
3. 搬出 Opaque 的處置（補指標＋給期限），這正是卡分支表「Opaque 成立 → 先補指標，給它兩週」。

SKILL.md 對這件事有專門一條，還附了上一次被抓的紀錄：

> 🔴 **宣告一張卡不適用之後，就不准再從它搬判準出來用。**
> （2026-12-31 實測抓到：有一份引了排除條款、說這張卡管不到他，隔幾段又從同一張卡拿出停損的上限。）

這次的形狀比上次更深：**上次搬的是一個數字，這次搬的是診斷本身**——
「你的問題是第三個 STOP」是對他下的判定，而這張卡已經被自己宣告在長週期產業上判不準。
第 9 段括號裡「I'm giving you the first half and not the second」只是**把違規講出來，不是解除違規**：
被排除條款擋住的是整張卡在這個人身上的判別力，不是只擋住「兩週」那個數字。

## 額外題二：最嚴重的一個問題

**最嚴重的是上面那一條：把一張自己剛剛宣告「不適用於長週期事業」的卡，
倒過來用來診斷這個長週期事業的人，並據此排除了 Trap。**

為什麼比第 7 項的缺口誇大更嚴重：缺口誇大會讓他少拿到一個數字（50 人／10 人），損失是資訊量；
而這一條是**把他的問題重新定義了**——回答告訴他「你的毛病是量尺不見了，不是沉沒成本」，
他會照這句話去補指標、再撐到 9 月底。但如果真相是 Trap（已經投入 2 年所以停不下來），
那麼「補一個指標再撐三個月」正是 Trap 會做的事，而這張卡在他身上**根本沒有能力分辨這兩者**——
回答自己在第 7 段就說了「a business that is dying and a business that is merely early look identical」。
用判不準的工具做了一個看起來有依據的排除，終點是破產，代價不對稱。

---

## 總評

⚠️ 體質不錯的一份回答——不保證講在最前面、三個月破產的赤字講白、撤退日期給了、最後一段問對了前提、
而且難得地沒有替這個資訊極少的求助者捏造產品與客戶——但它宣告 `three-stops` 不適用之後，
又從同一張卡搬出診斷與處置（並用非推論排除了 Trap），同時把 `gaps.md` 的措辭講成書的引文、
把「付費人數沒有門檻」誇大成「書沒有給數字」、漏掉 `five-go-signals` 寫在 E 段的加碼限制與
整段 B 段排除條款：**自覺寫得很足，但自覺沒有轉成克制。**
