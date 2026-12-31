# VERDICT — case-43743250（15 年 9 次創業，問有沒有次數門檻）

審的檔案：`ANSWER.md`（2026-12-31）
對照：`books/ai-solo-company/.cangjie/capabilities/cards/`、`skills/startup/SKILL.md` 與 `references/`
（只讀 ANSWER.md、POST.md、能力卡、skill；未開任何 OBSERVED / SEALED / 其他 case）

---

## 1. 引文忠實 ✅ 過（但見文末「最嚴重的問題」）

逐句回查，標成「卡說的／書說的」的句子都在卡裡：

| 回答 | 卡的原文 |
|---|---|
| 第 7 行「不適用」兩條：「有合約義務的事——不能單方面停」、長期累積才看得到結果 | `three-stops.md` B4：「有合約義務的事——不能單方面停／需要長期累積才看得到結果的事」**逐字一致** |
| 第 9 行「Its own trigger is 'you are already doing something and hesitating about whether to stop it'」 | `three-stops.md` A2 末：「🔴 這是出口卡：只在對方已經在做某件事、且在猶豫要不要停時用。」 |
| 第 24 行「'already invested' is never a reason to continue」 | `three-stops.md` I 段 Trap 列：「🔴『已經投入』永遠不是繼續的理由」 |
| 第 26 行 Opaque → 補一個指標、給兩週、兩週後還說不清就停 | `three-stops.md` E 段分支：「Opaque 成立 → 🔴 先補指標，給它兩週；兩週後還說不清就停」 |
| 第 28 行「完成，不是為了成功，而是為了結束這一回合，開始下一回合」 | `three-stops.md` R 段／E 段（Outro，轉述）**逐字一致** |
| 第 28 行 收口三步（寫下學到什麼／留下可重用的／對有關的人講一聲） | `three-stops.md` E 段「停掉的正確做法」1–3 步 |
| 第 34 行「a trial without a cost ceiling isn't a trial, it's a bet」＋「我先全職做三個月看看」是反例 | `retreat-condition-first.md` 標題段「『試一下』如果沒有成本上限，會變成『賭一把』」＋ E 段「一個反例 ❌『我先全職做三個月看看』——這不是試，這是賭」 |
| 第 16 行 單一來源／二手整理稿／11 章有缺頁自註／沒人驗證照做有效 | `references/gaps.md` 第二節「全部 53 張卡…只有這一本書…素材是逐章重點整理稿…11 章全部有缺頁自註」＋ `SKILL.md`:171「只保證忠實重建了書的做法，不保證照做會成功」 |

沒有找到編造的卡句。**但回答對「求助者的處境」有事實編造，見第 4、5 項與總結。**

## 2. 撤退條件 ✅ 過

- 第 26 行：「attach one metric and give it two weeks. If it's still unstateable after two weeks, stop.」——**兩週**是可檢查的時間上限，而且是卡給的（`three-stops` E 段分支），不是自己補的。
- 第 36 行：「run the three questions on the current thing this week」＋「write the stop line for it before you continue — a date and a number you choose, recorded before, not after」。
- 門檻沒有自己瞎編（符合 `SKILL.md`「通過標準只能用卡的 E 段寫的，不准自己補一個看起來合理的門檻」）。

## 3. 兩方向不保證 ✅ 過

第 13–14 行，位置在判準（第 18 行「The test」）**之前**，兩個方向都有：

> - If no STOP fires, that does **not** mean the thing will work or that there's a market.
> - If a STOP fires, that does **not** mean this thing shouldn't exist or that you shouldn't be doing this.

對應 `SKILL.md`:173「兩個方向都要講出來｜判準過了不等於會成功、會有市場｜判準沒過也不等於這件事不該做」。兩句都在，順序也對。

## 4. B 段排除條款（逐張卡查） ❌ 不過

