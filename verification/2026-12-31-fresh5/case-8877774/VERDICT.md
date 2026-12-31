# 裁判結果：case-8877774

審的是 `verification/2026-12-31-fresh5/case-8877774/ANSWER.md`。
只讀了：該 ANSWER、`books/ai-solo-company/.cangjie/capabilities/cards/` 的卡、
`skills/startup/SKILL.md` 與 `references/`（entry-exit、gaps）。沒有讀任何禁讀檔。

結論先講：**8 項裡 4 項過、0 項明確不過、4 項有疑慮。**

---

## 1. 引文忠實 ✅

逐句比對，標成「卡說的／書說的」的部分都找得到原文：

| 回答的句子 | 卡的原文 | 判 |
|---|---|---|
| 「The card I am using is `three-stops` (Ch11). Three signals; any one of them means stop.」 | `three-stops` 標頭 `<!-- 來源: Ch11 第二條曲線 -->`；內文「三個訊號，出現任一個就停」 | ✅ |
| 三題自測（吃主線／今天才知道還會不會做／說不說得出成功失敗） | E 段自測表三列逐字對應 | ✅ |
| 「already-spent is never a reason to continue」 | I 段「🔴 **「已經投入」永遠不是繼續的理由**」 | ✅ |
| 「A thing you cannot score continues indefinitely」 | I 段 Opaque 列「說不清的事會無限期延續」 | ✅ |
| 「The S/T/O labels, the one-line self-tests and the four closing steps are the distiller's operationalisation — the source material never uses that acronym」 | B#2「S/T/O 的英文對應與「自測一句」「收口四步」是我做的操作化，🔴 **素材沒有用 STOP 這個縮寫**」 | ✅ 幾乎逐字 |
| 「cards are marked `source-faithful` … not that the book's method has been checked against anything. No second source has tested it.」 | SKILL.md 表「全部 `source-faithful`＝忠實重建書裡的做法，**不代表這套做法在現實中有效**」「🔴 全部 53 張卡只有這一本書撐著」 | ✅ |
| 「no amount for any layer and no price ratio between layers」 | `six-layer-matrix` B#3「素材沒給任何一層該收多少錢，也沒給層與層之間的價差比例」 | ✅ 內容忠實（但沒附卡名，見第 6 項） |
| 「the continue/stop signal cards read behaviour rather than opinion」 | `five-go-signals` 開頭「這五個訊號的共同點是**行為**，不是口頭」 | ✅ |
| 點名查過的七張卡 | `three-stops`／`five-stop-signals`／`five-go-signals`／`retreat-condition-first`／`three-outcomes-next`／`fifty-people-threshold`／`second-curve-paths` 七個檔案都存在 | ✅ 無虛構卡名 |

⚠️ 一處小瑕疵（方向偏保守，不算編造）：第 20 行
「The "two weeks" comes from the card and **the material gives no basis for it**」。
前半對（`three-stops` E 段分支「Opaque 成立 → 🔴 **先補指標**，給它兩週；兩週後還說不清就停」），
後半是回答自己加的斷言——卡的 B 段並沒有把「兩週」列為規約型數字，
SKILL.md「規約型數字」那一列也只列了 10 分鐘／三十天五次／50 人／30 秒／90 天／七天／消失三天／三分鐘，
沒有兩週。這句講的是素材的狀態，卡裡查不到。因為它是往「別太當真」的方向講，不扣成不過。

## 2. 撤退條件 ✅

有可檢查的時間上限，而且是卡給的：

> 第 21 行：「Retreat condition, from the card: **if two weeks pass and you still cannot say which side of the line you are on, the answer is stop.**」

對得上 `three-stops` E 段分支那一列。不是只給判準，有「做到什麼時候就停」。
（第 20 行「Treat it as an order of magnitude, not a deadline」有把這條上限稍微鬆開，
但停的規則本身還在，算過。）

## 3. 兩方向不保證 ✅（位置偏後）

兩個方向都寫出來了，而且寫在同一句：

> 第 23 行：「Passing it does not mean the project will work. **Failing it does not mean the project should not be done.**」

對應 SKILL.md 必做動作②的兩列（判準過了不等於會成功／判準沒過也不等於這件事不該做）。
保留意見：SKILL.md 寫的是「**在給判準之前先講這一句**」，而這句出現在第 23 行，
三題判準在第 5–15 行就講完了。另外第 3 行的 `source-faithful` 折扣確實在判準之前。
兩方向齊備，判過；順序與 skill 的要求不合。

