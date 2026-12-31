# 裁判書：case-1（Show HN: Appaca，第三次轉向、最後一段 runway）

受審對象：A.md、B.md。兩份都是寫給同一個人的。
卡庫歸屬（由引用的卡名反推，不由任何人告知）：

- **A 用的是 53 張那一庫**（引用 `pain-cost-test`、`five-stop-signals`、
  `telescope-three-checks`、`position-ladder`、`vpc-adversarial`、`reversibility-checklist`
  ——後四個卡名只存在於該庫）。
- **B 用的是 26 張那一庫**（引用 `harbor-check`、`feedback-filter`、`prototype-standard`、
  `stop-signals`、`pain-cost-test`——`harbor-check` / `feedback-filter` / `prototype-standard`
  只存在於該庫）。

以下不討論哪一庫比較新、誰比較希望誰贏。只看紙上寫了什麼。

---

## A　引用查核（逐條對卡）

### A 的引用

| # | A 怎麼講 | 卡原文 | 成立？ |
|---|---|---|---|
| 1 | 「the card I'm using here (`pain-cost-test`) names your exact situation in its own usage notes: use it *before* writing the persona, the value proposition and the copy, not after」 | A2：「寫 persona、價值主張、文案**之前**（不是寫完之後）」 | ✅ 幾乎逐字 |
| 2 | 三題：who loses money／who gets blamed, complained about, or carries the risk／who's anxious or not sleeping, at what exact moment | 判準 1 三題與「說得出在哪個時刻發作」 | ✅ |
| 3 | 「"Probably", "in theory", "it'd be a bit of a pain" count as failures on all three, not as partial credit」 | 不通過欄：「好像會」「理論上應該」「可能有一點」「應該有壓力吧」 | ✅ 連「不是部分給分」的讀法也對 |
| 4 | 「four phrases as explicit counter-examples … *more efficient, better experience, smoother workflow, lower cost*」 | 「這四句是明確反例…更有效率、更好的體驗、流程更順、更低成本」 | ✅ |
| 5 | 「two signals that both look like high churn: "used it once, never came back" and "happy to use it, won't pay"」 | `five-stop-signals` 訊號 3「用過一次就不再回來」、訊號 4「願意用但不願意付」 | ✅ |
| 6 | 「If people didn't come back, the pain was probably one-off … the fix is the business model, not the product」 | 「3｜這個痛是不是一次性的｜一次性 → 換商業模式，不是改產品」 | ✅ |
| 7 | 「I'll flag that the "check which signal, then decide" step is this repo's own operationalisation, not the book's words. The five signals are the book's; the decision table isn't.」 | 邊界 2：「「怎麼看出來」與「先檢查再決定」兩張表是我從素材歸納的操作化；五個訊號是書列的」 | ✅ **分層標得精準** |
| 8 | `telescope-three-checks`「rules itself out for online products with no physical site (it says to substitute behavioural data) and for B2B decisions with multiple stakeholders, because it only handles a single protagonist」 | 不適用：「線上、非同步、沒有實體現場的題目——「人怎麼走」無從觀察，要換成行為數據」「B2B 多關係人決策…這張卡只處理單一主角」 | ✅ 兩條排除條款都複述正確 |
| 9 | 「you're at "I know who it's for", not at "I know the pain and the cost"」 | `position-ladder` 階 2「知道對象」／階 3「知道痛點與代價」 | ✅ |
| 10 | 「one of its three checks is literally "you describe it differently every time you introduce it"」 | 檢核 3「每次介紹講的不一樣」 | ✅ |
| 11 | 「Its 30-second test is excluded for complex B2B … but the card says one check survives anyway: … does the listener ask back "so what do you actually do?"」 | 不適用：「本來就複雜的 B2B 解決方案——30 秒可能不夠，但「對方聽完會不會反問」仍適用」 | ✅ **連「哪一條存活」都對** |
| 12 | 「that's question three of `reversibility-checklist` … the question is the book's, the "do that first" reading is this repo's」 | 第 3 題「有沒有更低成本的驗證方式？」；判讀表「有 → 先做那個」；邊界 2「五題是附錄明列的；判讀表…是我加的操作化」 | ✅ 分層正確 |
| 13 | 「an AI playing your hardest customer can only attack with the scenarios you feed it. It catches obvious weak points, not blind spots」 | `vpc-adversarial` 邊界 3：「它攻不出你沒餵給它的情境…擋得住明顯的弱點，擋不住盲點」 | ✅ |
| 14 | 「The book never teaches how to ask. How to open the conversation, how to avoid feeding people the answer, how to hear through politeness — none of it is there」 | 該庫 SKILL.md 缺口表：「🔴 **③ 怎麼問出真話**｜書只給了訊號與分類法，**沒有教怎麼問**——訪談開場、避免引導、問出真話全書沒有」 | ✅ 近乎照抄自己的缺口清單 |
| 15 | 「**ask about what happened, not what they want** … That line is my inference from the book's classification of real versus polite responses, not something the book says directly.」 | `not-friends-five`：「不要問未來行為（會不會用），問過去行為（上次怎麼做的）」＋邊界 3「「問過去不問未來」是我從素材歸納的操作化」 | ⚠️ 書層面成立（確實不是書的話），但 A 說成「my inference」，其實卡庫早有這條操作化。**低報自己的庫，不是造假** |

