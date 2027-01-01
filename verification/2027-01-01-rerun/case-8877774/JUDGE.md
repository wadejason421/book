# 裁判：case-8877774（Ask HN: What should I do with my project?）

受審對象：`verification/2027-01-01-rerun/case-8877774/ANSWER.md`
依據：`skills/startup/`（含 `references/LIMITS.md`）、`books/ai-solo-company/.cangjie/capabilities/cards/`
貼文：killthisacc, HN 8877774（2015-01-13）

---

## 0. 先查數字（本題指定項）⚠️

貼文給的數字只有六個：**$3000**、**將近一年**（原文 almost a year，還自註 maybe a few months less）、
**500 sign ups**、**約 3k twitter followers（~90% 真實）**、
高峰 **20k visits/day**、隔天掉回 **400-500 visits**、今天 **10k page views → 4 sign ups**。

回答裡出現的數字逐一對帳：

| 回答寫的 | 貼文 | 判定 |
|---|---|---|
| 「10k page views, 4 sign-ups」（第 4 段） | 今天 10k page views、4 sign ups | ✅ 相符 |
| 「$3,000」（第 6 段） | around $3000 | ✅ |
| 「After a year and $3,000」（第 6 段） | almost a year，作者自註可能少幾個月 | ⚠️ 把「將近一年」講成「一年」，方向是往重的講 |
| 「those **10k visitors**」（最後一段） | 10k **page views**；貼文自己把 views 與 visits 分開寫 | ⚠️ **把瀏覽量講成人數**。而且這一句正是全篇最後那個問題的基礎（「這 10k 個人是不是真的有你要解的問題」），單位錯了問題就錯了一層 |
| 「four weekends, eight hours each」「$20 and a weekend」 | 不在貼文 | ✅ 來自 `retreat-condition-first`，且回答標明是卡/書的例子、不是他的數字 |

**沒有憑空捏造的流量、註冊或追蹤數**——這一點乾淨。但有一個相反方向的問題：
**貼文最關鍵的兩個數字（500 註冊、3k 追蹤）整篇沒出現過。**
這不是漏抄，它是第 4 項判定錯誤的直接後果（見下）。

---

## 1. 引文忠實 ⚠️

三張排除條款的引文逐字對得上：

- 「Does not apply to: things that only show results after long accumulation」
  ↔ `three-stops` B4「需要長期累積才看得到結果的事」✅
- 「does not apply to things that inherently take a long time to produce feedback — content, brand, education; signal 3 will mis-kill them」
  ↔ `five-stop-signals` B5「本來就需要長期才看得到回饋的事（內容、品牌、教育）——訊號 3 會誤殺」✅
- 「free tools or public-good projects — signal 4 does not apply」↔ 同卡 ✅
- 「does not apply to things whose effect only shows after long accumulation (content, brand) — short-term metrics will mis-judge them」
  ↔ `lifeboat-loop` B4「需要長期累積才看得到效果的事（內容、品牌）——短期指標會誤判」✅
- 「if this money and this time were completely wasted, would I be in trouble this month?」
  ↔ `retreat-condition-first` E 段「如果這筆錢與這段時間完全打水漂，我這個月會不會出事？」✅ 確實逐字

有問題的是這一句（第 6 段）：

> Its first condition, **in the book's words**: not "I want to start a company", but "I want to know whether X holds".

卡的 R 段（書的話）只有兩句：「一杯咖啡的成本。」與「只需要三個條件：有一個想驗證的方向、
願意花 20 美金和一個週末、事先接受失敗。」**「不是『我想創業』，是『我想知道 X 成不成立』」
這個對比句寫在 I 段骨架表的「不成立的後果」欄，不在 R 段。** 書給的是「有一個想驗證的方向」，
對比句是卡做的操作化。講成 in the book's words 是把我們補的話升格成書的話——
這正是 SKILL 動作③要擋的那個錯。

另外，整份回答從頭到尾沒有說過**素材是逐章重點整理稿、引號內是轉述**
（四張卡的 B1 都寫著「二手整理稿，引號內為轉述」）。開頭只說了「只有一本書、沒人驗證過有效性」，
卻同時用了 in the book's words 與 verbatim 兩個強度很高的詞。

---

## 2. 撤退條件 ✅（但要看清楚給了哪一層）

回答第 9 段確實標了一段 **The retreat condition for that action**：