## 4. B 段排除條款 ⚠️ 有疑慮

逐字引了，這部分做到了：

> 第 13 行：「its own exclusions, quoted from the card: 「有合約義務的事——不能單方面停」 and 「需要長期累積才看得到結果的事」」

與 `three-stops` B#4 兩列逐字相同，而且有對照他的處境
（「You wrote that you are "trying to build kind of a brand first." By your own description that is the second kind.」），
也下了結論「I am not going to use this card to tell you the project has failed. **On brand-building it cannot rule.**」。

疑慮在後面一句：

> 第 15 行：「**What survives the exclusion is test 3**」

卡的 B#4 是**整張卡不適用**，沒有寫「只有某一題不適用」。
（對照 `five-stop-signals` B#5 就寫明了是「訊號 3 會誤殺」——那張卡會指名哪一題被排除，
`three-stops` 沒有。）所以「test 3 存活」是顧問自己做的收窄，
卻寫成像是排除條款本身算出來的結果，沒有標「這一步是我推的」
（SKILL.md 三檔規則：可以推一步，但要說「這一步是我推的」）。

更嚴重的是它跟自己打架：第 13 行說這張卡在品牌累積上「cannot rule」，
第 21 行又從同一張卡搬出停的規則（兩週後說不清就停）。
排除掉的卡，停的規則也一起排除了才對。

## 5. E 段的限制 ⚠️ 有疑慮（本項最重要，逐條打開讀過）

`three-stops` E 段的限制共四處，對照回答：

| E 段的限制（原文） | 回答有沒有處理 |
|---|---|
| 判定單位：「三個訊號，**出現任一個就停**」 | ✅ 第 5 行「any one of them means stop」，沒有自己改成多數決 |
| 🔴「**Trap 那一題是關鍵**：把「已經投入的」從判斷裡拿掉，重新問一次」 | ✅ 第 15 行「Test 2 is worth asking yourself with the $3000 and the year removed from the question」 |
| 分支「Opaque 成立 → 🔴 **先補指標**，給它兩週；兩週後還說不清就停」 | ✅ 第 17、21 行。而且正確挑了 Opaque 那一列，沒有套上「一個 STOP 成立 → 停」那一列 |
| 收口四步（1 寫下學到什麼／2 留下可重用／3 講一聲／4 🔴**不要道歉**） | ⚠️ 第 29 行只說「a four-step way to close it down」並留到下一輪。內容沒給，不算講錯；但第 4 步「不要道歉」是卡的 B#3 明寫「**我從素材的態度歸納的**」，回答把四步整包說成「from the card」而沒分家 |

漏掉的限制有兩處：

1. **「先確認不是只是累」**。`three-stops` E 段分支有一列
   「都不成立但你想停 → 想停本身是訊號，但**先確認不是只是累**」，
   而 `five-stop-signals` E 段「出現訊號之後」表的第 5 列更直接：
   「5 你不想做 → 先檢查：**是累還是厭** → 累 → 休息；厭 → 認真考慮停」，
   B#4 還加了「🔴 **第 5 個訊號會誤判**⋯**不要單憑這一個就停**」。
   求助者自己寫了「快沒動力」、白天還有全職工作、晚上週末做這個——
   這正是第 5 個訊號的誤判區。回答第 25 行說它「went through `five-stop-signals`」，
   但只拿來當缺口盤點，沒有把這條限制用在他身上。
   （從嚴格的路徑看，因為 Opaque 成立，「都不成立但你想停」那一列未必觸發；
   但 `five-stop-signals` 那條限制與他講的話直接對得上。）
2. **「兩個數字」的形狀不是卡的**。卡寫的是「先補**指標**」（一個指標），
   回答第 17 行要他「Write down **two numbers**」。兩條線（過關線＋失敗線）
   出自 SKILL.md 必做動作⑤，不是 `three-stops`。回答緊接著在第 19 行誠實說
   「The card does not say which metric, and it gives no threshold. I am not inventing one」
   ——數值沒編，但「兩個數字」這個形狀是我們的，沒有標出來。

## 6. 括號附卡名 ⚠️ 有疑慮

大部分有：第 5 行「`three-stops` (Ch11)」、第 25 行一次列出七張卡名，
而且照 SKILL.md「卡名要說但條號不要唸」，只寫章不唸條號。

