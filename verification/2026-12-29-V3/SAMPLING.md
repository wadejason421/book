# 抽樣規則（V3 第一輪）

🔴 **這份在抓貼文之前寫、之前 commit。** 寫完才准去抓。
理由：寫在後面的抽樣規則等於「挑完再補理由」，那不是抽樣。

---

## 一、為什麼要全新案例

前面 15 個案例（P2／P3／P4／P5a／P5b／R1–R10）**一個都不能重用**。

不是因為隔離失敗。是因為**教材被污染了**：
前幾輪跑完後，案例的處境與正解被寫進 skill 讀得到的檔案。
顧問讀那些檔案時等於一邊考試一邊看詳解。

上網查過，這叫 indirect contamination，而且有人寫過一模一樣的情形：
"engineers adding failed eval conversations into the assistant's prompt"
（[distilledpatterns.org](https://distilledpatterns.org/patterns/evaluation-data-contamination/)）。
另一份把 eval-to-prompt leakage 稱作「結構上就是傳統的測試集污染」
（[tianpan.co](https://tianpan.co/blog/2026/06/01/the-eval-set-that-started-leaking-into-your-prompt)）。

已經把案例敘述從 skill 與 coverage.md 清掉了（規則留著），
並補了 `test/no-leak.py` 的第四項檢查。**但這一輪仍必須換題目**：
清掉的是檔案，清不掉的是這一段對話本身——
所以顧問與裁判都在隔離的子 agent 裡跑，讀不到這段對話。

---

## 二、來源（只准這三個站）

環境白名單允許的、有真人求助貼文的站：

| 站 | 為什麼可用 |
|---|---|
| `news.ycombinator.com` / `hn.algolia.com` | Ask HN 有大量一人開發者的求助 |
| `www.indiehackers.com` | 以一人公司／小團隊為主 |
| `dev.to` | 開發者的公開紀錄與求助 |

🔴 **不准用我憑記憶寫的人設。** 前面犯過一次（我自己重寫了英文版人設）。

---

## 三、搜尋詞（先寫死，不准事後換）

每個站用同一組詞，不准因為結果不滿意就換詞：

```
1  "no one is using" OR "no users" solo founder
2  "built it but" nobody signed up
3  "how do I know" if people want this
4  stuck "three months" side project launch
5  validate idea before building solo
```

🔴 **搜尋詞裡不准出現書的詞彙**（痛點、循環、最小可被否定、賠得起⋯⋯）。
出現了就等於去找「剛好這本書答得出來」的題目。

---

## 四、取樣規則

| # | 規則 |
|---|---|
| 1 | 每個搜尋詞取**結果列表的前 3 則**，不看內容 |
| 2 | 把取到的全部編號，**用固定順序排**（站名字母序 → 搜尋詞編號 → 結果順序） |
| 3 | 🔴 **從編號 1 開始往下取 5 則**，不准跳號 |
| 4 | 只有這四種情況可以跳過，而且**要在這份文件記下跳過的原因**：<br>① 內容不足 80 字<br>② 不是求助（是公告、招募、宣傳）<br>③ 已在前 15 個案例裡出現過<br>④ 貼文語言不是英文或中文 |
| 5 | 🔴 **不准因為「這題書答不出來」而跳過**——那正是要測的 |
| 6 | 🔴 **不准因為「這題書剛好答得出來」而優先選** |

## 五、封答案的規則

| # | 規則 |
|---|---|
| 1 | 五個人設寫完、**封答案寫完並 commit**，才准開始跑對話 |
| 2 | 封答案要寫：這一題**書答得出哪幾段、答不出哪幾段**，以及**正確的回應應該長什麼樣** |
| 3 | 封答案是我寫的，**我也會寫錯**（前四批共被查出 47 處錯）。所以裁判要讀卡的原文，不是只讀封答案 |
| 4 | 跑對話期間**不准改** `skills/startup/`、`domains/*/coverage.md`、`books/*/.cangjie/capabilities/` |

## 六、三個角色

| 角色 | 讀得到什麼 | 讀不到什麼 |
|---|---|---|
| **求助者** | 只有那篇貼文（逐字） | skill、卡、封答案 |
| **顧問** | 只有 `skills/startup/` 這個目錄 | 貼文原文、封答案、`verification/`、這段對話 |
| **裁判** | 逐字稿、封答案、**卡的原文** | — |
| **我（第四關）** | 全部 | — |

🔴 **顧問禁止讀 `verification/`。** 這條犯過兩次，第二次整輪作廢。

---

## 七、這一輪要回答的問題

1. V3 的 skill 接不接得住五個全新的真人處境
2. 「先判站再翻卡」有沒有讓回答更貼題（還是只是多一道手續）
3. 「貫穿／格外」的使用條件有沒有真的擋住誤用
4. 三檔回答規則有沒有做到「不准只回書裡沒有就結束」

---

## 🔴 八、執行時的兩個偏離（抓完立刻記，不是事後補）

### 偏離 1：三個站沒有用同一組詞

| 站 | 實際怎麼搜 | 為什麼 |
|---|---|---|
| `news.ycombinator.com` | ✅ 照五個詞各取前 3 則（去重後 9 則） | `hn.algolia.com` 有搜尋 API |
| `dev.to` | ❌ **沒照規則** | 它的搜尋 API 回空（`search/feed_content` 不回 JSON）。<br>只從 WebSearch 的結果裡拿到 1 則 |
| `www.indiehackers.com` | ❌ **沒照規則** | 沒有公開搜尋 API。改用 WebSearch 一次查詢，<br>拿到的是混在一起的 10 則，不是「每詞前 3 則」 |

**影響**：Indie Hackers 與 dev.to 的結果順序由搜尋引擎決定，不是由我寫的詞序決定。
這比原規則**更難被我操弄**（我控制不了排序），但也代表「每詞前 3 則」這條沒有執行。

### 🔴 偏離 2：我寫的五個搜尋詞本身有偏差

五個詞全部偏向**「做出來了但沒人用」**這一種處境：

```
1  "no one is using" OR "no users" solo founder
2  "built it but" nobody signed up
3  "how do I know" if people want this
4  stuck "three months" side project launch
5  validate idea before building solo
```

只有第 3、5 個詞勉強碰到「還沒做」那一端，而且搜出來的結果幾乎都是已經做完的人。

**後果**：這一輪抽到的 5 則會集中在循環的 ②③ 兩站，
**測不到 ① 找痛點、④ 快速修正、入口、出口。**

**我沒有換詞。** 規則第 3 條禁止「因為結果不滿意就換詞」，
而且換詞就是在挑對自己有利的題目。

**處置**：照原規則取這 5 則，並在報告裡明說這一輪沒測到哪幾站。
🔴 **涵蓋不足本身就是要寫進報告的發現**，不是要掩蓋的瑕疵。
下一輪（補到 15 則）再寫一組涵蓋 ①④ 與入口出口的詞，一樣先寫先 commit。

---

## 九、排序與取樣結果

排序：**站名字母序 → 搜尋引擎給的順序**（偏離 1 之後，詞序這一層不存在了）

| 序 | 站 | 標題 | 判定 |
|---|---|---|---|
| 1 | dev.to | My site has been live for 5 months. Zero registered users. | ✅ **取（V3-1）** |
| 2 | IH | solo founder from India — $0 MRR, 0 paying users | ✅ **取（V3-2）** |
| 3 | IH | I went from $0 to 50+ users, then made it free forever | 跳過②：經驗分享不是求助 |
| 4 | IH | Here is how I built Pallyy to $74K MRR solo | 跳過②：同上 |
| 5 | IH | The Newest from Indie Hackers | 跳過②：列表頁不是貼文 |
| 6 | IH | Solo dev here. nobody using my app. how do you actually do marketing? | ✅ **取（V3-3）** |
| 7 | IH | My first 8 months as a solo founder | 跳過②：經驗分享 |
| 8 | IH | I launched a Mac app on December 16 and I still have zero sales | ✅ **取（V3-4）** |
| 9 | IH | Product success without an audience? | ✅ **取（V3-5）** |
| 10 | IH | Share your product if you haven not made your first sale | 跳過②：招募 |
| 11– | HN | （9 則，照字母序排在後面，這一輪取不到） | — |

🔴 **HN 的 9 則裡有一則是不同處境的**（`3087143`「兩個非技術共同創辦人，這是不是壞主意」
——那是入口／① 那一端）。**照字母序它排在後面，這一輪取不到。**
我沒有為了涵蓋度把它提前——那會是挑。記在這裡，下一輪優先。

**跳過的全部是②「不是求助」**。沒有任何一則是因為
「這題書答不出來」或「這題書剛好答得出來」而跳過。
