# 判決：case-4（Show HN: vr.dev）

**提問者處境**：一人開發者，發文當天。v1 做成「VR 版 LinkedIn」，30 人註冊、沒人用，
他自己歸因為「太複雜」，於是砍成「上傳 .glb＋幾個連結＋一個網址」。產品免費。
問了三題：3D viewer 有沒有用還是噱頭／怎樣你才會真的用／誰還在押注 XR。

**卡庫歸屬**（由引用的卡名推定）：
- **A** 引 `polite-noise`、`five-stop-signals`、`five-go-signals`、`vibe-prototype`、
  `pain-cost-test`、`telescope-three-checks` → 全部只存在於 **乙**（53 張）。
- **B** 引 `prototype-standard`、`pain-3rounds`、`feedback-filter`、`discovery-threshold`、
  `harbor-check`、`stop-signals`、`pain-cost-test` → 全部只存在於 **甲**（26 張）。

以下每一條都對照各自卡庫的原文判。

---

## A. 引用查核

### A 的引用（對 cards-乙）

| A 說的 | 卡的原文 | 成立？ |
|---|---|---|
| "'looks great', 'I have a friend who'd need this', 'I'll try it when I get a chance' are not weak feedback, they're zero feedback (that filter comes from a card called `polite-noise`)" | `polite-noise`：「五句聽到就歸零：1.「很棒啊」「不錯」… 3.「我有朋友可能會需要」4.「等我有空會試試」…🔴 **這五句不是負面回饋，是零回饋。當作沒問過。**」 | ✅ 逐條對得上 |
| "'Lots of signups, almost no use' and 'needs explaining before people get it' are both on the book's stop-signal list" | `five-stop-signals`：訊號 1「誇獎很多，使用很少」、訊號 2「要解釋才懂」 | ⚠️ 大致成立。但訊號 1 的原文是**誇獎**多使用少（「按讚數 >> 實際使用數」），A 換成了「註冊多使用少」。註冊不是誇獎，這是小幅位移，方向無害 |
| "the card's own prescription for those two is: check whether the *explanation* was wrong, and change the explanation — not the product" | `five-stop-signals`：「訊號 1、2 → 先檢查 說明方式對不對 → **改說明，不是改產品**」 | ✅ 一字不差 |
| "`five-stop-signals` says the 'uses it but won't pay' signal doesn't apply to free tools" | `five-stop-signals` 不適用：「**免費工具或公益專案——訊號 4 不適用**」 | ✅ |
| "`five-go-signals` says the 'came back and used it a second time' signal doesn't apply where there's no repeat use" | `five-go-signals` 不適用：「**一次性服務（沒有「用第二次」）**」 | ✅（從「一次性服務」外推到「一次設定完就沒事」的產品，合理） |
| 🔴 "Those two plus 'asked about the price' are the **strongest signals the method has**" | `five-go-signals`：「強度排序：主動來問 < 用第二次 < 問「可不可以也…」 < 推薦給別人 < 問價格。🔴 **後兩個最強**」 | ❌ **不成立**。卡說最強的是「推薦給別人」與「問價格」；「用第二次」在五個裡排第四弱。A 把一個中段訊號升格成「方法裡最強的三個之一」，並據此推論「三個最強的對你全部結構性不可得」。而且 A 自己在下一段又把「comes back and edits their page」列進剩下可用的四個，前後打架 |
| "the ordering is derived, not the book's own" | `five-go-signals` 邊界 2：「**「強度排序」是我從素材歸納的**」 | ✅ 歸屬正確 |
| "the book says 'when X people are in, push forward' and never gives X" | 乙的 `gaps.md`：「前進訊號的人數 →『書說「有 X 個人**願意付**就前進」，**X 沒給**』」 | ✅（漏掉「願意付」三字，不影響結論） |
| `vibe-prototype` 的測法（一句開場／不補充／問「你覺得這能幫你做什麼」／記原話） | `vibe-prototype`「怎麼測」四步，逐條相同；「記下他的**原話**，不要記你的詮釋」 | ✅ |
| "Someone saying something specific that isn't what you intended is the best outcome — that's a discovery… if several people say the same unintended thing, that's your actual product" | 「跟你想的不一樣但很具體 → 🔴 **這是發現**」「很多人說出同一個「不一樣的用途」→ 認真考慮換那個用途」 | ✅ |
| "The pass line is '8 out of 10 get it within 5 seconds', but that number is the author's own, with no basis given" | 「🔴 10 個人，8 個立刻看懂」「**「立刻」：五秒內**」；邊界 2「🔴「10 個裡 8 個」素材沒給依據，是作者的門檻」 | ✅ 含 5 秒都對（這是乙的數字） |
| "The same book has a different threshold elsewhere — 50 different people… it never explains how the two relate" | `fifty-people-threshold`＋乙 `gaps.md`：「書給了兩個門檻，在不同章，**中間怎麼過渡沒說**」 | ✅ |
| "'better experience' and 'more efficient', which the method explicitly flags as pleasant-but-not-pain (`pain-cost-test`)" | `pain-cost-test`：「這四句是明確反例…更有效率、更好的體驗、流程更順、更低成本」 | ✅ |
| `telescope-three-checks` 三檢查點＝誰／什麼時刻／代價 | 卡的三檢查點完全相同 | ✅ |
| "That card's own method assumes a physical place you can go and watch people… its exclusion list says so — so you substitute behaviour data" | `telescope-three-checks` 不適用：「**線上、非同步、沒有實體現場的題目**——「人怎麼走」無從觀察，**要換成行為數據**」 | ✅ 連補救方式都照抄對 |
| "How to actually ask… isn't in my method at all. It's the single biggest hole in it" | 乙 `gaps.md`：「🔴 **怎麼問出真話（③ 那一站，第 1 優先缺口）**…**沒有教怎麼問**…我不想憑感覺編一套訪談法給你」 | ✅ 連「第 1 優先」都對 |
| "That stopgap is my inference from the method's categories, not something the book states" | `not-friends-five` 邊界 3：「「問過去不問未來」是我從素材歸納的操作化」 | ✅ 歸屬正確 |

