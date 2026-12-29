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

## 八、抓到的貼文（抓完才填）

<待填>
