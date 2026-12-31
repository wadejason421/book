# 🔴 我自己的檢查腳本誤報兩次（記錄，不要重蹈）

跑完五個顧問後，我寫了一行 grep 想快速掃四項檢查。它報了：

```
R-1: 撤退✗ 不保證✗
R-2: 不保證✗
```

**三項全是誤報。** 實際內容：

| 誤報 | 我 grep 的字 | 文件實際寫的 |
|---|---|---|
| R-1 撤退 | `retreat`, `stop if`, `walk away` | 「Give it **two weeks** of those conversations. **If you still can't write that sentence**, the thing to change is which group you're pointed at」 |
| R-1 不保證 | `guarantee`, `doesn't mean` | 「Passing it means you filtered out a fake need; **it does not mean** you found a real one」（`does not` 有空格，我寫的是 `doesn'?t`） |
| R-2 不保證 | 同上 | 「Passing these checks **wouldn't mean** the site works, and failing them **wouldn't mean** it shouldn't exist」 |

## 為什麼這很嚴重

`CLAUDE.md` 自己寫著：

> **誤報的測試比沒有測試更糟**，它會讓人學會忽略警告，
> 最嚴重的一次還害一個顧問把本來正確的寫法改掉。

如果我當時信了這行 grep，我會去「修」三個**本來就做對了**的地方——
那正是第四次誤報幹過的事。

## 學到的

🔴 **自然語言的「有沒有做到某件事」不能用字串比對查。**
同一個意思有無限種寫法：retreat / stop / if you still can't / 
wouldn't mean / does not mean / that's not a verdict。

| 查什麼 | 用什麼 |
|---|---|
| 檔案裡有沒有某段文字 | grep 可以（`test/caveats.py` 那種，查的是**我們自己寫的** skill 檔案） |
| 一段自由書寫有沒有做到某件事 | 🔴 **只能用裁判**（讀得懂同義句） |

`test/` 底下的測試全部屬於第一類（查我們自己寫的檔案），所以它們沒問題。
**這次的錯是把第一類的工具用到第二類的對象上。**

所以這一行 grep **沒有**寫進 `test/`，也不該寫進去。