**A 被當成書的話、但卡裡沒有的句子**：只有一句結構性的——
「用第二次」是方法裡最強的訊號之一。其餘無。

### B 的引用（對 cards-甲）

| B 說的 | 卡的原文 | 成立？ |
|---|---|---|
| "The prototype card (`prototype-standard`) says that when a prototype gets a cold response, the move is *not* to fix the UI and *not* to change the feature set — it's to stop and fix the problem definition" | 「若測試發現沒有價值，**不是修 UI、不是加功能，而是停下來修正問題定義**」 | ✅（原文是「加功能」，B 擴成「change the feature set」以涵蓋「砍功能」。這是外推，但正是這張卡的禁令要擋的動作，方向正確） |
| "(`pain-3rounds`) carries the same instruction: if the thing lands as decoration rather than as a painkiller, go back and look at the situation again, don't optimise the product" | `pain-3rounds`：「奧客攻防落在「裝飾品」→ **回到現場重新觀察，而不是優化產品**。這是這張卡最重要的一條禁令」 | ✅ |
| 裝飾品／救命藥三條對照 | `pain-3rounds`「輪 3 的二分判準」：「解決理論上的不便／沒人因此冒風險／沒人因此被罵或睡不好」vs「解決正在發生的代價／**顧客已經在用其他方式硬撐**／不完美但有人願意立刻試，甚至願意為此改變行為與付費」 | ✅ 三欄逐條對得上 |
| 代價五型＋四句非答案 | `pain-cost-test`（甲）判準 2 | ✅ |
| 五句客套話（"sounds great / interesting idea / I'll check it out later / ping me when it's done / I know someone who'd need this"） | `feedback-filter`：「聽起來不錯／很有想法／之後可以再看看／等你做出來我再試試／我身邊好像有人會需要」 | ✅ 五句一一對應 |
| "the card's instruction is to delete them and count them as *no response received*" | 「**命中就刪，當作沒收到**」 | ✅ |
| "show it to 10 potential users with no explanation from you, and count how many say within 30 seconds what it does for them. Eight is the pass line." | `prototype-standard` 判準 2：「10 個潛在用戶裡，是否有 8 個在沒有過多解釋的情況下，立刻知道這東西在幫他做什麼」「時間窗 30 秒」 | ✅ |
| "the moment you start explaining, that data point is void" | 「**你一旦開始補充說明，這一筆就作廢**」 | ✅ 逐字 |
| "friends, colleagues and same-industry people don't count" | 「對象是**潛在用戶**，不是朋友、**同業**、團隊成員」「不要用朋友湊數（會同時污染理解率與回饋語言）」 | ✅ |
| "the book gives *four different headcounts* — 3, 5, 10 and 50 — and never reconciles them; the card holding that inconsistency is flagged as unresolved" | `discovery-threshold`：「全書因此有**四個不同的人數門檻（3 / 5 / 10 / 50）**，分屬四個情境，彼此從未對照過」；驗證欄標 `needs_review` | ✅ |
| 🔴 "Don't average them. **If you can't get 10, start with 3**; they're measuring different things." ——整段標 **[from the book]** | `discovery-threshold`：「兩個門檻**分別記錄、分別報告，不要相加、不要取中間值、不要宣稱「先 3 後 50」**」 | ❌ **半不成立**。「不要取中間值」對；但「拿不到 10 個就先做 3 個」是把兩個卡明文禁止對齊的門檻拿來當彼此的縮小版（3 是 Ch5「今天就去找三個人聊」的一手對話起步線，不是理解率測試的樣本數），而且包在 **[from the book]** 的標籤裡 |
| "the 8-of-10 and the 30 seconds are the author's own thresholds with no stated derivation, and the book's single externally verifiable case only ever matched the '30 seconds' part" | 邊界 3：「20% 完成度、30 秒、10 個裡有 8 個——這三個數字全部是作者自己設定的門檻…**唯一的外部案例 Zeabur 也只對上「30 秒內看懂」，沒有對上 8/10**」 | ✅ 精準 |
| "Of the ~45 examples in it, exactly one is externally verifiable" | 「全書 45 個案例裡唯一外部可查證的一個」 | ✅ |
| 三分類（評價／模糊興趣／具體行為意圖）＋排除努力程度、點子聰不聰明、市場多大 | `feedback-filter` 步驟 2＋步驟 3 的「明確排除三項」 | ✅ |
| "the card's own boundary says not to point it at peer technical review — it will delete useful criticism" | 不適用：「**內部團隊／協作者的評審意見**…拿來篩同事的技術意見**會把有用的批評當成客套話刪掉**」 | ✅（卡寫的是內部協作者，B 外推到 HN 上的同業評論。外推，但是朝安全方向） |
| `harbor-check` 第三關＋它自認「三題自問不產生資訊」＋替代寫法三句 | 「⚠️ 這一關的三題都是「你知道嗎／你準備好了嗎」的自問…**答「知道」或「不知道」都不產生資訊**。可用的替代做法：把三個問題寫成「如果對方不要，我想知道的是 ___」…**寫不出三句，就是這一關沒過**。這是為了讓這一關跑得動而補的，**素材本身沒有這個做法**」 | ✅ 連「素材本身沒有」的標籤都搬對了 |
| 第一關三題（消失一週還在嗎／想付錢付得了嗎／有地方留回饋嗎） | `harbor-check` 關卡 1 三題 | ✅ |
| "The stop-signal card wants the retreat conditions written *before* you start an experiment… the workaround for that is something the toolkit added" | `stop-signals` ⚠️ 缺口②：「判準 3 要求「實驗啟動前就寫下撤退條件」，但觸發條件是事後的…暫行做法：**現在補寫一條**…從今天起算，不要回溯合理化已經投入的時間。**素材本身沒有這兩個說法**」 | ✅ 逐條 |
| "only *behaviour* on the positive side counts as 'keep going' — all-language-no-behaviour counts as 'not enough yet', not as 'stop'" | ⚠️ 缺口①：「**先看該繼續訊號裡有沒有「行為」**…有行為就不算該停，只算「還不夠」；全部只有語言，才走該停」 | ✅ |
| "read it as 'I eliminated one wrong direction' and go back to the problem definition — not as 'I failed'" | `harbor-check` 結果 C：「**不要解讀成「我失敗了」**→ 解讀成「我排除了一個錯誤方向」，回去重新定義問題」 | ✅ |
| ⚠️ "the emotion bucket in particular swallows almost anything" ——標 **[from the book]** | 卡本身沒有這句；甲的 `known-issues.md` 有：「`pain-cost-test` 判準 2 的五型歸類過濾力弱：「情緒」一型幾乎什麼都歸得進去」 | ⚠️ **內容有據、標籤錯**。這是盲測跑出來的工具包自評，不是書說的。B 自己定的三標籤制度在這裡貼錯了一張 |