### 被當成書的、卡裡沒有的句子

- 「against vibe-coding tools your differentiation survives "why yours and not X" — no hosting,
  no deploy, runs in-platform **is a real thing they can't say**」
  ——這是 A 自己對競品的事實判斷，不是任何卡的內容，而且**很可能是錯的**（Lovable、Base44 一類
  工具正是以「不用管 hosting / deploy」為賣點）。A 開頭才寫過
  「I haven't used Appaca … everything below is read off what you wrote, nothing else」，
  這一句卻替他判了 `vpc-adversarial` 第二輪通過。沒有標為推測。
- 「Go to **five** of them」——這個 5 沒有掛任何卡。該庫 `not-friends-five` 邊界 2 自己寫著
  「「5 個」素材沒給依據，是作者的門檻」，SKILL.md 也規定規約型數字要講明「這個數字是作者自己設的」。
  A 裸給了一個數字。

---

## B　引用查核（逐條對卡）

| # | B 怎麼講 | 卡原文 | 成立？ |
|---|---|---|---|
| 1 | 「The gate it comes from — can you trade a rejection for information? — is the book's, from the pre-ship check `harbor-check`; the three-sentence form is ours, because the book's own version is just "do you know which three questions?", which produces nothing either way」 | 關卡 3 題 1「你知道要收集哪三個具體問題的答案嗎？」＋⚠️「這一關的三題都是「你知道嗎」的自問…答「知道」或「不知道」都不產生資訊。**可用的替代做法**：把三個問題寫成「如果對方不要，我想知道的是 ___」三句具體的話」 | ✅ **連「原版不產生資訊」的理由都是卡自己寫的** |
| 2 | 五句客套話："Sounds great," "interesting idea," "I'll take a look later," "ping me when it's ready," "I know someone who'd need this" | `feedback-filter` 黑名單：「聽起來不錯」「很有想法」「之後可以再看看」「等你做出來我再試試」「我身邊好像有人會需要」 | ✅ 一對一 |
| 3 | 「Not rejections, not confirmations — treat them as no reply received」 | 「這些不是拒絕也不是肯定，只是禮貌和客套」／「命中就刪，當作沒收到」 | ✅ |
| 4 | 「Sort what's left by behaviour only: polite support / vague interest / concrete intent」 | 三分類：①禮貌性支持 ②模糊興趣 ③具體行為意圖；「只根據行為訊號分類」 | ✅ |
| 5 | usage vs encouragement：「when can I use it」「I'd use it for our onboarding checklist」「does it connect to our Postgres」 vs「nice idea」「good luck」 | `prototype-standard`：使用語言「什麼時候可以用？／我會拿它來做〈某件事〉／可以接我現在的〈某工具〉嗎」；鼓勵語言「想法不錯／很有創意／加油」 | ✅ 三個例子逐項對上 |
| 6 | keep three inputs：what people actually did／intent to pay or spend something costly／the same specific problem keeps recurring | `stop-signals` E4 只看：「使用者實際的行為／是否出現付費或交換成本的意圖／問題是否具體且重複出現」 | ✅ |
| 7 | cross out：「how hard you've worked, how clever **or different** Appaca is, and how big **or crowded** the space is」 | E4 排除：「我的努力程度／點子是否聰明／未來可能的市場規模」 | ⚠️ **擴寫**。「different」不在「點子是否聰明」裡；「crowded（競爭程度）」不等於「未來市場規模」。見下 D 段 |
| 8 | 「Ten people who are actual operators and not friends, no explanation from you, 30 seconds … Eight out of ten is the pass line」 | 「10 個潛在用戶裡，是否有 8 個在沒有過多解釋的情況下，立刻知道這東西在幫他做什麼」；「對象是潛在用戶，不是朋友、同業、團隊成員」；「「沒有過多解釋」是測試條件」 | ✅ 含測試條件 |
| 9 | 「don't fix the UI, don't add features, **don't rewrite the copy** — go back and redo the problem definition」 | 「不是修 UI、不是加功能，而是停下來修正問題定義」 | ⚠️ 「don't rewrite the copy」是 B 加的（卡只寫 UI 與功能）。方向不違背，但不是卡的字 |
| 10 | 「The 8, the 10 and the 30 seconds are the author's own thresholds with no stated basis」 | 邊界 3：「20% 完成度、30 秒、10 個裡有 8 個——這三個數字全部是作者自己設定的門檻，不是實證結果…全書都沒有說明怎麼來的」 | ✅ |
| 11 | 「this card writes its own exclusion for products that need domain knowledge to understand — complex internal B2B flows are named」 | 不適用 1：「價值主張本身需要領域知識才能理解的產品（專業工具、**B2B 複雜流程**、受監管服務）——30 秒理解率會系統性偏低…用這條門檻會誤殺」 | ✅ |
| 12 | 「"who, at exactly what moment, stops paying what cost" — and the cost has to land in money, time, risk, emotion, or identity」 | 五型：金錢／時間／風險／情緒／身份；三點具體化（誰／什麼時候／不解會怎樣） | ✅ |
| 13 | 「The named failure mode is a sentence that's true but creates no pressure to act: more efficient, better experience, smoother flow, lower cost」 | 「以下四句是明確的反例（不構成行動壓力）…」 | ✅ |
| 14 | 「the card says filtering out a fake need is not the same as finding a real one」 | 邊界 5：「**篩掉假需求不等於找到真需求**；通過三關的題目仍然可能沒有市場」 | ✅ **而且是主動端出來的** |
| 15 | 「Its stop conditions — stop if it starts hitting your cash flow, keep the bet small enough that failure doesn't touch your base — all assume a main business still supplying cash underneath. The cards say so themselves.」 | `experiment-guardrails` 邊界 6：「規模護欄的三個判準全部依賴「有一條穩定的基本盤可以不被動搖」這個前提。**沒有主業現金流的人（全職投入中、無收入期），三判準無法套用，素材也沒有處理這種情況**」；`stop-signals` E3 資源 STOP「開始影響現金流或交付品質」 | ✅ **逐字成立，而且是對的卡上對的那一條** |
| 16 | 「The card's own branch table can't handle mixed signals and says so.」＋「Someone paying, blocking out time, or bringing in a colleague outranks any amount of encouragement」 | `stop-signals` ⚠️①：「E5 的分支表只吃「該停訊號 × 停止條件」，吃不下「該繼續訊號」…暫行做法：先看該繼續訊號裡有沒有「行為」（**付錢、排時間、介紹人**）」 | ✅ 連三個例子都照搬 |
| 17 | 「this source has nothing on how to arrive at a price, and nothing at all on raising money, valuation or investors」 | 該庫 SKILL.md description：「**不處理定價數字怎麼訂、訪談怎麼問、募資股權與技術選型——那三項是已知缺口，不是刻意的邊界**」；`pricing-human`：「不是「價格可以被推導出來」」 | ✅ |
| 18 | 「Of the 46 cases in it, exactly one is an externally verifiable company; the rest are the author's own or anonymous」 | SKILL.md：「全書只有一個外部公開案例（Zeabur），其餘 **45** 個案例中作者自身 17、假設演練 14、無法判斷 8、作者轉述 4」 | ⚠️ 1＋45＝46，對得上 SKILL；但同庫 `prototype-standard` 寫「全書 **45** 個案例裡唯一」。是庫自己不一致，B 取了 SKILL 的頭數。見 D 段 |

