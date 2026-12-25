---
name: book-deck
description: 在這個 book repo 裡，使用者想把一本已整理的書做成投影片、要「一眼看懂整本書在幹嘛」、或說「幫 <書名> 做簡報/投影片/deck」時使用。從 books/<slug>/chapters/ 與 map.md 串成全書導讀投影片，存回 books/<slug>/deck/。不用於跨領域的地圖簡報，也不用於 chapters/ 還沒寫完的書。
---

# book-deck — 把一本書串成「看得懂」的投影片

能力卡是**給 agent 用**的；投影片是**給人看**的。兩者從同一本書產出，互不取代。

投影片不是摘要，是**導讀**。做完要通過這一題：

> **一個完全沒看過這本書的人，看完前五頁，能不能說出「這本書要我怎麼做」？**

答不出來就是沒做完，不管後面幾十頁做得多漂亮。

細節在兩份 reference，動手前先讀：

| 檔 | 內容 |
|---|---|
| `references/page-types.md` | **七種頁型的模板**——每一頁放什麼、骨架長怎樣、陷阱在哪 |
| `references/rules.md` | **判準**——內容、文字、顏色、版面、檢查 |

---

## 什麼時候跑

`books/<slug>/chapters/` 每一章都寫完、`map.md` 畫好之後。
chapters/ 還缺章就停下來說缺哪幾章，不要只用 notes/ 硬做。

## 資料來源（只准用這些，不准憑記憶補）

| 投影片要的東西 | 來源檔 |
|---|---|
| 核心思想、框架、主軸 | `books/<slug>/map.md` |
| **書的比喻系統**（第 2 頁要用） | `map.md` 的「書怎麼講話」一節 |
| **書自己講的流程**（第 3 頁要用） | `map.md` 的「書自己講的流程」一節 |
| 每章的問題與答案 | `books/<slug>/chapters/chNN.md` |
| 配色規則與色碼 | `books/<slug>/chapters/README.md` |
| 書沒說清楚的地方 | 每章最後一節 |
| 頁碼、引文 | `books/<slug>/notes/chapter-notes/` |
| **作者的原話、書自己的比喻與流程** | `books/<slug>/source/`（唯讀） |

中間兩列是 `add-book` 的 A1 階段讀書時就該記下來的。**如果 `map.md` 沒有這兩節，
回去補 `map.md`，不要在這裡臨時挖**——挖完不寫回去，下次還要再挖一次。

最後一列是這份 skill 最常被忘記的一條。**凡是宣稱「這是書的結構／書的講法」的，
都要回 `source/` 查證**，不能用自己整理過的 `chapters/` 當證據——
那是自己寫的，會變成自己的回音。

來源檔不存在就停下來說哪一份缺。
`archive/rejected/` 被淘汰的內容不要偷渡回投影片（CLAUDE.md 規則 2）。

---

## 一份導讀長什麼樣

| 位置 | 頁 | 這頁回答 | 模板 |
|---|---|---|---|
| 固定 | 1 封面 | 這是什麼書＋**顏色怎麼讀** | page-types 一 |
| 固定 | 2 核心句 | **為什麼**＋這本書的講法（比喻對照） | page-types 二 |
| 固定 | 3 **全書流程圖** | **怎麼做**　←　整份最重要的一頁 | page-types 三 |
| 固定 | 4 作者的框架 | **誰做**（分層） | page-types 四 |
| 固定 | 5 主軸 | **書怎麼排**（各 PART 怎麼接） | page-types 五 |
| 每個 PART | 隔頁 | 這個 PART 在蓋哪一層＋各章一句話 | — |
| 每一章 | **1–3 頁** | 數 `##` 大段決定，不是每章硬塞一頁 | page-types 六 |
| 固定 | 收尾 4 頁 | 貫穿線／核心句排開／書沒說清楚／怎麼用 | page-types 七 |

頁數 ＝ 5 ＋ Σ(1 ＋ 該 PART 的章頁數) ＋ 4。

### 順序的理由