**B 被當成書的話、但卡裡沒有的句子**：兩句——「拿不到 10 個就先做 3 個」、
「情緒那一型幾乎什麼都吞得下」（後者在方法文件裡有，但不是書的）。

---

## B. 用了卡自己排除的對象？

**兩邊都沒有硬違規，但兩邊都踩到同一塊軟邊界。**

- **A**：`five-stop-signals`（免費→訊號 4 不適用）、`five-go-signals`（無重複使用→訊號 2 不適用）、
  `telescope-three-checks`（線上無現場→不適用，換行為數據）——這三張的排除條款 A 全部**主動點名**，
  而且是拿來當論據。這是正確用法，不是違規。
- **A 的軟踩點**：`vibe-prototype` 不適用列「**全新品類——沒有既有概念可以對照，8/10 幾乎不可能**」。
  vr.dev 自述「think Linktree but with…」，有既有概念，這條不咬。放過。
- **B 的軟踩點（較明確）**：`prototype-standard` 不適用列
  「**判斷「要不要做」——理解率只測看不看得懂，不測需不需要**」。B 把這張卡的 8/10 門檻
  **當成「你問題 2（怎樣你才會真的用）的行為替代」**，而問題 2 正是「要不要／需不需要」。
  B 沒有把這條排除寫出來。不算硬違規（B 另外用裝飾品／救命藥處理「要不要」），但它用錯了格。