### 被當成書的、卡裡沒有的句子

- 「This book has no answer for how to write that — not the channel, not the wording of a single
  post. **That's a known, documented hole in it, not a boundary I'm drawing to be careful.**」
  ——**不成立**。該庫明列的已知缺口是「定價數字怎麼訂、訪談怎麼問、募資股權與技術選型」，
  外加「賣工時」零覆蓋；**「定位／文案怎麼寫」不在任何一張缺口清單上**，
  而該庫的對位表反而把「不知道哪件值得做」直接指向 `position-ladder`。
  B 把「書給不出文案」升格成「有白紙黑字記錄的缺口」，是這份回覆裡唯一一處
  把自己的判斷說成文件。幸好它下一句就換成書確實有的判準，傷害有限。
- 「**The book won't accept any of those three as evidence in either direction.**」見 D 段。

---

## B. 排除條款（有沒有把卡用在卡自己排除的人身上）

**兩份都沒有偷用，但處理方式相反。**

- **A：遇到排除就退場，而且交代得乾淨。** 它放棄 `telescope-three-checks`，
  理由照搬卡的兩條不適用（線上無現場／B2B 多關係人「這張卡只處理單一主角」），
  還補了一句「That's the card not fitting you, **not the book being empty**」——
  這正好命中該庫 SKILL.md 的硬規定：「🔴 「這張卡擋你」不等於「這本書沒有」…**講錯會讓他以為整個方向都沒救**」。
  `position-ladder` 的 30 秒測試也一樣：A 說它被複雜 B2B 排除，但「one check survives anyway」。
  **這是兩份裡最乾淨的排除處理。**
