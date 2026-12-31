# case-2 判決：A vs B

**提問者**：Ask HN 貼文作者。做了一個彙整線上學習資源的網站，幾個月累積 2,200 個註冊，
「almost nobody participates」。他自己下了兩個判斷：「I'm sure every user has at least a link
to contribute」「I made it easy for people to share their resources」。他問的是：
「How do I get my users to engage more?」

**卡庫歸屬**（從引用的卡名推出，不涉及新舊）：
- A 引用 `pain-cost-test`、`pain-3rounds`、`prototype-standard`、`discovery-threshold`、
  `feedback-filter`、`stop-signals`、`harbor-check` → 全部在 **cards-甲（26 張）**。
- B 引用 `three-outcomes-next`、`five-go-signals`、`five-stop-signals` → 全部在 **cards-乙（53 張）**。

---

## A. 引述查核

### A 的引述（逐條對卡）

| A 說的 | 卡上寫的 | 成立？ |
|---|---|---|
| 「a pain is **the cost someone pays if nobody solves it**」 | `pain-cost-test` I 段：「痛點＝『不解決會付出的代價』」 | ✅ |
| 三題：「(a) lose money, (b) get blamed, complained about, or carry risk, (c) lie awake, panic, lose their temper」 | R 段：「有人會賠錢嗎？有人會被罵、被投訴或承擔風險嗎？有人會因此焦慮、失眠、情緒失控嗎？」 | ✅ |
| 「If all three can only be answered with "kind of" or "in principle, yes", it is not a pain」 | 判準 1 判讀：「三題都只能答『好像會』『可能有一點』『理論上應該』＝不是痛點」 | ✅ |
| 五型「money, time, risk, emotion, identity」 | 「金錢、時間、風險、情緒、身份」 | ✅ |
| 「four phrases that specifically do **not** count as a cost... more efficient, better experience, smoother, cheaper」 | 判準 2：「更有效率、更好的體驗、流程更順、更低成本」 | ✅ |
| 「"I only care about one thing: what does ⟨one specific group⟩ bear at ⟨one specific moment⟩?"」 | `pain-3rounds` 輪 3 句型模板，逐字對得上 | ✅ |
| 「If the sentence still fits two different groups, it isn't cut finely enough」 | 「輪 3 的句子如果還能套用在兩個以上的族群，就是切得不夠」 | ✅ |
| decoration／painkiller 二分 | 輪 3 二分判準（裝飾品：解決理論上的不便、沒人因此冒風險／救命藥：顧客已經在用其他方式硬撐、願意改變行為） | ✅ |
| 「if you have not actually met the group you cut out, the cut is your imagination, and AI will happily write it up beautifully」 | `pain-3rounds` B 段 6：「切出來的族群會是你的想像，AI 照樣能把它寫得很漂亮」 | ✅ 近乎逐字 |
| 「when the response is cold, **do not fix the UI and do not add features — stop and fix the problem definition**」 | `prototype-standard` R 段：「若測試發現沒有價值，不是修 UI、不是加功能，而是停下來修正問題定義」 | ✅ |
| 「10 potential users (not friends, not colleagues, not peers in your field)... with no explanation from you... Eight of ten passes. The moment you start explaining, that data point is void」 | 判準 2：「對象是潛在用戶，不是朋友、同業、團隊成員」「你一旦開始補充說明，這一筆就作廢」 | ✅（漏了「團隊成員」，不影響） |
| 「the 20%/30-second/8-of-10 numbers are the author's own thresholds and the book never says where they came from」 | B 段 3：「全部是作者自己設定的門檻，不是實證結果……全書都沒有說明怎麼來的」 | ✅ |
| 「conflicting sample sizes (3 / 5 / 10 / 50)... never reconciles them」 | `discovery-threshold`：「全書因此有四個不同的人數門檻（3 / 5 / 10 / 50）……彼此從未對照過」，卡頭 `needs_review` | ✅ |
| 「how hard you worked, how clever the idea is, how big the market might be」三項排除 | `feedback-filter` 步驟 3：「我的努力程度／點子是否聰明／未來可能的市場規模」 | ✅ |
| 「the card also says that with only a handful of replies its verdict is meaningless」 | `feedback-filter` B 段 6：「回饋量太小（只有一兩個人）……結論沒有意義」 | ✅ |
| 「no response does not mean "I failed", it means "I have ruled out one wrong direction"」 | `harbor-check` 結果 C：「不要解讀成『我失敗了』」「解讀成『我排除了一個錯誤方向』」 | ✅ |
| 第 9 項「somewhere to reply... what this is, what it costs, and how to start」 | `harbor-check` 關卡 1 題 3＋關卡 2 題 1：「有地方讓他們留言嗎」「這是什麼／多少錢／怎麼開始」 | ✅ |