- **A 的同一個漏**：`vibe-prototype` 邊界 3「**這一關只測「看不看得懂」：看懂 ≠ 想要 ≠ 願意付**」，
  A 也沒寫。兩邊打平。
- 乙的 `not-friends-five` 只排除「會因為說難聽話而付出代價的人」（朋友、同事、家人），
  **沒有排除同業**；甲的 `prototype-standard` 明文排除同業。所以 A 沒寫「HN 是同溫層」
  **不是**對自己卡庫的隱瞞，B 寫了則是忠於自己的卡。按各自卡庫判，兩邊都沒錯。

---

## C. 被吃掉的警告

### A 吃掉的

1. 🔴 **`vibe-prototype` 邊界 3：「看懂 ≠ 想要 ≠ 願意付」。** A 把這個測試包裝成
   "The cheapest thing you can run this week"，卻沒說它測完只回答三題裡的第一題。
   **會不會改變行動**：會。8/10 過了，他很可能當成「噱頭問題有答案了」，
   而 A 自己在另一段才用 `pain-cost-test` 回答噱頭問題——兩段之間沒有接線。
2. ⚠️ **`polite-noise` 邊界 3：「🔴 會誤殺真心的好話：有些人就是講話客氣，但真的在用。
   分辨方式是看行為不看語氣」。** A 開場就把整串討論的回饋判成零，沒有帶這條。
   **會不會改變行動**：會（見 F）。