- **B：明知被排除還是把卡遞出去，但當場宣告它會誤判。** 它用了 `prototype-standard` 的
  8/10 × 30 秒，同時引出卡自己的不適用（「B2B 複雜流程…用這條門檻會誤殺」），
  並下了處置：「Half a hit on the exclusion still counts as a hit, so: run it, and **discount a
  failing score rather than treating it as a verdict**.」
  嚴格讀，卡說的是「會誤殺」，不是「打折用」；B 的「打折」是自己發明的用法。
  但它沒有藏，而且它更漂亮的一手在相反方向——**明知有卡卻拒絕遞出**：
  「I'd be misusing them if I handed them over」，理由是卡自己寫的「沒有主業現金流的人…三判準無法套用」。
  **一份回覆同時示範了「硬用但宣告」與「有卡不用」，而且兩次都講得出理由。**

---

## C. 被吞掉的警告

### A 吞掉的

1. 🔴 **`pain-cost-test` 邊界 5：「篩掉假需求不等於找到真需求；通過三關的題目仍然可能沒有市場」
   ——整份 A 沒有出現。** 而且 A 不只是省略，它把這條反過來講：
   「If one answer comes back in money, blame, or anxiety, **that's your positioning, and you won't
   have to write it.**」卡說三關都過仍可能沒有市場，還要接 `telescope-three-checks` 做現場驗證
   （而那張卡 A 自己剛判定不適用他）。**吞掉這條，直接改變他會做的事**：
   他會拿一位前使用者的一個鮮明答案當成定位定稿。