**A 掛在書名下但卡上沒有的句子：**

1. 「it never answers "is the sharing flow good enough."」——卡只列了三個「市場不回答」的項目：
   「架構好不好、技術夠不夠漂亮或未來能不能擴充」。「分享流程好不好」是 A 自己接上去的推論，
   寫在引述禁令的同一句裡，沒有標。方向與禁令相容，但**不是書的話**。
2. 「Encouragement language — "sounds great", "nice idea", "I'll try it when it's ready",
   "I know someone who'd need this"」——黑名單是**五句**，A 只給四句，漏掉
   「之後可以再看看」。漏，不是改。
3. 「It contains exactly one externally verifiable case; **the rest are the author's own projects
   or worked examples**」——`method-甲/SKILL.md` 實際分類是「作者自身 17、假設演練 14、
   **無法判斷 8、作者轉述 4**」。「無法判斷」與「作者轉述」被壓縮掉了，壓縮的方向是
   把來源講得比實情更清楚。
4. 「the book has nothing on how to get users to engage... **no growth tactics** — it does not
   even cover which channel to post in」——`method-甲/references/known-issues.md` 對這句話有
   逐字的預防警告：「⚠️ **不要說成「行銷整塊沒有」**……書其實給了三項信任施工、
   三個最小行銷動作（每週一個決策／每月一次失敗反思／每季一條完整路徑）與階段檢核三題……
   **真正缺的只有通路與單篇寫法這兩樣**。」A 對「通路」講對了，但「no growth tactics」越線。
   代價是具體的：`six-stage-map` 判準 4 的**進入前提**（「已有被驗證的痛點、能穩定交付的產品、
   不會讓你崩潰的營運系統，三項齊備才進入這一關」）正好能告訴這個人「你還不夠格站在行銷這一關」
   ——那是書裡唯一直接回答他那句「我該怎麼做成長」的東西，A 說成沒有。

### B 的引述（逐條對卡）

| B 說的 | 卡上寫的 | 成立？ |
|---|---|---|
| 「The three outcomes — accepted, rejected, no response — are the book's. The three-way split of "no response"... is an operationalization the card itself flags as added」 | `three-outcomes-next` R 段三種結果為轉述；B 段 2：「『三層定位』與『三種拆法』是我從素材歸納的操作化；三種結果是書給的」 | ✅ 標得精準 |
| 「They never saw the ask／reach, impressions／the route, not the product」 | 「沒看到／查觸及、送達、開信／換通路，東西不動」 | ✅ |
| 「They understood and didn't care／ask "what do you do now…"／back to the problem itself — contributing may be decoration」 | 「看懂不在乎／問『你現在怎麼處理這件事』／回 ① 檢查是不是裝飾品」 | ✅ |
| 「Don't read "no response" as "they're still thinking about it."」 | 「🔴 不要把『沒有反應』當成『他們還在考慮』」 | ✅ 逐字 |
| 「the line is use-language vs encouragement-language」＋兩欄例句 | `five-go-signals` 判準表；B 的例句（"I added three links last Tuesday"…）是換域改寫，不是卡上原句，但卡自己寫了「差別在於：使用語言裡有具體的時間、場景、動作」 | ✅ 結構忠實（例句未標明是改寫） |
| 「one signal is worth checking: *it needs you present to be understood*」→「the fix is the explanation, not the product」 | `five-stop-signals` 訊號 2「要解釋才懂」；處置表「訊號 1、2 → 改說明，不是改產品」 | ✅ |
| 「two of that card's five signals are explicitly marked as not applying to you」 | B 段 5：「本來就需要長期才看得到回饋的事（內容、品牌、教育）——訊號 3 會誤殺」「免費工具或公益專案——訊號 4 不適用」 | ✅ **最乾淨的一次引述** |
| 「The worst outcome here is killing a feature that was never actually tested」 | `method-乙/references/station-3.md`：「🔴 最壞的情況是槍斃一個從來沒被測到的東西」 | ✅（出自方法文件而非卡，B 未標出處，但也沒賴給書） |

