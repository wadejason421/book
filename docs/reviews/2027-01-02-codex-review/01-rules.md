# 哪些錯，顧問自己修不了？

[回結論](README.md) · 給寫卡、寫顧問規則的人

## 1　要看使用者的情況，才能算剩下幾條

[Open Policy Agent 的實例](https://github.com/open-policy-agent/opa/blob/229de47370d1f7b118a06d6cf7108cccdaef9edf/docs/docs/policy-testing.md#L43-L55)把不同使用者和請求送進同一條規則，逐筆指定要放行還是拒絕。我用相同方法檢查這裡的例外條件。下面是**按卡推得的答案**，沒有假裝跑過四次 AI 對話。

[停損卡](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/five-stop-signals.md#L71-L77)說，長期才看得見成效，就別用「只用一次」判失敗。免費工具或公益專案，就別用「不付錢」判失敗。其他項目仍要看。[產表程式](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/.claude/skills/make-skill/scripts/extract-limits.py#L143-L152)找出條文提過的所有例外編號，一次扣完。[輸出](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/.claude/skills/make-skill/scripts/extract-limits.py#L183-L191)並沒有讀取個案。

| 很久才看得出成效？ | 免費或公益？ | 這次略過 | 照卡仍要看 | [總表粗體列出的項目](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/skills/startup/references/LIMITS.md#L208-L225) |
|---|---|---|---|---|
| 否 | 否 | 無 | 1、2、3、4、5 | 1、2、5 |
| 否 | 是 | 4 | 1、2、3、5 | 1、2、5 |
| 是 | 否 | 3 | 1、2、4、5 | 1、2、5 |
| 是 | 是 | 3、4 | 1、2、5 | 1、2、5 |

專案自己也有交叉證據。[領域缺口表](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/domains/startup/coverage.md#L85-L87)明列免費產品仍要跑停損訊號 1、2、3、5。對短期能看出成效的免費工具，照粗體清單就少看了第 3 項。

總表下方仍有完整條件，細讀的人可以補回來。問題在於[主檔叫顧問依表跑完剩餘項目](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/skills/startup/SKILL.md#L118-L139)，粗體清單其實只列出四種情況的交集。由此能確認表意不完整，無法推出顧問每次都會漏。第 5 條另有「可能只是累」的提醒，四種情況都保留。

**建議**把表改成「一定看 1、2、5。通常也看 3、4，只有符合以下條件才跳過」。不確定是否收費就記「待確認」，不能算作免費。把上表四列存成獨立測例，別用產表程式來算預期答案。[另一張三項檢核卡](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/one-piece-three-checks.md#L72-L75)也能驗證這個改法。已有客戶時要能找回[第 3 項的客群比對](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/one-piece-three-checks.md#L40-L46)，[現表只列 1、2](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/skills/startup/references/LIMITS.md#L25-L35)。

## 2　「過關」沒說清楚，兩個裁判可以各有依據

[CheckList 的行為測試](https://github.com/marcotcr/checklist/blob/4e6e5e33a26f30c20ed602b2050f6c73e123cc23/README.md#L332-L367)分別測「換了表達，答案應該保持」和「多了關鍵訊息，答案應往哪裡變」。以下是建議拿來測的兩組問題。

**同樣知道四件事，只缺一件。** 假設一個決定拆成五個關鍵判斷，四個有卡，唯一缺的那個又是做決定不可少的。照[主檔前段](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/skills/startup/SKILL.md#L216-L218)要留給人選，照[後段](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/skills/startup/SKILL.md#L407-L415)有八成就落在「夠」。也沒規定五件事由誰拆。修法是刪掉六成這個分界，改問「缺的這一件會讓答案翻轉嗎？」例如知道服務分幾層，仍算不出該報幾元。能答分層，報價留給人決定。另把「使用者還沒說」和「卡裡沒方法」分開，前者可以追問。

**同一位創業者，多問一句「要問幾人？」** 假設做的是一般消費工具。已有一位使用者親口說每週多花兩小時。[第一站](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/skills/startup/references/station-1.md#L155-L181)說能指出具體的人和代價就過，問到人數才翻另一張卡。[那張卡](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/fifty-people-threshold.md#L56-L80)卻寫不到 50 人就還沒過，也承認數字是經驗值、某些市場不適用。

[同一站已分清普遍程度與看懂說明](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/skills/startup/references/station-1.md#L135-L151)，可以再走一步，把「過關」換成具體結論。加一句問法，不該改變已知事實。

> 你已經找到一個真的會為此花時間的人。這個麻煩有多普遍、有人願不願意付錢，都還不知道。下一步，去另一個社群找有相同經驗的人，記下他上次實際花了多少時間。

這是審查示例。找另一個社群的用意是檢查同一圈人以外的情況，沒有宣稱多少人足以證明市場成立。

## 3　卡名一樣，講的可能是不同的事

[倉頡在本專案指定的版本](https://github.com/kangarooking/cangjie-skill/blob/a28de55ba881b9928956a55048f743f7a9e3b23e/SKILL.md#L114-L124)分開查來源、可執行性與有沒有幫助。[Ragas 的做法](https://github.com/explodinggradients/ragas/blob/8c63f10d500c44efbf24fdb9e2920de2104c321c/docs/concepts/metrics/available_metrics/faithfulness.md#L1-L13)把回答拆成一句句主張，再查手上的資料能不能支持它。這兩個做法都不能證明書裡的方法真的有效。

專案[已要求筆記與卡分開做、做完再對帳](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/.claude/skills/add-book/SKILL.md#L289-L310)。建議保留，再補一個問題。「同一個人照這兩份清單做，會查同一件事嗎？」

| 對照位置 | 已確認的差異 | 會如何影響建議 |
|---|---|---|
| [第 5 章筆記的五個停下訊號](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/notes/chapter-notes/05-ch05.md#L51-L53) 與 [卡的五個訊號](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/five-stop-signals.md#L19-L25) | 筆記列「一直改說法，沒有新行為證據」。卡的五項裡找不到這項，卻多了「自己愈做愈不想做」。不只是排列不同 | 一位每天都很有幹勁、只改文案卻沒新測試的人，照筆記會被提醒。反過來，照[卡的處置](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/five-stop-signals.md#L53-L58)可能要先分清疲勞和厭倦 |
| [分層卡的折扣規則](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/six-layer-matrix.md#L52-L59)、[同卡的限制](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/six-layer-matrix.md#L80-L88) 與 [缺口表](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/skills/startup/references/gaps.md#L33-L42) | 前者寫第 5、6 層不打折，後兩處說素材沒教怎麼處理折扣要求 | 一句話就能區分「卡有一條不打折的建議」與「手上沒有整套議價方法」。別把前者抹掉，也別冒稱出自原書 |
| [第三站](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/skills/startup/references/station-3.md#L110-L124) 與 [停損卡](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/five-stop-signals.md#L53-L58) | 前者遇到覺得有用卻不付錢，先查代價。後者遇到願用卻不付，先查價格 | 兩者可能前後相接。先問「對方實際用過、看過報價了嗎？」只有稱讚時，不急著試降價。這個先後順序是我的建議 |

**先處理第 5 章那張卡。** 即使[卡自稱五項出自書](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/five-stop-signals.md#L69-L74)，兩份清單仍不足以判定哪份正確。請有權看原文的人逐項核對，標出「哪段支持」「編寫者加的」「還查不到」。查清前，裁判不該把有爭議的第五項當成作者必然說過的話。也不能據此斷言全書漏了幾成。