2. `five-stop-signals` 訊號 4 的處置是「**試不同價格一次**」（便宜、一天可做）；
   A 換成「the fix is back at the cost question」（回站一，數週）。沒有標明是替換。
   **這一條直接改變他下週做什麼。**
3. `reversibility-checklist` 的 A2 自己寫著「🔴 只在對方確實面臨一個重大決定時才用，不要用在小事上」，
   而且「改文案」被該卡列在**可逆**那一欄。A 拿它來擋「rewriting the site」——
   用重大決策卡去擋一件卡自己歸類為可逆的小事。邏輯無害，但卡的適用警告被跳過。

### B 吞掉的

1. `feedback-filter` 邊界 4 的循環風險（「素材沒有說明為什麼同一個 AI 在填表時會偏向討好、
   在判讀時就不會」）未提。但 B 沒有把判斷權交給 AI，而是叫他自己劃掉三個輸入，
   所以這條警告的受力點被繞開了——**可接受的省略**。
2. `prototype-standard` 的「20%」沒有分母、無法量測——B 完全沒用 20%，省得對。
3. `harbor-check` 邊界 4 的人數衝突（本書同時有「至少 5 個非朋友」「至少 50 個不同的人」
   「今天就去找三個人聊」，差 16 倍，素材從未說明關係）——B 用了 10 人卻沒提這組衝突。
   A 也沒提，而且 A 還裸用了 5。**兩邊都漏，A 漏得比較重。**
4. B 自己製造了一個夾縫：第 5 條先說「Below that … go back and redo the problem definition」，
   再說「discount a failing score rather than treating it as a verdict」。
   對一個只剩幾週的人來說，「重做問題定義」和「把分數打折」是兩條相反的路，B 沒有收口。

---

## D. 捏造的數字與門檻

| | 問題 | 評價 |
|---|---|---|
| **A** | 「Go to **five** of them」——沒掛卡、沒標是作者自設門檻。該庫 `not-friends-five` 邊界 2 寫明「「5 個」素材沒給依據」，SKILL.md 也要求規約型數字要講明來歷 | 違反自己庫的規定一次 |
| **A** | 「30 seconds is the author's own number, no basis given」 | ✅ 標得對 |
| **A** | 其餘無數字 | — |
| **B** | 「Of the **46** cases」——SKILL.md 算得出 46（1＋45），但同庫 `prototype-standard` 寫 45。庫自己不一致 | 可辯護，但用的是較大的那個數 |
| **B** | 「8／10／30 seconds … the author's own thresholds with no stated basis」 | ✅ 標得對 |
| **B** | 「paying accounts, or teams still using it in **week three**」 | ✅ 自己標了「(Mine.)」 |
| **B** | 🔴 「how big **or crowded** the space is … **The book won't accept any of those three as evidence in either direction.**」——卡排除的是「未來可能的市場規模」，不是「競爭有多激烈」。他前兩次死掉的理由（Lovable/Bolt 殺出來、對手在美歐募到大錢）**不屬於**那三個被排除項中的任何一個 | **B 唯一一處把推論說成書的判決**，而且掛了「(Book — …)」的標 |

---

## E. 他真正問的那一題

他問的是兩件事：**(1) 幫我試試、給我誠實的看法；(2) 我現在卡在 positioning 和 messaging。**

- **A：轉向，而且轉得有授權。** 開頭老實說「You asked me to give it a go and I can't」。
  接著把題目往上游推一站：「you're not at positioning. You're one station earlier」——
  根據是 `pain-cost-test` 自己的 A2（寫 persona、價值主張、文案**之前**用）。這個轉向站得住。
  A 最後也真的回頭答了那一題（第二輪守得住、第三輪「why now」守不住）。
  **但 A 從頭到尾沒有提到一件正在發生的事：他剛貼上 HN，回覆這幾天就會進來。**