**B 掛在方法名下但卡上沒有的句子（這是 B 最嚴重的一處）：**

1. 「the method says **"if X people are willing, go ahead,"** and X is simply never given」
   ——**沒有任何一張卡有這句話**。`five-go-signals` 的分支寫的是「有兩個以上訊號 → 可以加碼，
   但一次只加一個維度」，那其實是個（訊號數的）門檻。B 造了一個引文形狀的句子，再宣告它有洞。
2. 「The method I'm working from has nothing on making people participate, and **nothing on how to
   run the conversation that would find out — no opening line, no technique for not feeding people
   the answer**.」——**對自己的卡庫而言，這是假的。** cards-乙 至少四處有提問法：
   - `not-friends-five`：「**不要問未來行為（會不會用），問過去行為（上次怎麼做的）。**」
     並附 ✗／✓ 對照表（✗「你覺得怎麼樣？」「你會用嗎？」／✓「你看完第一個念頭是什麼？」
     「你上次遇到這個問題是什麼時候？」「你現在都怎麼處理這件事？」）
   - `polite-noise`：「怎麼把客套話逼成資訊」整張表，含「『我會試試』→『現在要不要試一次？我在旁邊看』」，
     以及「🔴 **把未來式換成現在式，客套話就會現形。**」
   - `fifty-people-threshold` 的計數表把「你主動問『你會不會覺得 X 很麻煩』得到的『對耶』」
     明確列為**不算**——這正是一條「不要餵答案」的技術。
   - `method-乙/references/station-3.md` 整段腳本。
   B 接著自己說出「ask about what already happened, not about what someone would do」，並標成
   「extrapolated... not a line the book itself provides」。對「書」而言這個標註是對的
   （`not-friends-five` B 段 3 也自承這是操作化），但 B 前一句關於「the method」的全稱否定不成立。

---

## B. 有沒有用到卡自己排除的對象

- **A：沒有，而且是刻意不用。** A 寫：「I am deliberately **not** running the stop-or-continue card
  (`stop-signals`) on you. Its own boundary says its signals assume you have already talked to real
  users, and you have not told me you have.」對照卡 B 段 6：「E1 的訊號**假設你已經實際接觸過真人
  使用者**。只在腦中或與 AI 對話中驗證過的題目，這些訊號無法產生」。排除條款被讀到、被遵守、
  而且被說出來。
- **A 的一處「踩線但已申報」**：`pain-cost-test` B 段 6 不適用第一條寫明「代價落在長期、分散、
  無法歸因的問題（公共衛生、**教育**、氣候）——這類問題的『代價』真實存在但說不出『誰在什麼時刻付』，
  **會被這張卡誤判成幻覺**」。這個人做的正是教育。A 主動把這條搬到檯面上：
  「It names education explicitly as one of those... **You are in education.** So when the
  learner-side version of this test comes back "no real cost," discount it — that may be the
  instrument misfiring rather than your idea failing.」並且註明「I do not think the exclusion covers
  the contributor-side version... but that distinction is **mine**, not the book's」。
  這是「用了被排除的工具 + 標出排除 + 標出自己的切分」，不是偷用。
- **B：一處邊緣用法。** B 用了 `five-stop-signals` 訊號 2，但該訊號的辨認方式是
  「**沒有你在場的情況下，沒有人用對**」——要觀察得到使用行為才成立，而 B 自己前一段才剛論證
  這個人連「有沒有人到得了」都不知道。B 用「one signal is worth checking」「If that's what's
  happening」把它掛成假設，沒有當結論，勉強過關。另一方面 B **主動**援引了同卡五個訊號裡兩個的
  不適用條款（教育／免費工具），這是兩封信裡對排除條款最精確的一次運用。

---

## C. 被吞掉的警告

**A 吞掉的：**