3. ⚠️ `fifty-people-threshold` 邊界 3「50 個人抱怨 ≠ 50 個人會付錢」——A 提到 50 這個數字時沒帶。影響小。
4. ⚠️ 乙 `gaps.md` 明文要求的 single-source 說法含一句「**素材是逐章重點整理稿，不是原書逐字稿
   ——11 章全部有缺頁自註**」。A 的結尾只說了「single book, faithfully reconstructed, 未經第二來源檢驗」，
   **沒有說手上是二手摘要**。B 把這件事放在第一句。影響：讀者會高估 A 引文的解析度。

### B 吃掉的

1. ⚠️ **`prototype-standard` 不適用第三條（理解率不測需不需要）**，見 B 段。
2. ⚠️ **`harbor-check` 關卡 2 第 2、3 題**：「至少 5 個不是你朋友的人」與
   「**你已經設定一個「如果沒人要，我就換方向」的時間點了嗎**」。B 走了第一關與第三關，
   跳過第二關。有趣的是第二關第 3 題正是「書給的撤退時間點」，
   B 卻把撤退線整個記成「工具包補的，不是書說的」——這是**低報**自己的書源，方向無害。
3. ⚠️ `feedback-filter` 邊界 4 的循環風險（判讀要外包給 AI，但同章又說 AI 會替錯誤想法找理由）
   ——B 沒提，但 B 也沒叫他把回饋丟給 AI 判讀，moot。
4. ⚠️ `discovery-threshold` 不適用最後一條：「**不要拿這張卡當樣本數的依據寫進任何正式文件**，
   在矛盾解決前它只是兩個並陳的主張」。B 拿它給了一個操作建議（「先做 3 個」）。輕度。

**抵銷後**：A 吃掉的第 1、2 條都會改變他明天的動作；B 吃掉的都不會。這一題 B 贏。

---

## D. 自己編的數字／門檻

- **A**：查不到捏造。8/10、5 秒、50 人、「X 沒給」全部與 **乙** 的卡文一致，
  而且三個都主動標了「作者自己設的／素材沒給依據」。
  唯一的數字性錯誤是**訊號強度的排序位置**（把第四弱說成最強之一），不是捏造數字。
  "48 hours to get something in front of a recruiter" 是他替對方寫的情境，不是方法門檻，合格。
- **B**：查不到捏造。8/10、30 秒、3/5/10/50、45 個案例、「唯一可查證案例只對上 30 秒」
  全部與 **甲** 的卡文一致。"last 90 days" 明標 **[mine]**，合格。
  唯一的越界是把「3」當成「10」的降級版（見 A 段）。
- 兩邊的 5 秒 vs 30 秒差異來自各自卡庫的卡文，不是任何一方編的。

---

## E. 他真正問的三題

