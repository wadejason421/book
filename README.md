# book — 讀書 → 晶華 → Skill

把讀過的書煉成可以直接使用的 Claude Skill。
核心原則：**原料、半成品、成品分三層存放，永遠可追溯回原書。**

```
library/   原料：每本書一個資料夾（你上傳資料的地方）
topics/    半成品：跨書綜合，晶華的推理過程
skills/    成品：可直接安裝使用的 skill
templates/ 空白範本，複製即用
scripts/   建立新書／新主題的小工具
```

## 三層資料流

```
你上傳素材                Claude 萃取              Claude 綜合             Claude 產出
library/<book>/raw/  →  library/<book>/distill.md  →  topics/<topic>/  →  skills/<topic>/SKILL.md
   notes.md                （單書結構化）           synthesis.md          （最終晶華）
                                                    playbook.md
                                                    evidence.md
```

為什麼要中間那層 `topics/`：
skill 要短才好用，但「為什麼這樣寫」的推理、書跟書之間的衝突、
每條主張的出處，不該塞進 skill 裡。放在 topics/ 才能在加第 5、第 10 本書時
重新綜合，而不是每次都從零開始猜。

## 日常流程

### 1. 新增一本書
```bash
./scripts/new-book.sh "AI 輔助創業的那本書" ai-startup
```
會建立 `library/<slug>/`，裡面有 `meta.yaml`、`notes.md`、`raw/`。
接著把素材丟進 `raw/`（PDF 節錄、劃線匯出、照片、逐字稿都行），
自己的心得寫在 `notes.md`，格式不拘。

### 2. 請 Claude 萃取單書
> 讀 library/<slug>/，依 templates/book-distill.md 產出 distill.md

### 3. 請 Claude 綜合主題
> 把 topics/ai-startup/topic.yaml 列的書重新綜合，更新 synthesis.md / playbook.md / evidence.md

### 4. 請 Claude 產出／更新 skill
> 依 topics/ai-startup/ 重新生成 skills/ai-startup/SKILL.md，並更新 CHANGELOG.md

### 5. 下一本書
重複 1–4。skill 版本號 +1，CHANGELOG 記錄「這本書改變了什麼」。
這就是「逐步增強最終型態」的機制。

## 命名規則

- 書的資料夾：`library/<kebab-case-書名縮寫>/`，例如 `library/lean-startup/`
- 主題：`topics/<kebab-case>/`、`skills/<kebab-case>/`，兩者同名
- 還沒分類的素材先丟 `library/_inbox/`，之後再歸位
- 底線開頭的資料夾（`_inbox`、`_example-book`）是非正式書目，綜合時略過

常用指令整理在 `PROMPTS.md`，複製貼上即可。

## 目前主題

| 主題 | 狀態 | 已納入書 |
|---|---|---|
| `ai-startup` 用 AI 輔助創業 | 規劃中 | 0 |
