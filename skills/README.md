# skills — 出貨層

**一句話**：可以直接裝進 Claude 用的成品。一個領域一個資料夾。

## 裡面長什麼樣

```
skills/<領域>/
├── SKILL.md                    ← 本體：怎麼接住一個人的問題
├── CHANGELOG.md                ← 每一版改了什麼、哪本書帶來的
└── references/
    ├── conversation.md         ← 對話怎麼走、問完要做什麼
    └── capabilities/           ← 能力卡（從 books/ 編進來的副本）
```

## 怎麼編出來的

用 `.claude/skills/make-skill`。**卡編進去還不算出貨——人要問得動它才算。**

## 驗證在哪

| 看什麼 | 去哪 |
|---|---|
| 自動化檢查（每次改完都跑） | `../test/`，跑 `./test/run.sh` |
| 真人案例的對話實測 | `../verification/`，從 `INDEX.md` 進去 |
| 每一版改了什麼 | 各領域的 `CHANGELOG.md` |

## 兩條規則

**① 規則要通用。** skill 是給「下一本書」用的。寫死某本書的領域或詞彙，換一本書就卡住。
書的例子可以留，但要標明是例子。

**② 能力卡是副本，不是正本。** 正本在 `books/<書>/.cangjie/capabilities/cards/`。
要改內容去改正本，這裡的是編譯產物。
