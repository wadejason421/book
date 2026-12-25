# 全書骨架：《AI 時代的一人公司經營學》

**這份給你看的。** 一張圖看完這本書在講什麼，再往下看細節。

---

## 顏色怎麼看

下面每張圖都用同一套。**底色說「這塊歸誰管」，框線說「要不要往下走」**。

### 底色：只有三個，橘 → 藍 → 紫

| 底色 | 誰 | 出錯誰承擔 |
|---|---|---|
| 🟧 **橘** | **人的** | 你 |
| 🟦 **藍** | **人＋AI** | 你出判斷，AI 放大 |
| 🟪 **紫** | **AI 的** | 交出去做 |

橘到紫是暖色到冷色，**顏色愈冷，你管得愈少**。

### 框線：說狀態，不佔顏色

| 框線 | 意思 |
|---|---|
| **粗黑框** | 先看這塊 |
| 細框 | 普通 |
| 綠框 ✓ | 過關，往下走 |
| 紅框 ✗ | 停，放棄或退回 |

> 綠紅只當框線，而且一定配 ✓ ✗。全書 87 個方塊裡只有 7 個用到，
> 所以就算你分不太出紅綠，也不影響。

### 🟨 黃螢光

整張圖最核心的那一塊，一張圖最多一個。正文裡的 <mark>螢光底</mark> 也是同一個意思。

---

## 怎麼讀這本書：四步，照順序

讀之前先裝兩樣東西進腦袋——**一個核心思想、一個框架**。
裝好了，後面十二章就都有地方放。

```mermaid
flowchart LR
    T1["<b>第 1 步</b><br/>裝一個核心思想<br/><br/>只有『決定』<br/>不能外包"]
    T2["<b>第 2 步</b><br/>裝一個框架<br/><br/>Solo OS<br/>四層"]
    T3["<b>第 3 步</b><br/>看四個 PART<br/>怎麼蓋這四層<br/><br/>蓋完回到第一層"]
    T4["<b>第 4 步</b><br/>用第 9 章<br/>當裝配圖<br/><br/>找自己在哪一站"]

    T1 --> T2 --> T3 --> T4
    classDef core fill:#FFE94A,stroke:#1A1A1A,stroke-width:4px,color:#1A1A1A
    classDef none fill:#F4F4F1,stroke:#8A8A82,stroke-width:1px,color:#1F1F1C
    class T1 core
    class T2,T3,T4 none
```

### 第 1 步｜核心思想，一句話

> <mark>**不押身家、不賣體力，把執行留給 AI，把決定留給自己。**</mark>

為什麼是這句？因為 AI 把「執行」變便宜了，**瓶頸就整個移到「判斷」**。
能外包的全外包之後，<mark>**剩下那件不能外包的，才是你的公司**</mark>。

這句話你記住，十二章每一章都是它的延伸。

### 第 2 步｜框架，一個櫃子四層

作者在結語把這件事畫成一套「Solo OS」（第 282 頁）：

| 層 | 誰做 | 做什麼 |
|---|---|---|
| ① **船長** | 你 | 決策與風險 |
| ② **中介層** | 你＋AI | 放大判斷 |
| ③ **執行層** | AI | 完成任務 |
| ④ **系統** | 工具 | 記錄與優化 |

> 工具改變時，你只需重新分配角色，不需要重新學習創業。

這是個櫃子。<mark>**後面每看到一個方法，就問自己：它屬於哪一層？**</mark>
答得出來，你就真的讀懂那一段了。

### 第 3 步｜四個 PART 在依序蓋這四層

往下看第一張圖。重點是它會**繞一圈回到第一層**。

### 第 4 步｜第 9 章是裝配圖

前八章是零件，第 9 章把零件裝起來。
真的要動手的時候，從第 9 章的六階段找出**自己卡在哪一站**，
再回頭翻那一站對應的章——這才是這本書的用法。

---

## 主軸：四個 PART 在依序蓋同一棟樓