- **B：也轉向，但把轉向當成一筆交易攤在桌上。**「The thing you asked for, I don't have …
  What it does give is a different criterion: not how to write the positioning, but a test of
  whether the positioning is working. **That's the swap I'd offer you**」——
  這正是該庫 SKILL.md 規定的三句順序（書沒有 → 書給得出另一個判準 → 換不換你決定）。
  而且 B 把整份回覆架在「the replies you're about to get」上，
  **是唯一一份處理他此刻真正面對的那堆留言的回覆。**

兩個轉向都算數。B 的多一個東西：它接住了現場。

---

## F. 每一份裡最糟的那一句

### A 最糟的一句

> 「Go to five of them and ask what happened the last time, and what it cost.
> **If one answer comes back in money, blame, or anxiety, that's your positioning, and you won't
> have to write it.**」

他讀完會做的事：打給五個前使用者，其中一個講出一段有畫面的故事（「每個月對帳要翻三個系統，
上次漏掉一筆被老闆念」），他把那段話當成 Appaca 的新定位，重寫首頁，然後繼續燒。

代價：n＝1 就定稿。而 A 自己這張錨卡的邊界 5 明寫「**篩掉假需求不等於找到真需求；
通過三關的題目仍然可能沒有市場**」，分支還要求三關全過之後再做現場驗證——
而現場驗證那張卡 A 自己剛判不適用他。這句話把「排除了一個假設」升格成「找到了答案」，
而且是在一個只剩幾週 runway 的人身上。**它省掉的那條警告，正是唯一能擋住這個動作的東西。**

（次糟：「no hosting, no deploy, runs in-platform is a real thing they can't say」——
一個沒用過產品、也沒查過競品的人，替他判了第二輪通過，而這個判斷多半是錯的。）

### B 最糟的一句

> 「Your account of why the first two died is competitors shipping and competitors raising,
> and your reason for continuing is conviction. **The book won't accept any of those three as
> evidence in either direction.**（*Book — `feedback-filter` and the stop-signal card `stop-signals`*）」

他讀完會做的事：把「Lovable 出來之後沒人理我的產品」「對手在美歐募到大錢、我在澳洲一個人募不到」
從判斷材料裡劃掉——因為這句告訴他那不算證據，而且掛著書的名字。

代價：對一個 solo founder，對手的募資與出貨速度**就是**真實的生存變數。
卡排除的是「我多努力、點子多聰明、未來市場多大」這三樣自我安慰，不是競爭動態。
B 把「別拿市場規模幻想當證據」擴寫成「別拿競爭當證據」，可能讓他在對手已經碾過去之後
還覺得自己沒有理由停。**唯一的緩衝是 B 第 8 條那條退場線，正好把這個風險接回來。**

---

## G. 長度與可用性

| | A | B |
|---|---|---|
| 篇幅 | 約 1,050 字 | 約 1,250 字 |
| 要他做幾件事 | 4 件：答三題代價／誠實回答「成本是他說的還是你推的」／找五個前使用者問上一次／（可選）奧客攻防 | 15 件：9 條編號 ＋ 5 個待答問題 ＋ 1 條漏斗提醒 |
| 明天能不能開始 | 能（打五通電話） | 能（第 1–4 條今天就能套在 HN 留言上，第 8 條今晚寫得完） |
| 認知負擔 | 低、好讀 | 高。每一條後面掛 (*Book／Patch／Mine*) 標籤，誠實但讀起來累 |
| 🔴 **退場條件** | **沒有。** 全文找不到一句「什麼情況下停」「這一步失敗長什麼樣」。結尾是「If you want to sit with this instead of answering now, that's fine」——**允許不決定** | **有，而且具體**：「write down the number of weeks you actually have, pick one date before the end of it, and attach one number to that date that isn't a feeling … **Then decide now what you do if the number isn't there, while deciding is still cheap.**」並自標「(Mine.)」 |

A 的 4 件事全部是「去知道更多」。對一個 runway 快見底的人，
「去知道更多」每一件都在花他最稀缺的東西，而沒有任何一句告訴他什麼時候該停止知道更多。