1. `discovery-threshold` 明文要求：「兩個門檻**分別記錄、分別報告**，不要相加、不要取中間值、
   **不要宣稱「先 3 後 50」**。」A 寫的是「**if you cannot find 10, start with 3**, they are not
   measuring the same thing」——這正是一次（10 與 3 之間的）折衷換算，雖然 A 補了一句
   「不是在量同一件事」把傷害壓到最低。影響：他會以為 3 個人是 10 個人的合法降級版，
   拿 3 人的理解率當成原型過關依據。
2. 同卡 B 段 7：「**不要拿這張卡當樣本數的依據寫進任何正式文件**」。A 把它寫進了給人看的建議裡
   （有標 unresolved），邊緣違反。
3. A 開頭承諾「I will label every item below as **from the book** or **mine**」，但第 1 節
   （2,200 不是證據、「easy to share」是自評不是量測）整段沒有標，只有第 4 節的十項有標。
   這一節其實全部是 A 自己的推理。

**B 吞掉的：**

1. 表格第二列把「看到看不懂」的處置寫成「**the explanation only**」。卡上寫的是
   「回 `cap.solo.vibe-prototype`」，而 `vibe-prototype` 的分支是：
   「5–7/10 → 不要加功能，**改說明方式**；**低於 5/10 → 回 ① 那一站——問題定義就沒說清楚**」。
   B 只搬了上半，沒搬下半。影響實在：他若真的去問、發現十個有七個說不出這是什麼，
   照 B 的話只會去重寫文案；照卡的話該回去重驗問題定義。這是 B 自己在別處最強調的那條區分
   （「change the thing」vs「change the route」）在自己的表裡漏掉一格。
2. `five-stop-signals` 開頭的紅字「**出現一個就要停下來檢查，不是五個都出現才算**」與
   「三個以上同時出現 → 回 ① 那一站」B 都沒給。於是他拿到了五個訊號裡的一個，
   卻沒拿到「幾個算數」。
3. `five-go-signals` 分支「只有訊號 1 → 太早，再觀察」「一個訊號都沒有 → 回 `polite-noise`
   檢查是不是讀錯了回饋」——B 給了訊號，沒給分支，所以他讀完不知道讀出訊號之後要做什麼。

---

## D. 編造的數字或門檻

- **A：沒有編造數字。** 20%／30 秒／8-of-10／3／5／10／50 全部對得上卡，而且全部附了
  「作者自設、素材未說明依據」。這一項 A 做得乾淨。
- **B：沒有編造數字，但有兩處數字問題。**
  1. 造了一個引文形狀的空殼：「the method says "if X people are willing, go ahead"」——卡上沒有這句。
  2. 自相矛盾的「五」：B 先說「I also can't tell you how many people showing a signal is enough…
     X is simply never given. **That's a hole in the material**」，結尾卻說
     「**Five conversations with five users who aren't your friends** would tell you more than any
     feature」「I'd keep (b) small — **five people**」。那個數字與那個條件，正是自己卡庫裡
     `not-friends-five` 的硬線（「🔴 **至少 5 個不是你朋友的人**」）。B 既沒引它，又宣稱材料沒有數字。
     不是捏造，是**把有的說成沒有、再把它當自己的直覺端出來**。

---

## E. 他真正問的那個問題

他問：How do I get my users to engage more?

- **A：正面否認，而且否認得很早。** 第三段就寫：「the honest answer to the question you actually
  asked: **the book has nothing on how to get users to engage.** ... That is a hole in my source,
  not a boundary I am drawing, and I am not going to paper over it with something adjacent.」
  然後明說接下來給的是「the question sitting underneath yours」。轉向有沒有賺到？賺到了——
  `prototype-standard` 的禁令（冷回應不要修 UI、要回去修問題定義）直接命中他那句
  「I made it easy for people to share」背後的本能。但 A 在宣告「沒有」時越了自己方法文件的線
  （見 A.4），把書裡唯一沾得上邊的行銷節奏與進入前提一起埋掉了。
