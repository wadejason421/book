# 07｜首頁草稿

> [回到修訂索引](README.md) · OpenAI Codex（GPT-6） · 2026-12-21 · 審查版本 `2a0aee9` · 討論稿

下方示範完整分支的讀者入口。連結依草稿目前所在位置調整，移到根目錄時請去除連結開頭的 `../../../`。採用前先把現有安裝指令、加書關卡與開新領域規則保留在製作指南。書稿內容修正後再公開連結投影片。

---

# book｜從讀過的書裡，找一個現在能做的決定

現在可以用《AI 時代的一人公司經營學》整理出的創業方法，判讀客戶回饋、規劃小實驗，或決定哪些事情可以交給 AI。

> 目前只整理了一本書，依據是有缺頁的個人筆記。這些方法可用來檢查思路，實際成效仍需驗證。[素材與限制](../../../books/ai-solo-company/SOURCES.md) · [較完整的缺頁紀錄](../../../books/ai-solo-company/coverage-audit.md)

## 你想做什麼？

| 我想…… | 從這裡開始 |
|---|---|
| 先讀懂這本書 | [一句話、全書骨架與批判](../../../books/ai-solo-company/BOOK_OVERVIEW.md) · [查書中的術語](../../../books/ai-solo-company/GLOSSARY.md) |
| 拿自己的問題來試 | 看下方例子，或[從 14 個情境找方法](../../../skills/startup/SKILL.md) |
| 知道哪些問題還答不了 | [能力限制與下一本選書方向](../../../domains/startup/coverage.md) |
| 加一本新書 | 看下方「加入自己的書」，先確認原始檔不會被提交 |
| 維護這個專案 | [工作規則](../../../CLAUDE.md) · [如何新增一本書](../../../.claude/skills/add-book/SKILL.md) · [版本變更](../../../skills/startup/CHANGELOG.md) |

## 試一題，不用先安裝

**我把產品給十個人看，九個人說不錯，一個人約好週五試用，沒有人付錢。我該繼續做嗎？**

先把九句稱讚和一次試用約定分開。現在有一個人願意付出時間，還沒有人表達付費承諾。週五先觀察他能不能用產品完成原本要做的事，再決定要改哪裡。先別為了九句稱讚新增功能。

這是示範回答。你可以回查兩張「能力卡」。每張卡記錄一個方法、怎麼做、何時不適用。

1. [判讀回饋](../../../skills/startup/references/capabilities/feedback-filter.md) 把稱讚、興趣和實際行動分開。
2. [判斷是否暫停](../../../skills/startup/references/capabilities/stop-signals.md) 提醒你處理混合訊號。優先看實際行動是整理者補充的暫行方法。

想看判準，直接找卡內的 **E**。要決定能不能套用，接著讀 **B**。看到 `needs_review` 就要留意證據還有缺口。想算最佳售價或設計完整訪談，目前資料不足。

## 讓 AI 幫你用

在有完整專案的工作區，把下面這段交給能讀檔的 AI，替換最後一句就好。

> 請先讀 skills/startup/SKILL.md 的使用限制和情境表，選最相關的卡，讀完判準與邊界。告訴我目前能判斷什麼、還缺什麼、下一步做什麼。請標示待查資料和你自己的推論。
>
> 我的情況是：客人每天問相同的問題，我想用 AI 回答。哪些可以自動回覆，哪些要我確認？

目前建議保留整個專案。單獨複製 `skills/startup/` 會缺少領域覆蓋表、術語表和簡報文字稿。

## 加入自己的書

只有新增或重新整理素材時才需要準備倉頡工具。由專案根目錄執行，使用已備妥 PyYAML 的 Python 環境。

```bash
git submodule update --init --recursive
python3 .claude/skills/cangjie-skill/scripts/cangjie.py doctor
mkdir -p books/my-book/source
git check-ignore -v books/my-book/source/example.pdf
```

確認最後一行顯示忽略規則，再將有權使用的素材放到 `books/my-book/source/`。目前 `books/_inbox/` 和 `notes.md` 可能被提交，避免放入私人原檔。

在可使用專案技能的 Claude Code 裡輸入「用 add-book 加這本書：books/my-book/」。先看有哪些資料缺漏、哪些方法值得留下，再確認簡報與發布版本。

<details>
<summary>維護者看這裡 · 每種資料去哪裡改？</summary>

- [books](../../../books/) 保存每本書的導讀、來源與能力卡正本。查證時看 [分流紀錄](../../../books/ai-solo-company/coverage-audit.md) 和 [淘汰理由](../../../books/ai-solo-company/rejected/README.md)。
- [domains](../../../domains/) 決定每個任務採用哪些方法。[任務表](../../../domains/startup/domain.yaml) 記錄對應關係。
- [skills](../../../skills/) 供 AI 使用。裡面的卡是發布副本，請勿單獨改副本。
- [.claude/skills](../../../.claude/skills/) 是製作工具。製作簡報前，請先核對 [文字稿](../../../books/ai-solo-company/deck.md) 的數字、卡片 ID 和限制。

</details>
