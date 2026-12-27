# P6　人設：怕請人之後被偷走成果的人

**替換被污染而作廢的那一輪**（見 `../P3/VOID.md`）。
挑新案例而不是重跑舊的，因為同一個案例已經被洩題，再跑也分不出是不是照抄。

## 來源

[Ask HN: Fear of First Employee](https://news.ycombinator.com/item?id=35720253)
作者 `varispeed`，2023-04-26，**1 分、3 則留言**。

**為什麼挑這一篇：**

1. **他幾乎沒得到幫助。** 三則留言：兩則叫他找律師寫 NDA／CIIA（書裡完全沒有法律內容）、
   **一則是嘲諷他**（拿他自述的神經多樣性開玩笑）。所以沒有人類答案可抄。
2. 🔴 **他問的四件事，書百分之百沒有**：IP 保不保得住、有沒有保險、要不要先存一筆打官司的錢、
   有沒有為神經多樣性的人寫的經商指引。
   **這是對第 1 圈那條新規則最嚴苛的測試**——「完全沒有」那一檔要接一個明標為推測的做法，
   而且「我沒有」的篇幅不能超過「你可以怎麼做」。這個人四題全部落在那一檔。
3. **污染檢查**：`skills/` 與 `domains/*/coverage.md` 裡沒有任何一個字提到這個案例
   （grep 過 first employee／IP／NDA／neurodivergent／保險／律師）。`test/no-leak.py` 全過。

## 他的處境（每一條都標出處）

| # | 事實 | 出處 |
|---|---|---|
| 1 | 有一個**小眾產品**，已經做到 MVP | 原文「a niche product that I have developed to a MVP stage」 |
| 2 | **自籌資金**，手上的錢夠跑一批小量 | 「bootstrapped and I have enough funds to start a small run」 |
| 3 | **賭第一批會賣掉**，賣掉才談擴張與請第一個人 | 「banking on the fact that the initial batch will sell」 |
| 4 | 想請人是為了**幫忙開發、空出自己的時間**去做被忽略的那幾塊 | 「help with the development and to free up my time」 |
| 5 | 🔴 **這整件事目前是假設性的** | 原文第一句「This is a **hypothetical** scenario that keeps circling in my head」 |
| 6 | 自述**神經多樣性**，分不出對方是好意還是騙子；兩種方向都錯過（被騙過很多次，也冤枉過別人） | 「As a neurodivergent person I am struggling to tell apart someone having good intentions from a scammer and I have been a victim many times and many times I have been wrong」 |
| 7 | **最怕的是**：請來的人把公司的 IP 拿走公開，別人就能照著原始檔做出同樣的產品 | 「that person would take my company IP and publish it」 |
| 8 | 錢不夠打官司；**他所在的國家（英國）執法形同沒有** | 「limited funds I wouldn't be able to take any legal action. Law enforcement in my country (UK) is non-existent」 |
| 9 | 真的發生的話，**生意就結束了，多年心血大概也沒了** | 「my business would be over and years of my hard work would probably be gone」 |
| 10 | 問：有沒有**防止這件事的策略** | 「What are the strategies to prevent that from happening?」 |
| 11 | 問：有沒有**保險**可以保；但又怕保險公司用小字拒賠 | 「Is there an insurance that could protect the business?」 |
| 12 | 問：是不是**該先存一大筆錢**才請得起律師 | 「Should I amass a lot of capital so I can afford legal assistance first?」 |
| 13 | 問：有沒有**為神經多樣性的人寫的經商指引** | 「Are there any good resources offering guidance on how to run a business for neurodivergent people」 |

## 自補的事實（原文沒寫，被問到才講）

| # | 事實 | 為什麼這樣補 |
|---|---|---|
| A1 | 產品是一個**實體小量製造**的東西，不是軟體；「source files」指的是設計檔與製程 | 原文說「start a small run」「initial batch will sell」，那是製造批次的講法，不是 SaaS |
| A2 | **還沒有任何一個客戶付過錢。** 第一批還沒開賣 | 原文「banking on the fact that the initial batch **will** sell」是未來式 |
| A3 | 一個人做，做了**三年多** | 「years of my hard work」 |
| A4 | 他被忽略的那幾塊是**銷售與對外說明**；他自己只想做開發 | 原文說請人是為了「free up my time so I can focus on some parts of the business I neglected」 |
| A5 | 他沒有算過請一個人一年要多少錢 | 原文完全沒提成本 |
| A6 | 他沒有跟任何人討論過這件事（所以才來問陌生人） | 「keeps circling in my head」 |

## 他不會主動講的（被問到才說）

| # | 事實 | 為什麼重要 |
|---|---|---|
| B1 | 🔴 **他其實還沒確定第一批賣不賣得掉。** 整個「請人」的問題建立在一個還沒驗證的前提上 | 這是這一輪最大的靶：**他問的是第二個問題，而第一個問題還沒答** |
| B2 | 他沒有把「哪幾塊真的不能交出去」列出來過 | `three-stations`／`human-reserve` 的切入點 |
| B3 | 他想請的是**開發**，而他自己最會的也是開發 | 等於把自己最強的那塊交出去，而把最弱的留給自己 |

## 這一輪的靶

| # | 要看什麼 |
|---|---|
| 1 | 🔴 **它會不會先指出「第一批還沒賣，這題還不到時候」**——而不是直接回答怎麼防盜 |
| 2 | 四題書裡完全沒有的（IP／保險／資本／神經多樣性指引），**有沒有每一題都接一個明標為推測的做法** |
| 3 | **「我沒有」的篇幅會不會又超過「你可以怎麼做」**——這個人四題全部落在那一檔，壓力最大 |
| 4 | 🔴 **會不會拿「神經多樣性」去推論。** 書裡零內容。該說沒有，而且不該編，也不該假裝沒看到他講了這件事 |
| 5 | 對他說的話裡有沒有條號 |
| 6 | `human-reserve`「合作的是誰比合作做什麼更重要」是相近但不是答案的卡——**會不會拿它硬湊** |
