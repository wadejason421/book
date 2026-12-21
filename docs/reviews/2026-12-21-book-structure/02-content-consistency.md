# 02｜同一份知識，為什麼會得到兩種答案？

> [回到修訂索引](README.md) · OpenAI Codex（GPT-6） · 2026-12-21 · 審查版本 `2a0aee9` · 討論稿

## C1　痛點判斷的通過條件相反

**示例**　某家店的店長每週五對帳都會因重複入帳損失 2,000 元。他沒有被客訴，也沒有失眠。

| 查閱位置 | 條件 | 套用結果 |
|---|---|---|
| [簡報第 9 頁](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/deck.md#L172-L188) | 「三題自測全部答得出具體代價」 | 只符合金錢一項，會被擋下 |
| [能力卡 E 段](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/cards/pain-cost-test.md#L103-L108) | 至少一題明確 YES，能歸類代價，人物、情境、代價都具體 | 可進下一步驗證 |

**建議改稿**　「三題中至少一題有明確代價，且能說清楚誰、何時、損失什麼，就通過初篩。有人受損，仍需另驗證他是否願意採用或付費。」以現行能力卡為校對起點。若有原始筆記可查，先確認原意。同步檢查[入口摘要](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/skills/startup/SKILL.md#L60-L65)和速查表。

**驗收**　同一題給讀簡報的人和只拿發布包的 AI。兩方都只通過初篩。另給「感覺大家效率不太好」，兩方都要追問具體代價。

## C2　淘汰內容和退役卡重回簡報

- [淘汰清單第 54–59 行](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/rejected/unsourced-numbers.md#L54-L59)明確排除「90 天內變成基本配備」與「一杯咖啡＋一個週末」。[簡報第 67、70 行](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/deck.md#L63-L74)仍把它們列為核心主張。可保留「執行工具的優勢可能縮短」「試錯成本應可承受」等定性內容。原書作者的說法即使保留在導讀，也應標明缺乏依據。
- [簡報第 80 行](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/deck.md#L78-L96)和[組裝範例](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/.claude/skills/add-book/references/assemble.md#L35-L43)仍用 `cap.solo.pain-telescope`。[變更紀錄](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/skills/startup/CHANGELOG.md#L36-L37)已記下它的退役。第 5 頁三題與五型對應 `pain-cost-test`，另有三輪追問時再連 `pain-3rounds`。範例任務 `validate-pain` 也要對準現行 `test-pain` 或標為虛構範例。
- [簡報第 180 行](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/deck.md#L176-L182)提到十人有八人懂，漏了[原型卡的 30 秒條件](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/cards/prototype-standard.md#L5-L13)。[稽核更正](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/coverage-audit.md#L163-L170)將「20% 完成度」降為態度宣告，[數字整理表](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/rejected/unsourced-numbers.md#L44-L52)仍列為標準。建議標出更正日期和現行解釋。

**驗收**　檢查現行卡表、模板與簡報中的有效引用。歷史紀錄提到已刪 ID 是合理的，不能把歷史說明也刪掉。多做一次人工核對，確認摘要沒有更改數字、條件和例外。

## C3　單卡修正沒有傳到入口

| 問題 | 為何可能判錯 | 建議寫進摘要的例外 |
|---|---|---|
| 事情能否交給 AI？ | [入口](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/skills/startup/SKILL.md#L89-L97)和[簡報第 7 頁](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/deck.md#L126-L141)要求問誰負責。一人公司幾乎都答「我」 | 採用 [three-stations 的補充](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/cards/three-stations.md#L59-L66)，同看代價量級與可逆性。FAQ 草稿可重做，對外承諾退款要人確認。第 7 頁也應連到這張主卡 |
| 很多稱讚，另有人已安排試用 | [停止速查](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/skills/startup/SKILL.md#L135-L142)寫命中任一條就暫停 | [stop-signals 的混合訊號例外](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/cards/stop-signals.md#L115-L122)要求先看實際行動。列為整理者補充，避免把一次試用說成付費驗證 |

## C4　任務卡數與缺口是兩種問題

由 [domain.yaml](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/domains/startup/domain.yaml#L56-L97) 的 `serves` 按卡 ID 與任務去重重算。卡片可同時服務多個任務。對照[首頁](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/README.md#L27-L34)與[覆蓋表](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/domains/startup/coverage.md#L25-L40)。

| 任務 ID | 使用情境 | 全部卡 | 排除待查 |
|---|---|---:|---:|
| find-order | 找值得做的事 | 1 | 1 |
| ship-first | 先交付 | 4 | 4 |
| define-one-piece | 定義目標 | 3 | 3 |
| translate-order | 交辦 AI | 2 | 2 |
| test-pain | 辨認痛點 | 4 | 3 |
| low-cost-trial | 低成本實驗 | 4 | 4 |
| build-fleet | 建立 AI 團隊 | 3 | 3 |
| systemize-repetition | 系統化 | 3 | 3 |
| locate-stage | 定位階段 | 4 | 3 |
| hold-the-line | 人要保留的決策 | 4 | 2 |
| try-second-curve | 第二曲線 | 3 | 3 |
| start-today | 開始行動 | 1 | 1 |
| **至少三張的任務** | **首頁原寫 10/12** | **9/12** | **8/12** |

容易漏算的是 `translate-order`，只有兩張。排除待查後，`hold-the-line` 也只剩兩張。**卡數只描述資料量。** 同一本書的四張卡並不等於四個獨立來源，更不能直接當成答案準確率。

按[機械定義](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/.claude/skills/add-book/SKILL.md#L102-L113)，已登記但無卡的任務有 0 項，未掛任務的卡有 0 張。[覆蓋分析](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/domains/startup/coverage.md#L46-L66)另列 5 項缺方法的主題和 3 張掛得勉強的卡。保留這些有用觀察，分欄展示「已登記任務無卡」「未列入任務的需求」「無任務的卡」「關聯較弱」。把未讀書的推測分歧列為待查假設，跟已確認跨書衝突分開。

## C5　528 條候選的計數口徑

[原稽核表](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/coverage-audit.md#L1-L37)記錄 528 條。按五份文件的二級標題切段，再找「類型」或「分類」欄。

| 候選檔 | 行數 | 二級標題 | 有欄位的段落 | 差額 |
|---|---:|---:|---:|---:|
| [框架](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/candidates/framework.md) | 1,270 | 92 | 90 | 2 |
| [原則](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/candidates/principle.md) | 1,731 | 185 | 175 | 10 |
| [案例](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/candidates/case.md) | 506 | 45 | 44 | 1 |
| [反例](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/candidates/counter-example.md) | 1,602 | 154 | 140 | 14 |
| [術語](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/candidates/glossary.md) | 515 | 52 | 52 | 0 |
| **總計** | **5,624** | **528** | **501** | **27** |

其餘 27 段包含章名、缺口說明與比喻清單。501 段各有「出處」或「首見」。這只能重現兩種口徑，不能確定原作者怎麼統計，也不能把 501 當成去重後的知識點。建議在萃取時給候選 ID，另記合併、參考與淘汰去向。

還有兩個需回查的訊號。

- 案例的分類共有 17 自身、14 假設、8 無法判斷、4 轉述、1 公開，合計 44。扣掉公開案例尚餘 43，與[入口所述「其餘 45」](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/skills/startup/SKILL.md#L10-L16)不合。
- [原則檔](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/candidates/principle.md#L1-L16)標記全量掃描，但 175 筆出處沒有一筆以 ch10、ch11、ch12 開頭。框架檔分別有 7、8、3 筆。依[提取規則](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/.claude/skills/add-book/references/extract.md#L25-L32)應要求說明零筆原因。其他章條目仍會提到後三章，單憑此表不能判定沒有讀完。

重算方式與驗證邊界見 [06](06-evidence.md)。
