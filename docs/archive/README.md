# archive：過時的架構說明投影片

**這份不用看，已經過時。** 留著是為了查「當初是怎麼說明的」。

## 過時的只有一份

[**book repo 怎麼運作**](https://claude.ai/artifact/C8T9b4RM58ALmkM92TZmoo)（10 頁，2026-12-21）

它的工作流那頁畫的是：

```
① 拆書：讀懂整本 → 5 路提取 → 三道驗證 → 做成卡 → 盲測
② 組裝：卡進領域 → 對任務 → 算覆蓋 → 標缺口
③ 出貨：重編 skill → 寫 CHANGELOG → 更新 README → 做投影片
```

**投影片被排在最後當附屬品**，而且沒有「先讀完整本書、畫成圖」那一段。
隔天（12-22）就改成「先讀再抽」了，所以這份只活了一天。

## 沒過時的那份

[**從一本書到可用的 skill**](https://claude.ai/artifact/D3TmXZo4wu1ZUhjC2rpcjw)（36 頁，2026-12-22）
**是現行的架構說明**，不在 archive。它的工作流那頁畫的就是現在的做法：

```
0 收料 → 1 讀全書 → 2 畫骨架 →【停①】→ 3 畫各章 → 4 串投影片 ──► 交付一
5 挑方法 → 6 寫成卡 →【停②】→ 7 編 skill → 8 收尾 ──────────► 交付二
```

2026-12-25 只改了它第 6 頁的資料夾表（原本列了一個沒做的 `digest.md`，
`notes/` 的用途也寫錯），其餘 35 頁不動。

## 現在的說明在哪

| 要找什麼 | 看哪裡 |
|---|---|
| 這個 repo 怎麼運作（投影片） | [36 頁那份](https://claude.ai/artifact/D3TmXZo4wu1ZUhjC2rpcjw) |
| 這個 repo 怎麼運作（文字） | [`../../README.md`](../../README.md) |
| 加一本書的完整流程 | `../../.claude/skills/add-book/` |
| 做投影片的模板與判準 | `../../.claude/skills/book-deck/` |
| 這本書的導讀投影片 | [45 頁那份](https://claude.ai/artifact/WUB6UbMww33PcYJjmEF3nt) |