作者在結語自己畫了一套「Solo OS」，分四層（第 282 頁）。
而四個 PART，就是**依序把這四層蓋起來，最後再回到第一層**。

```mermaid
flowchart TB
    Q["<b>一個人，<br/>怎麼把事情<br/>真正做完？</b>"]

    subgraph S1["① 船長層　—　決策與風險"]
      P1["<b>PART 1</b>　ch1–3<br/>站上決策位<br/><br/><i>方向比速度重要</i>"]
    end

    subgraph S2["② 中介層　—　放大判斷"]
      P2["<b>PART 2</b>　ch4–6<br/>把判斷說清楚、<br/>拿去驗證<br/><br/><i>說清楚，才能做對</i>"]
    end

    subgraph S3["③ 執行層 ＋ ④ 系統層　—　完成任務、記錄優化"]
      P3["<b>PART 3</b>　ch7–9<br/>組艦隊、留 SOP、<br/>走六階段<br/><br/><i>一個人，<br/>也能像一支艦隊</i>"]
    end

    subgraph S4["回到 ① 船長層"]
      P4["<b>PART 4</b>　ch10–12<br/>守住不能外包的、<br/>留後路、開始<br/><br/><i>準備好，<br/>是一個決定</i>"]
    end

    Q --> P1 --> P2 --> P3 --> P4
    P4 -.->|"守得住這一層，<br/>才有下一輪"| P1
    classDef core fill:#FFE94A,stroke:#1A1A1A,stroke-width:4px,color:#1A1A1A
    classDef human fill:#F8DFAE,stroke:#B37C00,stroke-width:2px,color:#3A2800
    classDef both fill:#CBE5F7,stroke:#2C7CA8,stroke-width:2px,color:#0A2B3D
    classDef ai fill:#F0D5E4,stroke:#9B4E78,stroke-width:2px,color:#3D0F29
    class Q core
    class P1,P4 human
    class P2 both
    class P3 ai
    style S1 fill:#FDF4E4,stroke:#B37C00,stroke-width:2px
    style S2 fill:#EDF6FC,stroke:#2C7CA8,stroke-width:2px
    style S3 fill:#FAF0F6,stroke:#9B4E78,stroke-width:2px
    style S4 fill:#FDF4E4,stroke:#B37C00,stroke-width:2px
```

**為什麼是這個順序？**

| 先蓋哪一層 | 因為 |
|---|---|
| 先蓋船長層 | 位置站錯，後面學再多工具都是在錯的位置重複做一樣的事（ch1） |
| 再蓋中介層 | 判斷說不清楚，AI 會用更快的速度往錯的方向開（ch4） |
| 再蓋執行層與系統 | 流程沒想清楚，自動化只會放大混亂（ch8） |
| 最後回到船長層 | AI 什麼都說得通的時候，剩下的 20% 才是你的價值（ch10） |

---

## 十二章怎麼接起來

每一章都是為了解決**上一章留下的那個問題**。

**PART 1　方向比速度重要**

```mermaid
flowchart LR
    C1["<b>ch1</b> 失序海域<br/>站回船長位"]
    C2["<b>ch2</b> 先交付再優化<br/>完成是風險決策"]
    C3["<b>ch3</b> 定義 ONE PIECE<br/>能自己航行的引擎"]
    C1 -->|"站上去之後，<br/>最難的是結束"| C2 -->|"那到底<br/>該交付什麼？"| C3
    classDef human fill:#F8DFAE,stroke:#B37C00,stroke-width:2px,color:#3A2800
    class C1,C2,C3 human
```

> ⬇︎ 知道要交付什麼了，**怎麼把這個判斷說給 AI 聽？**

**PART 2　說清楚，才能做對**

```mermaid
flowchart LR
    C4["<b>ch4</b> 傳令不是溝通<br/>形容詞改成條件"]
    C5["<b>ch5</b> 船長的望遠鏡<br/>痛點＝不解決的代價"]
    C6["<b>ch6</b> 低成本試航<br/>先定撤退條件"]
    C4 -->|"說得再清楚，<br/>要是假問題呢？"| C5 -->|"島嶼是真的，<br/>怎麼登陸？"| C6
    classDef both fill:#CBE5F7,stroke:#2C7CA8,stroke-width:2px,color:#0A2B3D
    class C4,C5,C6 both
```