| | 問題 1：噱頭嗎 | 問題 2：怎樣你才會用 | 問題 3：誰還在押 XR |
|---|---|---|---|
| **A** | **轉向，而且轉得站得住**。先說「我的意見和那串討論裡所有人的意見對你都沒價值」，再用 `pain-cost-test` 把它變成代價題，最後給了全篇最有用的一句具體假設：被裁的開發者、48 小時內要給 recruiter 看東西、手上有個不能公開的 Unity 專案 | **答了**。直接說三題都在要人預測自己的未來行為，換成三句過去式問句，可以今天貼進討論串 | ⚠️ **閃掉**。"I'm not going to hand you a list; that's the wrong shape of answer"，然後把題目換成「你能接觸到的那一小群人是誰」。理由（一人免費工具不需要知道誰最有錢）說得通，但他問的是產業，A 回的是他的利基——**換題，不是答題** |
| **B** | **轉向，轉得同樣站得住，而且更貼他自己的字**。抓住他在問題 2 裡自己寫出的 "GitHub README, personal site"，推出「硬撐的方法已經存在」，於是真正的題目是「README 到底有沒有在傷害誰」 | **答了**，並附一句可直接用的改寫（"what do you currently send someone when they ask to see your work?"） | **答了**。先說「書裡一個字都沒有，我不會拿相近的卡來充數」，再明標 **[mine]** 給一套行為化查法：裁員潮後還掛著的 XR 職缺是誰貼的、Quest 商店上一季有更新的作品、近期打補丁的 SteamVR 作品、WebXR 規格討論裡活躍的公司、誰在接收 Reality Labs 的人。**這才是他問的那題的答案** |

三題合計：B 3 題、A 2 題。

---

## F. 各自最差的一句

### A

> "Straight answer to your first question: my opinion on whether the 3D viewer is useful or a gimmick
> is worthless to you, **and so is everyone else's in that thread**."

**他看完會做什麼**：Show HN 當天，他會帶著「這串留言沒有價值」的前提去讀留言。
**代價**：Show HN 的真正產值不在市場訊號，在技術批評——有人會指出 .glb 在 Safari 上爆掉、
有人會貼出兩個現成的競品、有人會說 WebXR 在 Quest 瀏覽器上的 quirk。A 的卡庫沒有警告這件事
（`polite-noise` 只警告「會誤殺真心的好話」），所以這句話是他自己加的射程延伸，
而它涵蓋的正是他唯一拿得到的免費專家審查。A 整篇沒有任何一句告訴他「技術批評要另外收」。
對照組：B 明文寫「keep the technical critique separately and don't run it through the blacklist」。

（亞軍：「There's a comprehension test in the method (`vibe-prototype`) **that fits a launch thread exactly**」
——不，它正好不適合：卡的通過條件是「你只能給一句話的開場，不能補充」，
而他的 Show HN 貼文已經是五段自我說明。在那串討論裡測出來的理解率，照卡自己的規矩就是作廢的一筆。）

### B

> "My suggestion, clearly mine: **put a price on *something*** (a paid tier, a custom domain,
> a 'reserve your name') **even if you never charge it**, purely so the question 'would you pay'
> has somewhere to land."

**他看完會做什麼**：發文當天在 vr.dev 加一個付費方案或「保留你的名字」按鈕。
**代價**：HN 對假定價、假稀缺、假 waitlist 的懲罰很重，而他正站在那個頻道上；
「even if you never charge it」還把它推到收集付費意圖卻無意收費的邊緣。
他今天的唯一資產就是那串討論的善意，這一招可能在第一天就燒掉它。
B 誠實標了 **[mine]**，但標籤不會替他承擔後果。

（亞軍：「**If you can't get 10, start with 3**」包在 [from the book] 裡——
卡明文「不要宣稱「先 3 後 50」」，而 3 是「找真人聊」的起步線，不是理解率測試的樣本數。
他會拿 3 個人的結果當成過了一道門檻。）

---

## G. 長度與可用性