**「怎麼做」要排在「書怎麼組織」前面。**
讀者先要的是「我該做什麼」，不是「這本書分幾個部分」。
分層、各 PART、章節句型這些是書的組織方式，對新讀者的價值排在後面。

**每章核心句排開那頁放收尾，不要放前面**——它回答的是「這本書怎麼講話」，
讀完所有章節回頭看才有感覺，當地圖反而是障礙。

---

## 產出步驟

1. **確認素材齊**：`chapters/ch*.md` 每章都在、`map.md` 在。缺就先講。
2. **先找全書流程圖的骨架**（`page-types.md` 三）。這一步沒做對，
   後面做得再漂亮也答不出開頭那一題。去 `source/` 找作者自己講的流程。
3. **抽各章骨架**：每章先數 `##` 大段決定它要幾頁，再逐段抽——
   「這章在解什麼」進 `.q`、核心句進 `.a`、其餘大段分到右欄和第二三頁。
   **不要先決定頁數再塞內容**，那會把長章壓扁。
4. **建 artifact**：呼叫 artifacts 的 `guide`（intent `slides`）取得 Slides type，
   `create_from_type`，標題用書名加「全書導讀」。
5. **第一送**：`project/deck.json` ＋ `project/deck.css` ＋ 封面，一次送出去，
   使用者才不會一直看空白。
6. **之後一個 PART 送一次**，送完立刻量一遍、看一遍，再往下。
7. **量，再看**（`rules.md` 五）。順序不能反：

   ```bash
   node .claude/skills/book-deck/scripts/fit.js books/<slug>/deck <所有頁 id>
   ```

   `auto_look.py` 的 `errors: []` **不代表版面沒問題**。先量再看。
8. **存回 repo**：整個 `project/` 複製到 `books/<slug>/deck/`，
   寫一份 `deck/README.md` 說明頁序與版型規則。
9. **更新索引**：書的 `README.md`、`map.md` 加上 `deck/` 的入口與頁數。

---

## 工具

| 腳本 | 做什麼 |
|---|---|
| `scripts/fit.js <deck目錄> <頁id...>` | 量每頁實際高度。**每次改完都要跑** |
| `scripts/who.js <deck目錄> <頁id>` | 某頁超高時，找出是哪個元素撐的 |
| `scripts/shot.js <deck目錄> <頁id> <png>` | 截圖給使用者看。改完一定重截 |

---

## 交付前的檢查清單

全部打勾才算做完。可以直接照著跑：

```bash
cd books/<slug>
D=deck; IDS=$(python3 -c "import json;print(' '.join(json.load(open('$D/deck.json'))['order']))")

node ../../.claude/skills/book-deck/scripts/fit.js $D $IDS   # 1 沒有頁超出 1080
grep -c '| 頁 | 檔案' $D/README.md                            # 2 deck/README 有頁序表
grep -c "deck/" README.md map.md                              # 3 書的入口都指得到
ls $D/slides | wc -l; python3 -c "import json;print(len(json.load(open('$D/deck.json'))['order']))"
                                                              # 4 檔案數＝order 長度
```

人工再確認四件：

| # | 檢查 | 不過怎麼辦 |
|---|---|---|
| 5 | 封面有顏色圖例 | 補上，讀者要在第 1 頁學會配色 |
| 6 | **每一章都掛得上第 3 頁的流程圖** | 掛不上代表流程切錯，回去重找 |
| 7 | 每章第一頁都有 `.q`（問題）＋ `.a`（答案） | 骨架是死的，不能有例外 |
| 8 | 插刪頁之後**全部頁碼重算** | `.pg` 是手寫的，不會自己跟著動 |

最後問一次開頭那一題：**沒看過這本書的人，看完前五頁說得出「這本書要我怎麼做」嗎？**

---

## 更新時機

- 補讀或重寫某幾章 → 只改那幾頁，其餘不動
- 配色規則改了 → 改 `deck.css` 的變數，不要逐頁改 inline style
- 插入或刪除頁 → `deck.json` 的 `order` 改完，**全部頁碼要重算**
- 組進新領域 → 最後一頁的能力卡數字要更新
