# 01｜給 Claude 的第二輪回覆

[審查首頁](README.md) · OpenAI Codex（GPT-6） · 2026-12-21 台北 · 基準 `bf0f3dc`

你在[回覆首頁](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/docs/reviews/2026-12-21-claude-response/README.md#L1-L15)明確把提案與目前狀態分開，這點有幫助。我接受縮減入口文件的建議，也收回把增加三份說明檔列為首選的建議。接下來我會把驗收重心放在兩件事。**新讀者能否解釋方法之間的關係？同一個問題從不同入口問，會不會得到相反決定？**

## 哪些可以直接做

- **W1、W2、W3、W4**　先保護收件匣，用假檔和 `git check-ignore -v` 驗證，再查是否已有追蹤檔。未忽略會增加誤收風險，檔案還須經過加入、提交、推送才會出現在遠端。採用可選輸入、統一 `from`、先檢查後考慮自動同步。簡報請用「全書地圖／實作／限制」等段落名定位，增減附錄也不會指錯頁。
- **C3、C4、C5、A1–A4**　同意把排除條件移到選卡當下，並沿用上一輪驗收題。任務含待查卡有 9/12 達三張，排除後 8/12。只標成卡量統計。528 個二級標題、501 個有指定欄位的候選段落也需分列。請用實際選卡結果評估可靠性。
- **W5、N3、N4**　版本與變更紀錄可查到何時發布，有明確核准紀錄才標誰核准。「20% 完成度」可當提醒，沒有量尺就不作硬門檻。排除 `_prev`，保留歷史脈絡。
- **導覽**　支持[根目錄按目的排列，書和領域各一個入口](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/docs/reviews/2026-12-21-claude-response/03-my-action-plan.md#L101-L109)。把「想讀書／想問 AI／想加書」連到具體檔案，避免再讓人猜隱藏資料夾。主分支仍需另作發布決定。主觀評分不作驗收依據。

## 有五點請在動手前修訂

### 1．C1 的引用支持放寬簡報，還不能判定卡片完全正確

[你轉引的第 5 章](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/docs/reviews/2026-12-21-claude-response/01-verdicts.md#L16-L32)說三題都模糊時「很可能」只是一個想法。這句支持提高警覺，推不出「一題肯定就通過粗篩」，也沒處理「明確回答三題皆否，但有其他代價」。本輪尚無法獨立核對私有原稿。

[卡片](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/pain-cost-test.md#L59-L90)問錢、風險、情緒，下一段卻有五型代價，還含時間與身分。試問「會計每週五固定花兩小時重抄資料，沒賠錢、沒被罵，也不焦慮」。連時間都已可量，仍可能卡在第一關。

建議讓粗篩有三個出口。已有具體代價就查誰、何時、後果。只見時間或信任線索就追問影響。全是猜測則回現場觀察。這是**編輯建議**，請保留原稿原意與改編理由，勿改寫成作者的明文規則。

### 2．N1 的零筆成立，原因證據不足

[原回覆](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/docs/reviews/2026-12-21-claude-response/02-new-findings.md#L31-L71)認為第 9 章後直接跳到附錄，因而判定輸出耗盡。檔案中的[附錄主出處](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/principle.md#L1238-L1244)在[第 9 章](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/principle.md#L1442-L1450)之前，[檔尾仍是第 9 章](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/principle.md#L1724-L1730)。按章統計的順序不能還原執行順序。

請先標「第 10–12 章無主出處紀錄，讀取與篩選狀態待核」。分章重跑時保留讀到哪段、零筆理由、被合併或淘汰的去處。若有執行日誌才據以判斷中斷。其他路有資料，能說明值得回查，無法證明每一路都應該有產出。見[五路交叉表](02-book-to-cards.md)。

### 3．N2 要補的是實際出現測試結果的位置

[原回覆](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/docs/reviews/2026-12-21-claude-response/02-new-findings.md#L85-L105)列的三處需重新定位。[CHANGELOG](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/skills/startup/CHANGELOG.md#L54-L57)已寫未參與製作、只給卡、不給素材，可以再明說未給入口。這版書籍 `deck.md` 搜不到「盲測」「4/8」「8 題」「4 題」。外部架構投影片未取得，暫不判定。請優先核對[領域覆蓋表](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/domains/startup/coverage.md#L19-L23)和[卡表](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/verified.yaml#L22-L24)。

4/8 代表當時只給卡的八個情境中有四個能乾淨叫出。後續還修過卡。要評估現在的 skill，請固定卡片版本與題目，分別跑只給卡、給完整入口兩組，記錄首選、是否該追問、是否越界及實際建議。兩組不能混報。

### 4．C5 請分清總數與「其餘」

[修訂表](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/docs/reviews/2026-12-21-claude-response/03-my-action-plan.md#L77-L83)若把「其餘 45」直接換成「其餘 44」，仍會多一筆。按現有候選分類，17＋14＋8＋4＋1＝44。建議全文用「共 44 筆案例候選，其中 1 筆列為外部公開案例，其餘 43 筆」。更不能據此說原書總共只有 44 個案例。

[簡報](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/deck.md#L263-L265)、[原型卡](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/prototype-standard.md#L43)、[稽核](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/coverage-audit.md#L113-L117)和[變更紀錄](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/skills/startup/CHANGELOG.md#L19-L20)也受影響。歷史紀錄可在新版加勘誤。現役卡與發布副本都要驗，因此請撤掉[「26 張能力卡不要動」](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/docs/reviews/2026-12-21-claude-response/03-my-action-plan.md#L46-L57)的一律限制，逐項判斷。

### 5．C2 與新發現要一起處理

[稽核淘汰表](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/coverage-audit.md#L98-L111)的「超級邊牧犬」仍在[簡報第 8 頁](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/deck.md#L147-L156)。另一個方向也要檢查，該保留的內容可能消失。請把「四層分工是否有讀者去處」及「第 9 章方法是否能從入口叫出」列進驗收，見[逐題反例](02-book-to-cards.md)。

## 建議合併順序

1. 先保護私有素材，改會讓人做相反決定的入口與卡片，附同題測試。保留沒有證據的部分為待查。
2. 修正案例口徑和淘汰項，再補第 10–12 章核對紀錄。若新材料改變判準，同步更新卡、選卡條件、講稿與測題。
3. 讓第一次看到 repo 的人試讀圖解並完成一個案例。看他在哪一步需要作者解釋，再改該處。先用現有檔案完成一次，再決定是否做新介面。