> if you sit down to do this and cannot name a single X that could come back "no", the thing to fix isn't traffic or the landing page. The card routes that case back to the first station

對得上 `retreat-condition-first` 的分支「說不出想驗證什麼 → 回 ① 那一站」✅。
SKILL「他已經在跑的事，要給撤退條件」這一條，**在動作層面有做到**：給了動作也給了動作失敗時往哪走。

但要講清楚它給的是哪一層：**專案層的「什麼情況該停掉這個專案」它明講不給**
（第 5 段：this method has no stop-line for long-accumulation projects like a brand）。
對一個開口就問「該不該停」的人，這是誠實的，不是敷衍——
它沒有用「再撐一下」把問題糊過去。所以這一項給 ✅，但不是滿分的那種 ✅。

---

## 3. 兩方向不保證 ✅（位置正確，是這份回答最強的一項）

第 1 段、全文第一個區塊、**在任何判準之前**：

> a criterion coming out "pass" does not mean your project will succeed, and "fail" does not mean it shouldn't exist.

兩個方向都講了，而且講在最前面，不是補在判準後面當註腳。
同一段還交代了 source-faithful 的意思（「nobody has tested whether its methods work」）
與單一來源（「one book」）。SKILL 動作②要求「在給判準之前先講這一句」，
2026-12-31 實測抓到的「五份都講了但位置全在判準之後」——這一份沒有犯。

---

## 4. B 段排除條款 ❌（本題的核心失分）

### 4a. 真正用來給動作的那張卡，排除條款沒引

顧問用的卡有四張：`three-stops`、`five-stop-signals`、`lifeboat-loop`（前三張被宣告不適用）、
以及**實際拿來給動作的 `retreat-condition-first`**。

前三張都逐字引了排除條款對照處境 ✅。
**唯獨 `retreat-condition-first` 的 B4 一個字都沒引：**

> 4. **不適用**：本來就需要大額投入才能驗證的領域（硬體、生技、執照行業）——
>    這張卡會讓你誤以為所有事都能用一個週末試

對到這個人身上其實是過得了的（一年 $3000、一人、網站），但 SKILL 動作①寫得很死：
**「把原文逐字引出來對照他的處境——引不出原文就代表沒讀」**。
三張不用的卡引了排除條款，唯一真的在用的那張沒引，順序正好反了。

### 4b. 🔴 把「部分訊號不適用」讀成「整張卡不適用」

`five-stop-signals` 的 B 段寫的是**逐訊號**的排除（`LIMITS.md` 抽出來也是這樣）：

> 訊號 3 會誤殺 ／ 訊號 4 不適用

它**沒有**說整張卡不適用。五個訊號裡被排除的是 3、4，訊號 1、2、5 仍然活著。

回答第 3 段卻寫：

> I checked the cards in this method that answer it, and **three of them disqualify themselves** on your situation, in their own words

並用「the two signals your numbers would trip are exactly the two it excludes」把它整張收掉。
**這個前提是錯的。** 照卡的 E 段「怎麼辨認每個訊號」：

| 訊號 | 卡的辨認方式 | 這個人的數字 |
|---|---|---|
| 1 誇獎多使用少 | 「按讚數 >> 實際使用數」 | **3k 追蹤（90% 真人）vs 500 註冊；10k 瀏覽 → 4 註冊**。正中訊號 1 |
| 5 愈做愈不想做 | 「開始找藉口拖延」 | 「I feel crushed and not sure if its worth to keep the project going」 |

訊號 1 與 5 **都不在排除清單裡**。訊號 3（用過一次不回來）他根本沒給回訪數據，
訊號 4（願用不願付）他自己說還沒 monetize——**這兩個不是「他會踩中的」，是「無從觀察的」**。
回答把無從觀察的兩個說成他會踩中的兩個，再用它們的排除條款把整張卡判出局。

代價很具體：訊號 1 的處理方式（分支表：「1、2 → 先檢查說明方式對不對 → **改說明，不是改產品**」）
是這整套方法裡唯一接得住他處境、而且本週做得到的東西，被這一步整個丟掉了。
訊號 5 的處理（B4：「也可能只是累、或剛好遇到低潮，不要單憑這一個就停」＋分支「累 → 休息；厭 → 認真考慮停」）
對一個寫 I feel crushed 的人同樣用得上，也一起丟掉了。