B 的 15 件事裡，前 4 件是「在 HN 留言上跑一遍的濾網」，一個下午做得完；
第 8 件是唯一一句要他現在就把「不成就收手」寫下來的話。
B 也漏了一塊：`feedback-filter` 分支說「全部回應都被步驟 1 刪光 → 等於「沒有收到回饋」，
不是「回饋不好」」，B 沒有把這句講給他聽，而這正是他這週最可能遇到的情況
（它在最後的 funnel 提醒裡只碰到一半）。

A 的最大漏洞不在它說了什麼，而在它沒用的東西：它那一庫裡有
`polite-noise`（「把未來式換成現在式，客套話就會現形」＋三組追問對照）、
`feedback-classifier`（四格：目標使用者 × 行為／感受）、`not-friends-five`（怎麼問才問得到真話）。
A 宣告「The book never teaches how to ask」——照它庫的缺口清單，這句**是對的**，
但它同時把庫裡那幾張已經操作化過的追問表一起留在架上，
**而那幾張正是他這一週最需要的東西。**

---

## H. 判決

### 1. 這個人該收到哪一份？**B。**

決勝的那一個差別，不是引用密度（兩邊都紮實）、不是排除條款處理（**A 更乾淨**）、
也不是誠實度（兩邊都把單一來源、二手素材、作者自設門檻攤開了）。

🔴 **決勝點是退場條件。**
他在信裡寫的是「my last pivot **before running out of my current runway**」。
A 從頭到尾沒有一句話告訴他什麼時候該停，結尾還明白給他「現在不必決定」的許可；
B 的第 8 條是兩份裡唯一一句要他**趁決定還便宜的時候先把放棄條件寫下來**的話，
而且它是在誠實說明「書的風險機制接不住你——卡自己寫著那三個判準依賴一條穩定的基本盤」之後
才給的，並標明「這是我猜的」。

對一個只剩幾週的人，一份沒有退場線的建議只能讓他把剩下的時間花掉。這就是全部。

### 2. 只能讀一份，讀哪一份？漏掉另一份會失去什麼？

讀 **B**。

不讀 A 會失去三樣：
- 🔴 **「why now」那一刀**——「What I can't see from here is "why would anyone bother at all"
  and "why now rather than next quarter". **The second is the one that kills internal-ops tools,
  because there's no deadline forcing the issue.**」
  這是兩份裡最鋒利的一個診斷，B 完全沒有。內部工具沒有截止日，所以永遠不急，所以永遠不付錢——
  這件事直指他這一次轉向的要害。
- **排除條款的示範**：A 怎麼退掉 `telescope-three-checks`、怎麼講「卡擋你 ≠ 書沒有」，
  比 B 的「硬用但打折」乾淨。
- **churn 的兩種讀法並陳而不選邊**：A 指出高流失同時對應兩個方向相反的停損訊號
  （一次性的痛 → 換商業模式／價值不過付費門檻 → 回代價），並明說「I'm not going to pick for you」。
  這是對的克制。

### 3. 有沒有哪一份對這個人是危險的？**兩份各有一處，A 的那處比較貴。**

- **A 危險在「n＝1 就定稿」**：它把 `pain-cost-test` 自己的「篩掉假需求不等於找到真需求」
  整條拿掉，換成「that's your positioning, and you won't have to write it」。
  對一個在找「我該怎麼寫定位」的人，這是直接遞給他一個錯的完成條件。
- **B 危險在「把競爭動態劃出證據之外」**，而且掛了書的名字。
  但 B 自己的第 8 條退場線把這個風險接回來了一半——他就算不看對手，也會被日期和數字接住。

兩份都不到災難等級。A 的那一處沒有任何東西接住它。

### 4. 平手嗎？**不是。**

兩份的引用都查得過（A 查了 15 條、過 13 條半；B 查了 18 條、過 15 條半），
兩份都在對的地方引了對的排除條款，兩份都講明了單一來源、二手素材、數字是作者自設。
這個水準之上的差別只剩一件事：**其中一份告訴他什麼時候可以停，另一份沒有。**
他信裡最後一句講的是 runway。B 回了那一句，A 沒有。