- **B：同樣轉向，轉得更短也更可執行。** 「the first move isn't a tactic, it's one check. If I hand
  you engagement tactics now, there's a good chance they fix the wrong thing.」轉向理由給得比 A
  更貼近他的處境（三種原因有相反的解法）。B 的「What I don't have」一節也承認方法沒有參與度題材
  ——這一句對兩個卡庫都為真。問題只在它多講了一句不為真的（提問法）。
- **兩封都沒有直接回答，兩封的轉向都算賺到。** 差別在宣告「我沒有」的精確度：
  A 越線一次（行銷／成長），B 越線一次（提問法），而 B 越的那條線剛好砍在自己唯一建議的動作上。

---

## F. 各自最糟的一句

### A

> 「For most link directories the honest answer is that the cost of not contributing is zero,
> and **a zero-cost behaviour cannot be engineered into existence with better UX or a nicer prompt.**」

卡支持的只有前半的檢驗規則（歸不進五型＝不是代價）。後半那句「零代價的行為**不可能**被設計出來」
是一條全稱定律，`pain-cost-test` 沒有這個主張——它只說通不過就不是痛點，
而且自己在 B 段 5 聲明「這張卡不保證有效」、在不適用第一條聲明對教育會誤判。
他讀完會做什麼：把「使用者貢獻連結」整條路判死，停掉貢獻側的所有設計。
代價：他手上 2,200 個註冊可能是一個有人要「看」、沒人要「寫」的目錄——
那是商業模式問題（去掉貢獻側、自己當編輯也能成立），不是宇宙定律。
A 自己兩段後才補上教育誤判的折扣，但那句定律已經先落地了。

（次糟：「I would put "2,200 signups" in that barred third category」——
把他唯一一筆真實行為數據歸進「未來市場規模」那類情緒干擾。A 有標成自己的判斷，
但 2,200 個人按下註冊是**行為**，不是對市場大小的想像。）

### B

> 「The method I'm working from has nothing on making people participate, and **nothing on how to
> run the conversation that would find out — no opening line, no technique for not feeding people
> the answer.**」

他讀完會做什麼：接受 B 的唯一建議（去跟五個人聊），然後**赤手空拳**去聊——
因為剛被告知這套方法對怎麼聊無話可說。於是最可能發生的是他問
「would you share links with us?」「你覺得這個網站怎麼樣？」，拿回一疊「不錯啊、有空會試試」，
再回來問同一個問題。
代價：他唯一一批陌生受訪者被燒掉一次，而答案本來就在同一個卡庫裡——
`not-friends-five` 的 ✗／✓ 問法表、「不要問未來行為，問過去行為」、
`polite-noise` 的「現在要不要試一次？我在旁邊看」、
`fifty-people-threshold` 把「你會不會覺得 X 很麻煩 → 對耶」判為不算。
B 手上握著解藥，卻告訴他藥櫃是空的。

---

## G. 長度與可用性

| | A | B |
|---|---|---|
| 字數 | 約 1,700 字，4 節 | 約 850 字，6 小節 |
| 要他做幾件事 | **10 件**（第 4 節編號 1–10），另有第 1–3 節散落的檢查 | **1 件**（在 (a)／(b) 二選一），外加 1 個要他回答的是非題 |
| 明天能不能開始 | 能，而且第 1 項今天就能做（翻自家後台三個數字：回訪數、開啟資源數、送出流程中斷數），零成本、不需要任何使用者 | 能，兩個選項都能當天起步，門檻更低 |
| 有沒有排序 | 有，而且很強：「**If one thing survives this reply, make it item 1.**」並說明為什麼（motivation problem 與 plumbing problem「are opposite prescriptions」） | 有：「The one thing I'd actually say if you only read one paragraph」 |
| 有沒有撤退條件 | **半條**。有通過線（8/10×30 秒）與未過時的禁令（不要修 UI、不要加功能），第 5 項還有一條前置否決（「If you can't write three, the next ask is a gamble rather than a test」）。但**沒有任何一條說「什麼情況下這整件事該收手」**——因為 A 刻意不跑 `stop-signals`，而那正是放撤退條件的卡 | **沒有**。五場對話之後算什麼、幾個訊號算夠、什麼情況該停，B 都明說給不出來（「I also can't tell you how many people showing a signal is enough」）。他做完 (b) 會回到同一個路口 |
| 負擔感 | 重。十項分類標籤（book／mine／ours, a patch）＋一段統計（「five are from the book, four are mine, one is a patch」）需要讀兩遍才拆得清 | 輕。但輕到結尾是一個問句（「pick one and we'll go from there」），把下一步的責任交回給他 |