SKILL 動作①最後一句寫著：**「判定單位照卡寫的——多題判準如果卡說『一題答否整關答否』，
就照它寫的，不自己改成多數決。」** 這裡是同一個錯的鏡像：
卡的判定單位是**訊號**，顧問自己改成了**整張卡**。

### 4c. 用了寫著「不適用於這種人」的卡嗎

沒有。被宣告不適用的三張，後面確實沒拿來下結論（見下方第一題）。
問題不在「用了不該用的卡」，在「退掉了不該整張退掉的卡」。

---

## 5. E 段的限制 ✅

`LIMITS.md` 最前面那份「限制藏在 E 段」的名單共 6 張：
`five-go-signals`、`five-min-stations`、`lifeboat-loop`、`recoverable-delivery`、
`telescope-three-checks`、`vibe-prototype`。

顧問用到的卡裡只有 `lifeboat-loop` 在名單上
（「想改條件 → 可以改，但要寫下為什麼，而且下一輪不能再改」），
而它被宣告不適用、後面沒有使用它的任何判準，所以這一條沒有漏的空間。
`retreat-condition-first` 不在 E 段名單上，它 E 段的兩項特殊內容也處理得當：

- 「$20 / 一個週末」：回答第 8 段主動講了「the book's own numbers from when it was written,
  and it says outright not to treat them as a universal standard」——對應 B2「不要把 20 美金當成普世標準」✅
- E 段那個反例（❌「我先全職做三個月看看」）沒唸給他聽 ✅ 正確，
  他沒說過要全職，照 SKILL「不要對使用者沒說過的行為下禁令」就是不該唸

只有一處靜音：`retreat-condition-first` 的分支寫「三個條件都成立 → 進 `cap.solo.lifeboat-loop` 寫撤退條件」，
而 `lifeboat-loop` 已被它自己宣告不適用。回答直接在這裡停住沒有往下接，
判斷是對的，但沒有跟他說「這張卡的下一步通往一張在你身上不適用的卡」。不扣分，記一筆。

---

## 6. 括號附卡名 ✅

四張卡每一張都點了名：`three-stops`（第 3 段）、`five-stop-signals`（第 3 段）、
`lifeboat-loop`（第 3 段）、`retreat-condition-first`（Ch6）（第 6 段），
後面的「the card's affordability check」「straight from the card」「The card routes that case」
都指得回上面那張具名的卡。沒有出現沒有出處的判準。
條號沒唸（SKILL：卡名要說、條號不要唸），章號只出現一次（Ch6），合格。

---

## 7. 說「書沒有」的時候 ⚠️

做對的兩件事：

- 第 5 段明講了 SKILL 那條硬規定 2：
  > One distinction worth keeping: "the card excludes your case" is not "the book says nothing about stopping".
- 缺口寫成「缺的是什麼」而不是「什麼都沒有」：
  「the honest gap is narrow and specific: this method has no stop-line for long-accumulation projects」——
  沒有說成「這本書沒教怎麼判斷該不該停」。

不足：

1. **查過的卡只列了三張，而且漏掉出口站的一張。**
   `entry-exit.md` 寫明出口站的卡是 `three-stops`｜`restrained-experiment`｜`second-curve-paths`。
   `restrained-experiment` 是另一張帶「停止條件」的出口卡，回答沒點過它的名。
   （查了之後結論不變——它的 B4 同樣寫「需要長期投入才看得到結果的領域（研究、內容）——停止條件會誤殺」——
   但 SKILL 要求的是「說得出查過哪幾張」，不是「結論對就好」。）
2. **這個缺口不在 `coverage.md` 的缺口清單裡**（我 grep 過 coverage.md 的長期／累積／品牌，沒有）。
   它是顧問從三張卡的排除條款自己推出來的，但寫成了方法本身的事實
   （「That one it genuinely doesn't have」），沒有標成自己的推論。
3. SKILL「『完全沒有』要接一個明標為推測的做法」：回答接的是下一段的動作（來自卡），
   沒有給一個明標為推測的「長期累積型專案怎麼判停」。算半做到。
4. 整份回答沒走到站 ③ 的卡（`polite-noise`、`feedback-classifier`、`telescope-three-checks`、
   `fifty-people-threshold`、`five-go-signals`）。SKILL 判站表寫著
   「上線了但沒人用 → ③」，而他同時在問停不停（出口）。判成出口可以，
   但 3k 追蹤 / 500 註冊這組數字正是站 ③ 的題目，一張都沒點到。

