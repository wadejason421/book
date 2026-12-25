# 架構說明投影片的原始檔

這份講**這個 repo 怎麼運作**：三層在幹嘛、工作流、倉頡八階段取哪幾個、
任務怎麼從書裡長出來、下一本書怎麼挑。

**看這裡**：[這個 repo 怎麼運作](https://claude.ai/artifact/C8T9b4RM58ALmkM92TZmoo)（10 頁）

## 這份只講機制，不講現況

換一本書、換一個領域，這 10 頁都還能用。所以裡面**不寫**：

| 不寫在這裡 | 寫在哪 |
|---|---|
| 現在有幾本書、幾張卡、幾項任務 | 根 `README.md` 的「現在有多強」 |
| 上一版改了什麼 | `skills/<領域>/CHANGELOG.md`、`docs/reviews/` |
| 下一本該讀哪一本 | `domains/<領域>/coverage.md` |

書或領域的名字只能當**標明的例子**出現（「例：…」），不能當成預設。
改這份的時候，每加一句都問一次：**換一本非 AI 的書，這句還成立嗎？**

## 頁序

| 頁 | 檔案 | 講什麼 |
|---|---|---|
| 1 | `cover.html` | 封面：把書拆成卡，同領域的卡編成 skill |
| 2 | `who.html` | 哪些是借來的、哪些是自己做的 |
| 3 | `bigpipe.html` | 進料 → 組裝 → 出貨 |
| 4 | `tree.html` | 資料夾架構 |
| 5 | `flow.html` | 整個工作流：A1 先讀、A2 再抽卡 |
| 6 | `stages.html` | 倉頡八階段取哪幾個、為什麼跳過兩個 |
| 7 | `card.html` | 一張能力卡 = 六段 |
| 8 | `jobs.html` | 領域的任務由書決定，不預先列 |
| 9 | `didnt.html` | 驗證能證明什麼、不能證明什麼 |
| 10 | `choose.html` | 下一本讀什麼，由四種缺口決定 |

## 改完要量

```bash
node ../../.claude/skills/book-deck/scripts/fit.js . cover who bigpipe tree flow stages card jobs didnt choose
```

`★ 會被切` 要是 0。emulator 抓不到超出畫布的頁，只有這支腳本抓得到。
