# 每一章的圖解

**這些給你看的。** 一章一頁，把那一章的內容畫成圖。

| 檔案 | 章 | 標題 |
|---|---|---|
| `ch09.md` | 9 | 如果我今天才開始創業，我會這樣做 |

> 目前只有第 9 章，是樣本。確認講法沒問題後補齊其餘十一章。

---

## 顏色怎麼看

全書的圖共用同一套顏色。**看到顏色就知道這塊歸誰管**：

| 顏色 | 意思 |
|---|---|
| 🟫 **土黃** | **人的**——不能外包，出錯你承擔 |
| 🟪 **紫** | **人＋AI 一起**——你出判斷，AI 放大 |
| 🟦 **藍** | **AI 的**——交出去做，做得再好也不累積判斷 |
| ⬛ **深藍實心** | **樞紐**——整張圖的核心，先看這塊 |
| 🟩 **綠** | **過關**——可以往下走 |
| 🟥 **紅** | **停**——放棄、退回、不要往下走 |
| ⬜ **米白** | 一般步驟 |

<details>
<summary>色碼（畫新圖時複製這段）</summary>

```
classDef core  fill:#0F2230,stroke:#0F2230,stroke-width:2px,color:#FFFFFF
classDef human fill:#F2E3C4,stroke:#8A5F17,stroke-width:3px,color:#3A2A08
classDef mid   fill:#E6DCEA,stroke:#6B4C7A,stroke-width:2px,color:#2A1733
classDef ai    fill:#D9E8ED,stroke:#2F5F6E,stroke-width:2px,color:#0F2230
classDef pass  fill:#DCE9D5,stroke:#4A7340,stroke-width:2px,color:#1C2E16
classDef stop  fill:#F5DAD5,stroke:#A3442F,stroke-width:2px,color:#45170E
classDef plain fill:#F7F3EA,stroke:#857C68,stroke-width:1px,color:#0F2230
```

每個顏色都寫死了文字色，所以在淺色和深色模式下都讀得到。
</details>

---

## 每一頁的固定結構

1. **這章在解什麼** —— 一句話＋一張圖
2. **主圖** —— 這章的核心方法
3. **拆開看** —— 每個部分一張小圖或一張表
4. **案例** —— 書裡的真實例子
5. **跟前後章的關係**
6. **書沒說清楚的地方** —— 誠實標出來，不補

更細的文字在 [`../notes/chapter-notes/`](../notes/chapter-notes/)，
整本書的骨架在 [`../map.md`](../map.md)。

---

## 畫圖的三條規矩

1. **圖不准超出素材**。只能畫 `source/` 裡真的有的東西，
   被淘汰的（`../archive/rejected/`）不准偷渡回來。
2. **書沒說的就寫「書沒說」**，不要用常識補。每頁最後一節專門放這個。
3. **一張圖只講一件事**。超過就拆成兩張——寧可多一張圖，不要一張看不懂的圖。