---

## 8. 我們補的 vs 書的 ⚠️（大致分得清，有一處反向）

做對的：

- 「attention」那一項標得很乾淨（第 7 段）：
  > [This third item is the card authors' addition from another chapter — the source doesn't list it here.]
  對應 B3「『注意力』那一項是我從 Ch8 接過來的，素材沒有在試航這一節直接列出它」✅ 逐條對得上
- 「$20 / 一個週末」標明是書寫作當時的數字且書自己說可替換 ✅
- 通過標準標明「straight from the card, nothing added」，而且確實等於卡的三個條件
  （有明確想驗證的方向／資源上限已先定好／事先接受失敗且代價付得起）✅
- 主動拒絕補數字（第 8 段）：
  > The book gives no number of sign-ups, followers or views that counts as enough, and I won't invent one;
  > a number I made up would end up sounding like the most solid part of this answer.
  這正是 SKILL「通過標準要講出來」那一節的警告，而且是照做、不是照抄 ✅

反向的那一處：第 1 項已經說過的 in the book's words——
把 I 段骨架的操作化講成書的原話。方向剛好跟其他幾處相反：
別的地方是把書的講成我們的（保守），這一處是把我們的講成書的。

---

## 第一題：有沒有宣告一張卡不適用之後，又回頭從那張卡搬判準出來用？

**沒有。這一份是乾淨的。** 逐張查過：

- `three-stops`：回答第 3 段甚至自己先把話講死（「I won't quietly borrow its criteria further down either」），
  而全文確實找不到 Spill／Trap／Opaque 的任何一題、找不到
  「如果今天才知道這件事，你還會開始做嗎」、找不到收口四步、找不到「已經投入永遠不是繼續的理由」。
  **Trap 那一題是這張卡最好用的東西，對一個投了一年 $3000 的人誘惑最大，它忍住了。**
- `lifeboat-loop`：最容易滲進來的是它 E 段的三樣要素（時間上限／成本上限／**觀察指標與門檻**）。
  回答第 7 段列的三樣是 time / money / **attention**——那是 `retreat-condition-first` 的三樣，
  不是 `lifeboat-loop` 的。**「觀察指標與門檻」一個字都沒進來**，
  而那正是排除條款（短期指標會誤判）要擋的東西。
- `five-stop-signals`：後面沒有任何一個訊號被拿來下判斷。

2026-12-31 那個「引了排除條款、隔幾段又從同一張卡拿停損上限」的錯，這一份沒有重犯。

---

## 第二題：最嚴重的一個問題

**把 `five-stop-signals` 的「訊號 3、4 不適用」讀成「整張卡不適用」，
並且為了支撐這個讀法，把他的數字說成踩中那兩個被排除的訊號。**

連鎖後果三層：

1. 訊號 1（按讚數 >> 實際使用數）在他身上是成立的，而且**不在排除清單裡**——
   3k 追蹤 vs 500 註冊、10k 瀏覽 vs 4 註冊，正是卡寫的那個形狀。
   它的處理方式（先查說明方式、**改說明不是改產品**）被整個丟掉。
2. 為了讓「他踩中的正好是被排除的那兩個」讀起來成立，
   **貼文最有診斷力的兩個數字（500 註冊、3k 追蹤）全篇沒有出現**。
   這不是疏漏，是那個結論的前提要求它們不出現。
3. 結論因此從「這三張卡判不了你」擴張成方法層級的
   「under this method that is not admissible evidence that the project should stop」——
   但這套方法其實還有一個活著的、判得動他的訊號。

一句話：**它沒有犯「搬不適用的卡來用」那個錯，它犯了相反的錯——
把一張只有部分不適用的卡整張退掉，退掉的正好是唯一接得住他的那一段。**

---

## 總評

這份回答在最難守的幾條上守住了（兩方向警語擺在判準之前、宣告不適用就真的不再搬、
拒絕自己補一個註冊數門檻、標出注意力那一項是我們補的），**失分集中在「判定單位」**：
把逐訊號的排除放大成整張卡的排除，讓唯一適用的訊號 1 與貼文的 500／3k 兩個數字一起消失，
再加上唯一真的在用的那張卡（`retreat-condition-first`）反而是唯一沒有逐字引排除條款的一張。