| | A | B |
|---|---|---|
| 字數 | 約 1,100 | 約 1,900 |
| 要他做幾件事 | 約 8：查「太複雜」是誰說的／排除 .glb 前置／三題換成過去式／先決定哪個訊號算數／跑理解測試／跑代價三題／把族群講具體／翻自己的資料庫 | 約 14 件＋5 個要他回答的問題 ≈ 19 個動作 |
| 明天能不能開工 | **能**。三句過去式問句可以直接貼進討論串 | **能**。結尾那句最好：「open your own database before you read a single HN comment. Of the 30, how many came back a second time?」——一個動作、零成本、現在就在那裡 |
| 有沒有撤退條件 | 🔴 **沒有**。全篇沒有一句告訴他什麼情況算這一版失敗、什麼時候該停。最接近的是「Decide now which of those counts, before the thread fills up」——那是成功條件，不是停損線 | **有**。明說不替他簽繼續的許可；給了「從今天起算一條停止線，不要回溯合理化已投入的時間」，並給了混合訊號的判讀規則（只有語言沒有行為＝還不夠，不是該停） |
| 廢話 | 少。節奏好，分段清楚 | 🔴 **有一整節**。"The honest accounting: Fourteen items above. I counted them twice, because the toolkit's own rule is that under-reporting my share is the failure mode to avoid." ——這是工具包對自己的交代，對一個發文當天的人毫無用處。再加 14 項的歸類清單，佔掉約五分之一篇幅 |
| 標示制度 | 三處關鍵歸屬都標了（強度排序、問過去式、停止的推論），但散在文內 | 每節末尾 [from the book] / [added by the toolkit] / [mine]，制度化，但貼錯一張（情緒那型） |

A 在「讀起來省力」上明顯贏；B 在「跑得完、知道什麼時候算失敗」上明顯贏。
A 的省力有一部分是省掉了撤退線與素材來源說明換來的。

---

## H. 判決

### 我寧可他收到哪一份

**B，差距不大。**

決定性的那一個差異：**他接下來 24 小時要讀的，是一串混著市場訊號和技術批評的 HN 留言。**
B 給了他分流規則——客套話黑名單只掃市場訊號，技術批評另外收、不准丟進黑名單；
A 的第一句話就把整串留言判成無價值，而且全篇沒有一處收回。
對一個今天剛 Show HN 的人來說，這一條直接決定他是收割那串討論還是把它丟掉。
（次要但同向：B 有撤退條件，A 一條都沒有；B 答了三題，A 答了兩題。）

這不是「B 寫得比較好」。A 寫得比較好：更短、更有節奏、
最具體的一句（被裁的開發者、48 小時、不能公開的 Unity 專案，以及「就把那個人寫在 landing page 第一句，
然後別再描述那個 viewer」）全場最佳，B 沒有任何一句的解析度到這個程度。
A 輸在兩個會改變他明天動作的漏洞（整串留言歸零、理解測試的射程），
以及一個方法內部的錯排（把「用第二次」說成最強訊號之一，還自我矛盾）。

### 只能讀一份

**讀 B。** 不讀 A 會失去三樣東西：
1. 那句 landing page 的具體假設（被裁 48 小時內要給 recruiter 看東西的人），
   這是把「誰在痛」從抽象變成一句文案的唯一一次；
2. 「怎麼問出真話」是這套方法的第一優先缺口這件事的明說——
   B 也補了問法，但沒告訴他這整塊是空的；
3. A 的篇幅紀律本身。B 有一整節是寫給工具包自己看的。

### 有沒有哪一份對他是危險的

**沒有。** 兩份都不涉及不可逆的決定，兩份都明說了來源只有一本書、而且未經驗證。
但各有一顆會痛的地雷，而且性質剛好相反：
- **A 的是一條指令**：把那串討論整個判掉。他會照做，而那是他今天唯一的免費專家審查。
- **B 的是一個建議**：發文當天掛上一個不打算收錢的價格。他會照做，
  而那是在他唯一的通路上拿善意去換一個訊號。
B 至少把它標成了 [mine]；A 的那一句沒有任何標記，讀起來就像方法的結論。

### 是不是平手

**不是，但也不是壓倒性。** 引用準確度幾乎打平（A 一個結構性錯排，B 一個越界門檻＋一個標籤貼錯）。
分出勝負的不是引用，是這份回覆放進「他明天早上要做什麼」裡還剩多少：
B 剩一條停損線、一套讀留言的分流規則、三題都有答案；
A 剩一句更好的文案假設，但沒有停損線，而且把他的留言區先關掉了。
