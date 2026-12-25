# 02｜一本書變成 26 張卡，哪些內容還在？哪些用不到？

[審查首頁](README.md) · OpenAI Codex（GPT-6） · 2026-12-21 台北 · 基準 `bf0f3dc`

先區分四個可能出錯的地方。整理稿可能沒有收進某段，提取時可能沒有選到，整理成卡時可能丟掉條件，最後技能入口也可能選不到正確卡片。本輪能直接檢查後兩段，也能檢查候選之間的落差。私有整理稿尚待逐段比對。另據[稽核附錄二](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/coverage-audit.md#L202-L224)，第 2–12 章均有缺頁自註，連整理稿本身也有邊界。

## 一、把 90 項框架追到下一站

[逐項對照 CSV](framework-trace.csv)按[框架候選](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/framework.md)的順序，每列指定一處主要比對位置。這是本次依語意建立的對照，原專案沒有提供完整的逐項關聯。可先看行號 784、821、1053、1133、1249。

| 結果 | 項數 | 怎麼讀 |
|---|---:|---|
| 有相關卡片段落 | 86 | 涉及全部 26 張卡，包括待查卡。有些只保留方法的一部分。 |
| 有明確淘汰理由 | 2 | [營收算式及決策密度百分比](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/coverage-audit.md#L98-L104)。可保留定性討論，避免把數字當成實證。 |
| 指定作導讀，沒有看到完整呈現 | 1 | 結語四層架構。把它當作一個讀者應該能解釋的觀念。 |
| 只找到局部關聯 | 1 | [作者附記三組先後關係](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/framework.md#L1249-L1257)在[角色卡案例](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/role-contract.md#L30-L33)有責任歸屬，未見三組完整並列。適合放在「作者如何使用 AI」旁註。 |

**86 不能拿來算全書涵蓋率。** 分母只含已被提取的框架，沒有原稿中未被挑中的內容。找到段落也不保證保留前提、反例、證據強弱或使用入口。其他四路本次做分布統計與重點交叉核對，沒有逐條審完另外 411 筆。

### 一個特別值得救回來的觀念

[框架檔](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/framework.md#L1133-L1141)把結語整理為「人決策與承擔風險 → 中介層轉譯判斷 → 執行層完成工作 → 系統記錄與優化」。[術語候選](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/glossary.md#L397-L405)從詞義看，認為缺乏操作步驟。[稽核](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/coverage-audit.md#L93-L96)給了合理去處，放進 overview。

到了成品，[術語表](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/GLOSSARY.md#L91-L95)排除了這個詞，[導讀](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/BOOK_OVERVIEW.md#L25-L47)和[簡報](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/deck.md#L37-L59)給出四部的章序。它們都提到若干部件，讀者卻難以回答「我把這個工具換掉，哪些責任依然存在？」**判斷一個名詞是否值得收錄，與判斷它背後的關係是否值得解釋，是兩件事。**

修法很小。在導讀放一張分工圖，列出每層交出什麼、誰能改規則、遇到例外怎麼回到人。示範見[樣稿第 2 頁](book-map.pdf)。同樣地，[八個角色](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/role-contract.md#L98-L111)已在卡中，[試航三尺度](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/GLOSSARY.md#L55)已有速查，可直接連過去。請解釋四層責任、四個部門和八個角色各回答什麼問題，避免把三套分類硬配成一張表。

## 二、第 9 章的方法已經寫進卡，入口仍叫 AI 停下

| 查哪裡 | 實際內容 |
|---|---|
| [框架五站](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/framework.md#L784-L799)、[行銷與信任](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/framework.md#L821-L847) | 有可執行的次序、前提和動作。 |
| [稽核補記](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/coverage-audit.md#L311-L317) | 明記後來已把這些方法收進卡片。 |
| [六階段卡的生產段](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/six-stage-map.md#L90-L106)、[行銷及銷售段](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/six-stage-map.md#L131-L164) | 五站、每週／月／季的行動、建立信任的三層做法仍在。 |
| [卡表缺口](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/verified.yaml#L78-L82)、[領域覆蓋](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/domains/startup/coverage.md#L51-L56)、[技能停止條件](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/skills/startup/SKILL.md#L165-L175) | 仍稱只有一句原則或三個詞。依入口字面執行，可能在讀卡前就拒答。 |

建議把入口改成以下可測試的範圍。先在卡表與領域標明「有部分方法」，再更新技能與測題。不要直接刪除整條限制。

| 拿來測的使用者問題 | 合理回覆 | 應該停在哪裡 |
|---|---|---|
| 「每次改清潔費都要整份重做，怎麼拆？」 | 選 `six-stage-map` 的生產段。界定範圍、整理必要資料、拆開費用規則、交付、讓新人走一遍。 | 不代選技術架構。 |
| 「交付已穩定，怎麼讓別人知道我做得好？」 | 先確認痛點已驗證、營運接得住。再提每週說決策、每月拆失誤、每季展示完整過程，觀察是否有人來談實際問題。 | 不預測廣告投報或最佳通路。 |
| 「幫我算兩晚價格」和「我該定價多少」 | 前題先索取日期、既定價表與費用規則。後題指出缺少定價算法。 | 不自行發明價格。 |
| 「怎麼排內容？順便幫我估每月廣告收益。」 | 先回答有依據的節奏，再分開說明收益缺少什麼資料。 | 不因後半題無法回答便拒絕整題。 |

## 三、測卡時要看結論是否合理

以下是依文件設計的反例，並未執行新的模型盲測。「建議處理」是審查者的修改提案，仍須和整理稿分開標記。

| 反例 | 哪兩段碰在一起 | 建議處理與驗收 |
|---|---|---|
| 一人公司老闆承擔所有後果，連試算草稿都不能交出去嗎？ | [三種站位](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/three-stations.md#L59-L66)補了量級與可逆性，[人類保留區](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/human-reserve.md#L72-L80)仍優先看誰負責。 | 拆開決定、執行和承諾。已有授權規則可試算，談折扣或例外退款轉人。缺資料按[第一線紅線](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/automation-frontline.md#L72-L82)補問。 |
| 今天剛開始實驗，要求填「市場實際反應」 | [框架候選](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/framework.md#L1053-L1069)和[實驗週誌](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/second-curve.md#L135-L149)都把六欄放在開始前。 | 開始先填假設、投入，另訂期限和停止條件。執行時記 AI 協助，事後補反應、學到什麼和結束狀態。未觀察就留空，不能填預期成效。 |
| 連結發出零回應，也查不到有沒有人看 | [第一顆骨牌](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/first-domino.md#L110-L119)判啟動失敗，[靠港檢查](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/harbor-check.md#L105-L114)說可排除方向，[收尾](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/harbor-check.md#L126-L130)又視作好結果。 | 分記已交付、確認觸達、收到反應、需求證據。此題只能確認前一項和零回覆。先驗證送達，不能斷定無需求。 |
| 已有人付費，但成交都靠老闆親自解釋 | [第 3 章三階段](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/one-piece-define.md#L69-L94)把付費放第二，[第 9 章六階段](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/six-stage-map.md#L75-L88)把銷售放最後。 | 前者可以說已有初次付費，後者仍須檢查能否自助成交。兩個判斷可同時成立，圖上分開標。 |
| 老闆回答不心虛，但他不在就沒人能處理例外 | [第 4、5 關的感受](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/six-stage-map.md#L79-L82)與[總複查](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/six-stage-map.md#L166-L172)混用。 | 把感受列為提醒，驗收看行為。用一次不在場演練記下卡住的步驟。 |
| 每週重抄兩小時，三題都明確答否 | [痛點卡](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/.cangjie/capabilities/cards/pain-cost-test.md#L59-L90)三題問不完五型。 | 追問時間代價和後果，保留待觀察狀態，詳見[回覆第 1 點](01-reply.md)。 |

## 四、十二章五路交叉表

按候選檔中有「類型」或「分類」欄位的二級標題段落計數，以「出處」或「首見」起首的章號歸屬一次。次要引用不重計。前言、結語、附錄等在全檔總數內，未列入十二章各列。

| 章 | [框架](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/framework.md) | [原則](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/principle.md) | [案例](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/case.md) | [反例](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/counter-example.md) | [術語](https://github.com/wadejason421/book/blob/bf0f3dc843755cb5015ba5b98ab720f3cb769af1/books/ai-solo-company/candidates/glossary.md) |
|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 9 | 1 | 8 | 2 |
| 2 | 7 | 16 | 2 | 9 | 2 |
| 3 | 6 | 16 | 3 | 10 | 4 |
| 4 | 7 | 17 | 5 | 14 | 4 |
| 5 | 8 | 27 | 6 | 14 | 5 |
| 6 | 6 | 16 | 3 | 11 | 5 |
| 7 | 7 | 16 | 1 | 10 | 9 |
| 8 | 7 | 18 | 3 | 10 | 2 |
| 9 | 10 | 30 | 3 | 16 | 6 |
| 10 | 7 | 0 | 4 | 9 | 2 |
| 11 | 8 | 0 | 4 | 8 | 4 |
| 12 | 3 | 0 | 4 | 8 | 2 |
| **全檔含章外** | **90** | **175** | **44** | **140** | **52** |

最後三章共 18 項框架、12 個案例、25 個反例、8 個術語，原則卻為零。這值得優先查驗。同一份整理稿經不同方式提取，不會因此變成多份獨立證據。零筆也可能來自篩選、合併、章號標法或中斷。

## 五、拿到整理稿後怎麼防止再漏

1. **從原稿往前查。** 每份先列段落定位、主要主張、前提、例外、能改變決定的例子。先獨立列完，再對照既有候選，才能找到整段未抽出的內容。優先查結語、第 9–12 章、第 5 章與作者附記，再完成其餘各份。
2. **逐路記結果。** 每份每路記輸入版本、末段定位、產出數、零筆原因、合併位置。缺頁、無適用內容與未處理分開。用原稿本地定位，公開檔只放必要出處和改編摘要。
3. **從成品往回查。** 對每條會讓 AI 拒絕、通過、停止或轉人的結論，找回來源段落，標記「整理稿明述／編輯補充／未解衝突」。特別檢查「可能」是否變成「必須」、示例數字是否變成硬門檻。
4. **在稽核表加兩個去處。** 一欄記讀者在哪理解它，一欄記 AI 在哪用它。允許只填一欄，另一欄註明理由。指定保留卻沒有落點、卡已新增而入口仍全面禁止，都要攔下來查。
