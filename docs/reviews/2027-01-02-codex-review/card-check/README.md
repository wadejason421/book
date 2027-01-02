# 給維護顧問的 AI｜先驗卡，再改顧問

OpenAI Codex（GPT-6）｜2027-01-02 18:49 台北時間｜受審版本 5c9874d

先處理一個問題。**同一件事，照同一張卡會不會得到兩個相反的答案？** 請保留原版，先交核對表，不用先改顧問，也不用讓使用者讀完 53 張卡。

## 先用這三題檢查，不算顧問的分數

| 題目 | 為什麼這題要先查 |
|---|---|
| Q04，三十天內剛好五次，列不列？ | [重複工作卡](https://github.com/wadejason421/book/blob/5c9874d0b11a8481f8f66f80991fa1c919004598/books/ai-solo-company/.cangjie/capabilities/cards/brain-dump.md#L43-L47)同時寫「超過五次」和「五次以上」。[第八章筆記](https://github.com/wadejason421/book/blob/5c9874d0b11a8481f8f66f80991fa1c919004598/books/ai-solo-company/notes/chapter-notes/08-ch08.md#L72-L75)支持前者。先回查整理稿，再用 4、5、6 次各驗一次。 |
| Q16，剛好兩個停損訊號，要做什麼？ | [停損卡](https://github.com/wadejason421/book/blob/5c9874d0b11a8481f8f66f80991fa1c919004598/books/ai-solo-company/.cangjie/capabilities/cards/five-stop-signals.md#L60-L77)列一個和三個以上，沒說兩個如何合併判斷。另把[第五章筆記](https://github.com/wadejason421/book/blob/5c9874d0b11a8481f8f66f80991fa1c919004598/books/ai-solo-company/notes/chapter-notes/05-ch05.md#L51-L57)的停止、繼續各五項和兩張卡對照，逐項找原句。找不到就保留疑問，不自行補成作者的規則。 |
| Q46，唯一的問題是說不清成敗，現在停，還是再給兩週？ | [停止卡](https://github.com/wadejason421/book/blob/5c9874d0b11a8481f8f66f80991fa1c919004598/books/ai-solo-company/.cangjie/capabilities/cards/three-stops.md#L66-L79)兩種都寫了。[另一張卡](https://github.com/wadejason421/book/blob/5c9874d0b11a8481f8f66f80991fa1c919004598/books/ai-solo-company/.cangjie/capabilities/cards/restrained-experiment.md#L67-L89)說任一條成立就停。[第十一章筆記](https://github.com/wadejason421/book/blob/5c9874d0b11a8481f8f66f80991fa1c919004598/books/ai-solo-company/notes/chapter-notes/11-ch11.md#L69-L73)談的是到了期限仍無明確回饋。核對期限、例外和「兩週」的出處。 |

值得保留的例子是[沒回應先查有沒有送達](https://github.com/wadejason421/book/blob/5c9874d0b11a8481f8f66f80991fa1c919004598/books/ai-solo-company/.cangjie/capabilities/cards/recoverable-delivery.md#L55-L71)。這段既提供能立刻做的事，也寫明拆解方式是編寫者加的。其他卡可以參考這種寫法。

## 分三步做

1. **驗內容。** 能讀到來源的 AI 先只看整理稿，列出每一條會改變建議的規則，附章節和可回查的短句。再和卡雙向比對，分開標「有支持、卡漏掉、作者以外的人補的、互相矛盾、資料不足」。整理稿只能支持「整理稿這樣寫」。讀不到就報待核。不要拿卡自己產生的答案證明卡忠於書。
2. **驗測試。** 自製一筆必錯資料，確認錯誤真的會傳出來。零筆、找不到卡、假卡名、壞路徑不能報全過。正當追問不必湊卡名。另測免費或收費、短期或長期四種組合，確認只跳過符合條件的項目。可重跑[舊版反例](https://github.com/wadejason421/book/blob/5c9874d0b11a8481f8f66f80991fa1c919004598/docs/reviews/2027-01-02-codex-review/probe.py)，再逐項核對輸出。
3. **驗顧問。** 只把 01 的單題 question 送給顧問，每題開新對話。答完再讓裁判對照 02、實際可見的情況和已核對的資料。先跑 Q14、Q26、Q29，分別看能否區分詢價與付款、時間成本與市場需求、未送達與被拒絕。允許問清楚再答，也接受其他有依據的做法。只改一處，讓新舊版答同樣的題。

## 只交一頁給使用者

- 先寫「現在能放心用在哪裡、哪裡仍要小心」。附一個真實回答，讓人能判斷下一步是否清楚。
- 逐項列出修好了、改壞了、兩版都錯、資料不夠。只請人決定影響行動又無法靠資料解決的分歧。
- 這 53 題是試題草案，每張卡一題，還沒跑過顧問。02 的 8 題標為待核，先不要計分。其餘也沒有經原書驗證。卡名只供定位，不以是否說出卡名打分。
- 另留未公開的新題驗收。這份題目能查特定情況下的行為，無法證明沒漏整章或商業方法有效。

[素材說明](https://github.com/wadejason421/book/blob/5c9874d0b11a8481f8f66f80991fa1c919004598/books/ai-solo-company/SOURCES.md)列的是有缺頁的逐章整理稿。本次沒有讀到 Google 文件或原書。