> ⬇︎ 方向驗證完了，**誰來撐住每天的事？**

**PART 3　一個人，也能像一支艦隊**

```mermaid
flowchart LR
    C7["<b>ch7</b> 虛擬艦隊<br/>四個角色各擋一種風險"]
    C8["<b>ch8</b> 瓶頸是重複勞動<br/>做對→留下→才自動化"]
    C9["<b>ch9</b> 六階段獲利路徑<br/>把零件裝起來的圖"]
    C7 -->|"有角色了，<br/>流程呢？"| C8 -->|"全部裝起來，<br/>從哪一步開始？"| C9
    classDef ai fill:#F0D5E4,stroke:#9B4E78,stroke-width:2px,color:#3D0F29
    classDef aiHot fill:#F0D5E4,stroke:#1A1A1A,stroke-width:4px,color:#3D0F29
    class C7,C8 ai
    class C9 aiHot
```

> ⬇︎ 路上 **AI 開始什麼都說得通**，怎麼辦？

**PART 4　準備好，是一個決定**

```mermaid
flowchart LR
    C10["<b>ch10</b> 當 AI 胡說八道<br/>不能外包的 20%"]
    C11["<b>ch11</b> 第二條曲線<br/>先寫停止條件"]
    C12["<b>ch12</b> 你已經準備好了<br/>第一顆骨牌，10 分鐘"]
    C10 -->|"這條路<br/>哪天走不動呢？"| C11 -->|"講完了，<br/>那你要不要開始？"| C12
    classDef human fill:#F8DFAE,stroke:#B37C00,stroke-width:2px,color:#3A2800
    class C10,C11,C12 human
```

---

## ch9 是樞紐：六階段獲利路徑

前八章是零件，第九章是把零件裝起來的那張圖。
**核心不是人力規模，是系統密度。**

```mermaid
flowchart LR
    S1["<b>① 發現需求</b><br/>AI Discovery<br/><br/>從痛點出發<br/>不是從點子"]
    S2["<b>② 氛圍原型</b><br/>Vibe Prototype<br/><br/>20% 完成度<br/>驗證有沒有人在乎"]
    S3["<b>③ 生產管線</b><br/>Production Pipeline<br/><br/>Demo 變成<br/>可維運的產品"]
    S4["<b>④ 營運骨架</b><br/>Operations OS<br/><br/>重複的自動化<br/>判斷的模板化"]
    S5["<b>⑤ 行銷引擎</b><br/>Marketing Engine<br/><br/>邊蓋產品<br/>邊建立信任"]
    S6["<b>⑥ 銷售引擎</b><br/>Sales Engine<br/><br/>靠結構成交<br/>不靠即時說服"]

    S1 --> S2 --> S3 --> S4 --> S5 --> S6
    classDef human fill:#F8DFAE,stroke:#B37C00,stroke-width:2px,color:#3A2800
    classDef both fill:#CBE5F7,stroke:#2C7CA8,stroke-width:2px,color:#0A2B3D
    classDef ai fill:#F0D5E4,stroke:#9B4E78,stroke-width:2px,color:#3D0F29
    class S1 human
    class S2,S5,S6 both
    class S3,S4 ai
```

**每一階段的放行條件**（答不出來就不要往下走）：

| 階段 | 這一關要過的那一題 | 誰上場 |
|---|---|---|
| ① 發現需求 | 如果我現在消失，世界會不會根本不痛不癢？（答「會」才繼續） | 責任編輯 |
| ② 氛圍原型 | 用戶是在稱讚「想法」，還是在描述「他會怎麼用」？ | 視覺設計師 × 工程師 |
| ③ 生產管線 | 一個月不碰它，還能運作嗎？ | 系統顧問 |
| ④ 營運骨架 | 如果明天我消失三天，這個系統還會不會動？ | 系統顧問 |
| ⑤ 行銷引擎 | 有沒有人因為這些內容，找我談「實際問題」？ | 內容轉譯 |
| ⑥ 銷售引擎 | 有多少成交，是在我沒有親自介入下完成的？ | 系統顧問 |