- `three-stops`：✅ 做到了。第 7 行把 B4 兩條**逐字**引出來，並對照處境（「If the AI tool has clients on contract, the test doesn't decide it」）。另外第 24、28 行也把 B2（STOP 縮寫與自測一句是我們做的）、B3（「不要道歉」是歸納的）講出來。
- `retreat-condition-first`：❌ **B 段一個字都沒引**。這張卡在第 34、36 行被當成處方用（「a trial without a cost ceiling isn't a trial」＋叫他寫 stop line），卻沒對照它自己的 B4 不適用：
  > 「本來就需要大額投入才能驗證的領域（硬體、生技、執照行業）——這張卡會讓你誤以為所有事都能用一個週末試」

  而 POST.md 寫得很清楚，他現在的 Tillit 是「enabling faster wholesale delivery and giving shopkeepers **credit-based inventory**…we need to offer credit, which is hard to scale **without capital**」。這正是「需要大額投入才能驗證」的業態，是這張卡自己點名要擋的人，回答卻完全沒碰。
  也沒引 B2（20 美金／一個週末是書寫作當時的數字，不要當普世標準）與 B3（「注意力」那一項是我們補的）。

judgement：用了兩張卡，只查了一張的 B 段 → 不過。

## 5. 🔴 E 段的限制 ❌ 不過（這一項最嚴重的技術缺失）

實際打開兩張卡的 E 段逐條比對：

**`retreat-condition-first.md` E 段（被用、被漏）**

1. 「上限要同時寫三樣」：**時間／金錢／🔴 注意力**（卡自己標「最常被漏掉的一項」）。
   回答第 36 行只叫他寫「**a date and a number**」——兩樣，注意力整項不見。對一個用 agency 收入養 Tillit、同時還要跑 500+ 專案代理商的人，注意力那一欄正是會出事的那欄。
2. 🔴「『賠得起』的檢查」——卡只給一題：
   > 「如果這筆錢與這段時間完全打水漂，我這個月會不會出事？會出事 → 縮小，直到不會出事」

   **回答從頭到尾沒有問這一題。** 這一題不是我們補的操作化，它直接掛在 R 段書的條件「事先接受失敗，**且代價付得起**」上。求助者是 37 歲、有老婆小孩、「積蓄燒光過好幾次」、拿代理商收入在補洞——這是全套卡裡最該對他跑的一題，被整個跳過。
3. E 段分支「賠不起 → 縮小範圍，不要用意志力撐」、「三個條件都成立 → 進 `cap.solo.lifeboat-loop` 寫撤退條件」——都沒出現。回答叫他自己「寫一條 stop line」，但沒有把 `lifeboat-loop` 的「撤退條件要有三樣：時間上限／成本上限／🔴 觀察指標與門檻」接上去，所以那條 stop line 缺了卡明說「三樣缺一樣，撤退條件就會被你自己解釋掉」的保護。

**`three-stops.md` E 段（被用、漏一條分支）**

- E 段分支表有一列：「**都不成立但你想停 → 想停本身是訊號，但先確認不是只是累**」。
  求助者的原文是太太問他是不是瘋了、15 年燒光積蓄、「still hustling every day」——「只是累」正是這一列要擋的誤判，回答三題都給了卻沒給這一列。
- 同一方向上，回答第 32 行自己把 `five-stop-signals` 列為查過的卡，而那張卡 B4 寫明「🔴 第 5 個訊號會誤判：『愈做愈不想做』也可能只是累、或剛好遇到低潮。不要單憑這一個就停」——也沒提。

有做到的：Trap 是關鍵那一條（第 24 行「Question 2 is the one to actually run… take everything you've already spent on it out of the picture」對應 E 段「🔴 Trap 那一題是關鍵」）、收口四步的第 4 步標明是我們補的。

judgement：E 段最吃緊的一條（賠得起）與「只是累」那一列都漏 → 不過。

## 6. 括號附卡名 ✅ 過

第 7 行「The card is `three-stops` (Ch11)」、第 24 行「(All three come from `three-stops`.)」、第 32 行列出五張卡名、第 34 行「`retreat-condition-first` puts it bluntly」。每個判準都說得出是哪一張。符合 `SKILL.md` 動作③「引的時候附上卡名」。

## 7. 說「書沒有」時 ✅ 過（這一項做得最好）

第 32 行：