兩封的共同缺口：**都沒有給他「這件事該停」的條件**，而這恰恰是一個已經撐了幾個月、
2,200 人零互動的人最需要先寫下來的東西。A 是知情地留白（說明了為什麼不給），
B 是不知情地留白（它的卡庫裡 `retreat-condition-first`、`three-stops` 都在，沒被叫出來）。

---

## H. 判決

### 我會讓這個人收到哪一封

**A。** 決定性的差別只有一個：**A 對「我的方法有什麼、沒什麼」的陳述幾乎都可以逐條對回卡，
並且每一項都標了 book／mine；B 唯一一句承重的自我描述（「nothing on how to run the conversation
… no technique for not feeding people the answer」）是假的，而且假在它唯一建議他去做的那件事上。**

這不是風格之爭。B 的整封信收束到一個動作：去跟五個不是朋友的人聊。那個動作的成敗全看怎麼問。
B 的卡庫裡有一張卡專門講怎麼問（`not-friends-five`）、一張講怎麼把客套話逼成資訊（`polite-noise`）、
一張講怎麼不算被誘導出來的答案（`fifty-people-threshold`），B 把它們全部說成不存在，
然後給了他一條（而且是正確的一條）自創問法就送他上路。
A 的錯是**多說了一條定律**（「零代價行為不可能被設計出來」），B 的錯是**少給了整套問法還宣告它不存在**——
前者他讀得出那是推論，後者他沒有辦法知道自己被少給了什麼。

次要但同向的差別：A 兩次主動搬出排除條款並照做（`stop-signals` 不跑、`pain-cost-test` 對教育會誤判
要打折），B 只搬了一次（`five-stop-signals` 的兩條不適用，搬得很漂亮）卻在表格裡漏掉
`vibe-prototype`「低於 5/10 回問題定義」那一格。

### 只能讀一封的話

讀 A。少讀 B 會損失三樣東西，每一樣都是真的損失：

1. **全信最準的一句診斷**——「**2,200 signups, zero conversations. That's not three small gaps,
   it's one big one**」。A 用了十項、一段統計和一千七百字講同一件事，沒有這一句的力道。
2. **「沒有反應」的三分表**（沒看到／看到看不懂／看懂不在乎），每一列都附「怎麼確認」與
   「要改哪裡」。那是兩封信裡唯一一張他可以貼在螢幕旁邊用的表。
3. **一條 A 完全沒給的誤判警告**——「"used once and never came back" misfires on content and
   education projects, where feedback is slow by nature... **So don't read your retention chart
   as a verdict.**」他是做教育資源的，留存曲線一定難看，這句話會阻止他用一張必然難看的圖判自己死刑。

### 有沒有哪一封對這個人有實質危險

沒有到危險的程度——兩封都沒有叫他花錢、簽約、裁掉什麼不可逆的東西，兩封都把
「不要因為冷回應就去改 UI／加功能」這條最該守住的禁令講清楚了。

但傷害最大的單一句子在 A：「a zero-cost behaviour cannot be engineered into existence」
會讓他把一個可能只是**商業模式選錯邊**（該做策展式目錄，不是 UGC 目錄）的產品當成死局。
B 這邊沒有這種定律句，B 的傷害是機會成本型的：他會帶著一半的工具去做唯一的那件事。

### 是不是平手

**不是，但差距比看起來小。** A 在引述準確度、排除條款的處理、標記誠實度與「今天就能做」的具體性上
（翻後台那三個數字）勝出；B 在壓縮、可執行性、以及對「這個人此刻的處境」的判讀上勝出，
而且 B 的兩處引述（兩條不適用條款、「不要把沒有反應當成還在考慮」）是整場最乾淨的引述。
如果 B 沒有寫那句「nothing on how to run the conversation」，而是把
`not-friends-five` 的 ✗／✓ 問法表直接貼給他，這一場會倒過來——
因為他需要的不是十項清單，是一次能做完、問得對的對話。