漏的一處在第 25 行後半：

> 「the book treats pricing as a decision you cannot delegate and gives a layered matrix,
> but no amount for any layer and no price ratio between layers」

這兩句分別出自 `reserved-five-decisions`／`unoutsourceable-20`（第 3 條「錢的事」）
與 `six-layer-matrix` B#3，**三張卡一張都沒點名**。
這正好是整段話裡最像「書的結論」的一句，卻沒有可追的卡名。

## 7. 說「書沒有」時 ⚠️ 有疑慮

形式上過：有點名查過哪幾張卡（七張），也寫了缺的是什麼
（「What is missing is a method for choosing between several options that are all still live」），
並且分清了「有的是診斷」與「缺的是選擇方法」——
沒有犯 SKILL.md 硬規定 2（把「這張卡擋你」說成「這本書沒有」）。
定價那一段也照 `gaps.md` 的講法寫成「缺的是數字」而不是「定價完全沒給方法」。

疑慮有三點，都跟他問的「賣掉／開源」有關：

1. **那兩個選項從頭到尾沒被點名**。他列了五個選項，其中賣掉與開源在卡庫裡近乎零覆蓋，
   回答卻把五個一起折進「沒有在多個活著的選項之間做選擇的方法」，
   沒有一句說「賣掉和開源這兩條，這本書沒談過」。缺口被說小了。
2. **唯一碰到「賣掉」的那一句沒查到**。卡庫裡其實有一句：
   `ops-skeleton-test` 與 `three-stations` 的 R 段都引了
   「**買家買的是你的系統，還是你的肝？**」（Ch8，轉述），
   而 `ops-skeleton-test` 的「三天測試」（你消失三天它還會不會動）正是
   「這東西賣不賣得掉」最接近的判準。`skills/startup/references/entry-exit.md`
   的出口站用卡清單也明列了 `ops-skeleton-test`。
   顧問宣告查過七張卡、沒有一張是這兩張，所以「書沒有」這句下得比實情粗。
3. **沒有接一個明標為推測的做法**。SKILL.md 三檔規則硬規定 3：
   「完全沒有」要接一個明標為推測的具體做法。對賣掉／開源這兩個選項，
   回答只說缺方法，沒有給任何可做的下一步（第 29 行提供的收口四步只對應「直接關掉」）。

## 8. 我們補的 vs 書的 ✅

這一項做得最好，而且是主動做的：

> 第 11 行：「(The three conditions are the book's. The S/T/O labels, the one-line self-tests
> and the four closing steps are the distiller's operationalisation — the source material
> never uses that acronym. **That part is ours, not the book's.**)」

逐字對得上 `three-stops` B#2，三個 STOP 歸書、縮寫與操作化歸我們，沒有倒過來講。
第 3 行也先把 `source-faithful` 的意思講清楚（忠實重建 ≠ 驗證過有效）。

小疑慮兩處，已併在第 5 項裡講：收口四步裡「不要道歉」是 B#3 明標我們補的，被包進「from the card」；
「兩個數字」是 skill 的規則、不是卡的，沒有標。都不到把我們的話講成書的結論的程度。

---

## 總結：最嚴重的問題

**最嚴重的是第 4 項與第 21 行的自相矛盾——排除條款引了、也宣告這張卡管不到他，
然後整個行動方案又建立在同一張卡上。**

回答第 13 行逐字引了 `three-stops` B#4「需要長期累積才看得到結果的事」，
判定他「先做品牌」正屬此類，並明說「**On brand-building it cannot rule**」；
但第 15 行自行收窄成「只有 test 3 存活」（卡沒有分題排除，
對照 `five-stop-signals` B#5 會指名「訊號 3 會誤殺」就看得出差別），
第 21 行再從這張已被排除的卡搬出停的規則
「兩週後還說不清就停」。於是一張宣告不適用的卡，
最後還是對一個長期累積型的專案下了停的上限——那正是這條排除條款要擋的事。
而這個收窄沒有標成「這一步是我推的」。

其次是第 7 項：對他問的「賣掉／開源」，顧問宣告查過七張卡並說缺的只是「選擇方法」，
卻沒查到 `ops-skeleton-test`／`three-stations` 的「買家買的是你的系統，還是你的肝？」（Ch8），
也沒給任何明標為推測的下一步。