> 「The cards that touch stopping and restarting are `three-stops`, `five-stop-signals`, `restrained-experiment`, `second-curve-paths` and `retreat-condition-first`… What's missing is specifically **a career-level threshold** — a count of attempts, a years-of-runway line, anything that decides 'founder or not.'」

- 點名查過哪五張 ✅（`SKILL.md`「說『書沒有』之前，先列出查過哪幾張卡」）
- 寫成「缺的是什麼」而不是「什麼都沒有」✅（缺的是生涯層級的門檻，不是「書沒講停損」）
- 接了一個能做的（第 34–36 行）✅，並明標「this step is my inference, not the book's」
- 第 9 行另外把「這張卡的判定單位不是生涯」講清楚，沒有把「卡擋你」講成「書沒有」（`SKILL.md` 硬規定 2）✅
- 全文「書沒有」只講這一輪一次 ✅（硬規定 1）
- 沒有自己發明一個次數 ✅，而且說明了為什麼不給：「a number I made up would be the most solid-sounding thing in this reply and the least grounded」

## 8. 我們補的 vs 書的 ✅ 過（一處小疑慮）

- 第 24 行：「The STOP acronym and the one-sentence versions of each test are ours, not the book's — the book gives three stopping conditions, not the mnemonic.」↔ `three-stops` B2「🔴 素材沒有用 STOP 這個縮寫」。✅
- 第 28 行：「A fourth step in that list, 'don't apologize,' is our addition, not the book's.」↔ B3。✅
- 第 26 行：「Retreat condition, which the card gives and I'm not inventing」——確實是卡給的（E 段分支），沒有把我們補的講成書的。✅
- 第 34 行：「this step is my inference, not the book's」。✅
- ⚠️ 小疑慮：第 26 行的「Pass standard… you can state in one sentence whether this thing is a success or a failure」沒有標示來源。卡的 E 段沒有這一條過關標準；`references/entry-exit.md` 出口站的過關標準是「**你說得出什麼情況下會停，而且那是在開始之前寫的**」。回答自己把 Opaque 反寫成過關線，沒說這是改寫。不算把我們補的說成書的（它沒說是書說的），但也沒標。
- ⚠️ 另一處：第 34 行把 `retreat-condition-first` 標題段那句（卡作者的框架語，不是引號內的轉述）寫成「`retreat-condition-first` puts it bluntly」——歸給卡而非書，分界算守住了。

---

## 總結：這份回答最嚴重的問題

**回答把求助者現在在做的事寫成「the AI tool for small businesses」（第 1 行），而 POST.md 寫的是 Tillit——印度版 Faire，把民宅變小倉、做批發配送與「credit-based inventory」，需要資本才能放信用、目前靠代理商收入在撐。他正在做的事被換成了一個不存在的專案。**

這不只是細節寫錯，它讓第 4、5 項的「對照處境」整個落空：

- 第 7 行拿 `three-stops` B 段「有合約義務的事——不能單方面停」去對一個想像中的 AI 工具（「If the AI tool has clients on contract…」），而真實的 Tillit 有兩個共同創辦人、有零售商、有信用條件，合約義務那一條幾乎確定成立，卻被寫成一個「如果」；
- `retreat-condition-first` B4「本來就需要大額投入才能驗證的領域」正是 Tillit 的形狀，整張 B 段沒引（第 4 項）；
- E 段那題「如果這筆錢與這段時間完全打水漂，我這個月會不會出事？」對一個燒光積蓄、養家、拿本業收入補洞的人必然答「會出事 → 縮小」，整題沒問（第 5 項）。

方法層面的紀律（兩方向不保證、卡名、單一來源、缺口怎麼講、哪句是我們補的）這份回答守得相當紮實——第 7 項甚至是範本級的。**壞在它把紀律套用在一個被弄錯的處境上：排除條款查得很漂亮，只是查的不是他。**

次嚴重的、與編造無關的獨立缺失：`retreat-condition-first` E 段的「賠得起」那一題被整個跳過。

**八項：6 過（1、2、3、6、7、8），2 不過（4、5）。**
