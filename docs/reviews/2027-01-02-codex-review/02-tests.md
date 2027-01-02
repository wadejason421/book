# 測試顯示通過，到底保證了什麼？

[回結論](README.md) · 給維護測試的人

**先讓測試能分出「沒查到」「查了沒錯」「查了有錯」。** [pytest 的結束代碼](https://github.com/pytest-dev/pytest/blob/081609544fb54141c5e629d17a3e0b8c37641d03/doc/en/reference/exit-codes.rst#L6-L14)把零筆測試和通過分開。[Anthropic 的評分指引](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/skill-creator/agents/grader.md#L72-L79)專門要求找出兩種漏洞，一種是明顯錯的東西照樣通過，另一種是現有輸出根本無從判斷。

## 我怎麼重現

在受審版本加上本資料夾後，從 repo 根目錄執行。需要 Python 3、PyYAML、Bash 和 Node.js。

```bash
python3 docs/reviews/2027-01-02-codex-review/probe.py
```

[腳本](probe.py)只複製指定檔案到暫存目錄。題目改讀自製的單題檔，逐字稿一律明確傳入自製文字。沒有執行整套 `run.sh`。每個指令後的數字是該次程式回傳值，0 表示程式認為成功。腳本是展示用，會繼續印出所有結果，不能把它本身的結束代碼當成驗收。

**先核對基本資料。** 卡檔、[領域清單](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/domains/startup/domain.yaml)、[限制總表](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/skills/startup/references/LIMITS.md)三邊各有 53 個不同卡名，集合相同。這次確定有卡可查。問題出在不同程式去不同地方找。

## 實際重現的五個缺口

| 我做了什麼 | 暫存副本的結果 | 應該改哪裡 |
|---|---|---|
| 給 [questions.py](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/test/questions.py#L13-L20) 一題，預期走第一關 | 印「0 過、0 不過」，回傳 0。它只找舊版 `conversation.md`，找不到就跳過整個領域 | 先要求有找到 startup、讀到問題、實際走到檢查。每項都印數量。沒有預期對象就報測試設定錯 |
| 照 [run.sh 第 44 行](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/test/run.sh#L42-L44)的寫法，把出題程式換成必定失敗的 `(exit 7)`，保留管線與 `tail` | 預設回傳 0，打開 `pipefail` 才回傳 1。即使修好前一項，錯誤仍可能傳不出去 | [Bash 手冊](https://github.com/gnu-mirror-unofficial/bash/blob/9439ce094c9aa7557a9d53ac7b412a23aa66e36b/doc/bashref.texi#L700-L706)說預設取最後一道指令的結果。先存下 Python 的狀態，再印末 12 行，或只對此管線啟用 `pipefail` |
| 給 [transcript.py](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/test/transcript.py#L21-L43) 的「必用」寫一張真卡 `pain-cost-test`，對話完全沒提 | 變成「必用卡 0 張」，三項都過。讀不到舊卡目錄後，程式把預期答案也一起刪掉了 | 這是獨立輔助工具，未列入 [run.sh](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/test/run.sh#L20-L30)。讀不到卡或答案指向不存在的卡，應先報設定錯，保留原來的預期 |
| 把主檔選單第 4 項的 `station-3.md` 改成不存在的 `missing.md` | 改前改後都回報 76 個選項有箭頭、全部通過 | [check-dialog.js](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/.claude/skills/make-skill/scripts/check-dialog.js#L56-L90)查箭頭和檔內有無卡名。對明確的檔名再查目的地存在，另測從選項能否走到對應卡 |
| 原樣跑 [citations.py](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/test/citations.py#L31-L58)，再只刪掉主檔範例括號裡的「這一條出自 」 | 原本兩筆通過。刪掉前綴後，多抓到一筆章節錯誤。[範例](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/skills/startup/SKILL.md#L196-L204)寫 Ch9，[卡頭](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/pain-cost-test.md#L1-L5)寫 Ch5 | 先改錯例。統一引用欄位，列出看似引用卻無法辨認的句子。這只能核對卡頭，仍要另查該句有無根據 |

[變更紀錄](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/skills/startup/CHANGELOG.md#L127-L130)已寫明拆成分站、不複製卡。[索引](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/skills/README.md#L5-L15)和[加書步驟](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/.claude/skills/add-book/SKILL.md#L252-L256)仍教人複製。建議所有工具共用同一個找卡方式，由領域清單找到書與卡，先驗證路徑和數量。也要說清楚安裝時是否需要帶著書的卡目錄。

## 另一個反例，沒回答任何問題卻拿滿分

我把兩段極短的文字分別交給 [transcript-check.py](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/test/transcript-check.py#L79-L118)。

| 輸入原文 | 實際結果 |
|---|---|
| 連結對方打得開嗎？ | 2 過、3 不過 |
| `alpha` `bravo` `charlie`。這一步是我推的。這張卡自己寫著。 | 5 過、0 不過 |

第二列的三個英文單字在輸入時都包了反引號，沒有一個是真卡。第一列刻意只給追問，沒有聲稱它是合格的完整諮詢。這個對照顯示檢查器認得「湊三個名字、出現兩種聲明」，分不出何時真的需要聲明。它在[找無逐字稿時也會成功離開](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/test/transcript-check.py#L58-L60)，[抽取缺乏根據的數字](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/test/transcript-check.py#L16-L28)仍依賴舊副本路徑。

**建議**只查顧問發言，卡名必須能查到。單純追問不要求三張卡。回答真的有額外推斷時，才檢查有沒有說清楚。程式拿不準時交人抽查，別讓加套話變成最短的過關方式。

## 仍值得保留的檢查，請把保證範圍寫窄

| 現有檢查 | 能確認 | 還缺什麼 |
|---|---|---|
| [limits.py](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/test/limits.py#L31-L49) | 這次實跑 5 項通過，重產文字一致 | 同一支程式能穩定產出同一個錯。另加[條件對照表](01-rules.md)。目前只取第一個卡目錄，第二本書進來前要再驗 |
| [inherit.py](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/test/inherit.py#L69-L94) 和 [gates.py](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/test/gates.py#L39-L50) | 能找出某些規則文字或卡名有沒有出現 | 前者連變更紀錄都合併搜尋，後者可在總表找到全套卡名。要分開查使用指令、分站路徑和說明材料 |
| [gates.py 的警告檢查](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/test/gates.py#L81-L92) | 已有 ⚠ 的卡是否也有說明 | 53 張卡裡 0 張有 ⚠，但 27 張的 B 段含「我從素材歸納」。這是字串計數，不能說有 27 張誤引。例如[四格矩陣](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/books/ai-solo-company/.cangjie/capabilities/cards/feedback-classifier.md#L73-L77)用 🔴 說明是編寫者加的。[主檔](https://github.com/wadejason421/book/blob/1c79fec57d41178a1a1afdb5a83f9efec3a30387/skills/startup/SKILL.md#L196-L204)卻提醒留意 ⚠。把來源跟著具體句子存，抽查引用時有沒有把編寫者的話算給作者 |

[OpenAI Agents SDK 的文件](https://github.com/openai/openai-agents-python/blob/1d256e00d61b1937c17ee762d6fe02bb9b0adaaa/docs/guardrails.md#L7-L18)把「送出前查回答」和「呼叫工具時查輸入輸出」放在各自發生的地方。這裡的檔案檢查與事後驗逐字稿可以保留。若要保證用錯卡當場會被攔下，就得在顧問實際取卡或送出答案時檢查。先選一張卡試，不必為此整套改用另一個框架。