---

## 貫穿全書的那條線：哪些不能交給 AI

這條線在七章裡反覆出現，是全書真正的紅線。

```mermaid
flowchart TB
    subgraph HUMAN["人的（出錯由你承擔後果）"]
      H1["定義問題<br/>要救誰、不救誰"]
      H2["判斷成敗的標準<br/>什麼叫做完"]
      H3["決定風險範圍<br/>什麼能試、什麼不碰"]
      H4["承擔後果"]
    end

    subgraph AI["AI 的（做得再好也不累積判斷）"]
      A1["整理資料<br/>逐字稿、摘要"]
      A2["產出初稿<br/>多版本草稿"]
      A3["重複回應<br/>FAQ、信件初回"]
      A4["拆解與模擬<br/>列選項、補盲點"]
    end

    HUMAN -->|"把判斷寫成<br/>可執行的規格"| AI
    AI -->|"把結果交回來<br/>等你驗收"| HUMAN
    classDef human fill:#F8DFAE,stroke:#B37C00,stroke-width:2px,color:#3A2800
    classDef ai fill:#F0D5E4,stroke:#9B4E78,stroke-width:2px,color:#3D0F29
    class H1,H2,H3,H4 human
    class A1,A2,A3,A4 ai
    style HUMAN fill:#FDF4E4,stroke:#B37C00,stroke-width:2px
    style AI fill:#FAF0F6,stroke:#9B4E78,stroke-width:2px
```

**同一條線，七個章節的七種說法**：

| 章 | 說法 | 頁 |
|---|---|---|
| ch1 | 船長必須親自回答三個問題：這是不是真正要解的？不做會不會影響生存？做錯承不承擔得起？ | 030 |
| ch4 | 三條紅線：模糊定義的任務目標、成功失敗的判斷標準、風險可承擔範圍 | 075 |
| ch5 | 定義問題，是船長唯一不能外包的核心能力 | 083 |
| ch6 | 四件只能船長做：判斷哪條航線值得賭、決定哪些座標撤退、選出哪條代表全案、確保所有船指向同一港口 | 131 |
| ch8 | 船長室 0% 交給 AI。AI 不是「不會」，是「不能讓它承擔結果」 | 168 |
| ch10 | 五種保留區決策：品牌立場、要不要停、面對情緒的回應、夥伴取捨、誰承擔後果 | 230 |
| ch12 | 這一步，只有你能走 | 278 |

---

## 書裡最常被引用的七個工具

| 工具 | 出自 | 一句話 |
|---|---|---|
| **靠港檢查表** | ch2 | 三關：能不能離開你運作？能不能被拒絕？被拒絕能不能換回資訊？ |
| **五欄位交辦模板** | ch4 | 角色、任務、背景、限制、輸出 |
| **望遠鏡三檢查點** | ch5 | 這問題是誰的？什麼時候發生？不解會怎樣？ |
| **救生艇循環** | ch6 | 先定撤退條件 → 編艦隊 → 短航程 → 最難的留給自己 |
| **三分鐘版本會議** | ch7 | 本版目標、本版不做、最大風險、交付物、下一步 |
| **三種站位** | ch8 | 引擎室 100% 給 AI／策略會議室協作／船長室 0% |
| **可逆性檢查表** | 附錄 | 可以回退嗎？錯了代價是什麼？有更低成本的驗證嗎？V1 必須做嗎？不做會死嗎？ |

---

## 每一章的細節

- 章節筆記（人和 AI 都看）：[`notes/chapter-notes/`](notes/chapter-notes/)
- 全書導讀投影片（給你看）：[`deck/`](deck/) —— 45 頁，整本書走一遍
- 每一章的圖解（給你看）：[`chapters/`](chapters/) —— 十二章全有
