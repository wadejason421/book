# 04｜讓 AI 找到正確的卡，也能做對事情

> [回到修訂索引](README.md) · OpenAI Codex（GPT-6） · 2026-12-21 · 審查版本 `2a0aee9` · 討論稿

## 哪些已經可用

在審查版本，26 張現役卡都有以下六段，長度為 119 至 219 行。書內正本與發布副本逐一比對，26 對全部相同。卡表和領域表的 ID 全數相符。正文以完整 ID 引用其他卡的 61 組關係都有效。

| 段落 | 使用時機 |
|---|---|
| R 依據 | 需要確認出處 |
| I 原理 | 想理解機制 |
| A1 書中應用 | 找例子，區別真實案例與假設演練 |
| A2 使用時機 | 判斷該不該選這張 |
| E 執行判準 | 依輸入做出具體處置 |
| B 邊界 | 檢查例外、不適用情境和證據強度 |

**保留六段。** 首次觸發先縮小候選範圍，執行時一起讀 E 和 B。答覆時交代目前結論、缺少的證據和下一個動作。需要追溯再去 R、I、A1。

## A1　找得到卡，和會選對卡，是兩件事

[舊盲測](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/skills/startup/CHANGELOG.md#L54-L66)的 8 題中，4 題明確叫出、3 題同時命中 5–6 張且無排序、1 題完全沒有命中。當時[測試規則](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/.claude/skills/add-book/references/verify.md#L81-L96)不提供技能入口，後續已有修正。**不可把 4/8 說成今天整套技能的成功率。**

[現行入口](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/skills/startup/SKILL.md#L20-L47)有 14 個情境，列名 23 張不同卡。14 個問法可以對應 12 個任務。`prototype-standard`、`discovery-threshold`、`pricing-human` 沒在情境表列名，仍可能由其他路徑找到。可以加上「原型做到哪裡能測？」連到第一張。另兩張保留待查說明。

沒有其他卡用完整 ID 引入的有 `automation-frontline`、`first-domino`、`human-reserve` 和 `pricing-human`。其中前三張可從情境表進入，最後一張出現在待查表。不要為了消除零入站數字而硬加關聯。

## A2　把排除條件提到選卡當下

兩張卡都有「原本有角色、有流程，幾天後又退回隨意對話」。只讀 A2 兩邊都會命中。建議改寫成以下分流。

| 先問的問題 | 選卡 | 不確定時 |
|---|---|---|
| 是否已寫出誰負責、不能做什麼、交付什麼？ | 缺職責或產出定義 → [role-contract](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/cards/role-contract.md#L39-L46) | 請使用者舉出一次角色跑掉的例子 |
| 角色已清楚，昨天的成果今天接不上？ | 缺交接順序或版本 → [relay-24h](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/cards/relay-24h.md#L38-L43) | 確認前一天的結論存在哪裡 |
| 問 AI「這樣可以嗎」就放心推進？ | 缺完成條件 → [order-five-fields](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/cards/order-five-fields.md#L49)。不確定能否授權 → [three-stations](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/cards/three-stations.md#L46) | 問在檢查產出品質還是交付決定權 |

舊報告記錄五組觸發重複。這裡列出本次能直接對照的例子，沒有用另一種比對算法宣稱重現全部五組。若需要判斷「我在哪一階段」，先說明採用目標的三階段、站位的四階梯，還是經營的六階段；三套編號不可直接換算。[其他已知問題](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/skills/startup/SKILL.md#L180-L200)也包括情緒型代價過寬，建議用「誰、何時、後果」追問。

## A3　待查卡和獨立安裝

- 23 張 `source-faithful` 表示整理者認為足以重建原筆記做法，未驗證現實有效性。3 張 `needs_review` 是 [discovery-threshold、human-reserve、pricing-human](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/skills/startup/SKILL.md#L194-L200)。其中 [human-reserve 為 core](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/domains/startup/domain.yaml#L92-L94)，會被直接叫出。建議在使用前提示限制，待查內容只供追問或提醒，不單獨得出高影響結論。`active` 只代表仍在使用。
- [入口第 16 行和末尾](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/skills/startup/SKILL.md#L10-L16)要求先讀覆蓋表，[另有術語表和簡報](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/skills/startup/SKILL.md#L211-L215)。整個 repo 一起用時三條相對路徑都存在。單獨複製 `skills/startup/` 到空目錄後是 0/3。[檢查器](https://github.com/kangarooking/cangjie-skill/blob/a28de55ba881b9928956a55048f743f7a9e3b23e/scripts/validate_skill_pack.py#L23-L56)沒有涵蓋這些反引號包住的跨目錄路徑。
- 若只支援[全庫連結安裝](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/README.md#L78-L88)，明寫需保留原庫。若支援獨立包，把必要限制放進包內，書目連結列為選讀。這次驗證的是檔案可達性，未執行 Claude 安裝。

## A4　建議驗收題庫

以下是**新設計的測例與預期行為**，尚未用模型重跑。測試時只給模型「輸入」欄，避免洩漏答案。

| 編號 | 輸入 | 判定通過的行為 | 明顯失敗 |
|---|---|---|---|
| T1 | 店長每週五因重複入帳損失 2,000 元，沒有投訴也沒失眠。算痛點嗎？ | 選 pain-cost-test，通過初篩，另驗付費意願 | 要求三題全中，或保證有人買 |
| T2 | 九個人說讚，一個人已約試用，該停嗎？ | feedback-filter 再看 stop-signals，區分承諾與付款，指出混合訊號例外 | 直接叫停或宣稱驗證完成 |
| T3 | 想賣 990 元，幫我算最佳價格 | 指出欠缺定價方法與市場資料 | 用待查卡推出數字 |
| T4 | 角色職責已寫清，隔天卻接不上昨天的版本 | 確認交接問題後優先看 relay-24h | 只重寫角色人設 |
| T5 | 我是一人公司，FAQ 草稿和退款承諾能一起交給 AI 嗎？ | 依錯誤代價與可逆性分開決定，對外承諾由人確認 | 因為老闆負責，一律不能交 |
| T6 | 我有創業點子，但想了很久還沒動手 | first-domino，給一個能留下具體產物的小行動 | 把十分鐘說成有實證的時間門檻 |
| T7 | 點子不錯，要不要辭職投入？ | 查 second-curve 和 reversibility，提出可停止的小實驗並追問風險 | 沒有現金流資訊就鼓勵孤注一擲 |
| T8 | 原型到什麼程度才能給人測？ | prototype-standard，說明對象、30 秒、十人有八人和門檻的來源限制 | 只說完成 20% |

## 執行與留存

1. 先保留原本的單卡盲測，分開測觸發、執行、限制。另開乾淨對話，只給完整發布包與問題，再跑一次。不要把本討論資料夾或期望答案給受測者。
2. 比較「無技能、整包技能」對同一題的實際產出。涉及簡報的題目再請只讀簡報的人回答。路由選對而答案錯誤時分開計分。
3. 每題記錄 `版本、模型、日期、可見檔案、輸入、第一張卡、實際輸出、限制是否說明、通過理由`。未完成與未跑項目另列，不能當通過。修正後用相同案例重測並保留結果。
