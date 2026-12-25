# 06｜檢查範圍、重算方法與參考文獻

> [回到修訂索引](README.md) · OpenAI Codex（GPT-6） · 2026-12-21 · 審查版本 `2a0aee9` · 討論稿

## 審查範圍

審查時用 Git 核對預設分支、完整分支與鎖定子模組，在工作區外匯出固定版本。完整分支原本就包含 main 唯一檔案的更新版，以下依完整分支計算，不重複列 main。

| 對象 | 檔案 | 一般子目錄 | 處理方式 |
|---|---:|---:|---|
| book · 2a0aee9 | 96 | 22 | 94 份文字、2 個空檔。另有 1 個子模組指標 |
| cangjie-skill · a28de55 | 367 | 111 | 364 份文字、3 份二進位。重點審閱階段定義、格式與檢查器 |

[清冊](attachments/book-inventory.csv)逐項列檔案及目錄，不含兩個專案根目錄。逐檔讀取並檢查類型、大小、文字結構及摘要值。主庫另對 YAML、卡片、候選段落、正文 ID 與副本做批次核對。內容走查集中在入口、規則、判準、例外與跨文件衝突。外部子模組的範例、網站、二進位素材只計入盤點，沒有逐句或逐畫面審閱。

### 已驗證

- 三份 YAML 可解析。三個專案技能的 frontmatter 都有名稱與描述。[上游檢查器](https://github.com/kangarooking/cangjie-skill/blob/a28de55ba881b9928956a55048f743f7a9e3b23e/scripts/validate_skill_pack.py#L44-L108)掃描 33 份 Markdown、3 個技能，0 錯誤、0 警告。再測單獨複製的 startup 包 28 份 Markdown，亦通過。另查跨包路徑，完整庫 3/3 存在，獨立包 0/3。
- 26 張卡的六段、登記表、指定檔案、正副本及引用已核對。完整 ID 跨卡引用以有方向的「來源卡、目標卡」計，忽略自指、同一對只算一次，不計簡稱。
- 以隔離 Git 目錄複用版本內的忽略規則，檢查假檔名。結果見 [03](03-add-book-workflow.md)。
- 原互動報告在 390 與 1,280 像素寬度測四個示範問題、12 個任務篩選與全選，核對可見卡數和橫向寬度。這些只驗證報告介面。

### 驗證限制

看不到私人整理稿與完整原書，不能核實原作者原話或判定真實市場成效。沒有打開外部 Claude 簡報，簡報問題只針對版控中的 `deck.md`。未重新執行全書蒸餾、模型盲測或真人閱讀實驗。`source-faithful` 的意義依[專案自述](https://github.com/wadejason421/book/blob/2a0aee926b28ef6de98c24707308c4e0c133b042/books/ai-solo-company/.cangjie/capabilities/verified.yaml#L48-L58)，不可擴張為獨立實證。

## 重算範例

在具備 Python 3 與 PyYAML 的 repo 根目錄執行。這段程式用 `git show` 讀取審查時的 commit，需在本機已有該物件。可檢查數字和引用的結構，語意矛盾仍要看情境。未來若資料格式改變，請保留此歷史範例並另建新檢查。

```python
from collections import Counter
import re
import subprocess
import yaml

rev = "2a0aee926b28ef6de98c24707308c4e0c133b042"
book = "books/ai-solo-company"
base = f"{book}/.cangjie/capabilities"

def read(path):
    return subprocess.check_output(["git", "show", f"{rev}:{path}"]).decode()

domain = yaml.safe_load(read("domains/startup/domain.yaml"))
bundle = yaml.safe_load(read(f"{base}/verified.yaml"))
cards = {c["id"]: c for c in bundle["capabilities"]}
chosen = {c["id"]: c for c in domain["capabilities"]}
jobs = {j["id"] for j in domain["jobs"]}
assert len(jobs) == len(domain["jobs"])
assert len(chosen) == len(domain["capabilities"])
assert len(cards) == len(bundle["capabilities"]) and cards.keys() == chosen.keys()
edges = set()
for cid, card in cards.items():
    membership = chosen[cid]
    assert set(membership["serves"]) <= jobs
    for field in ("weight", "status", "serves"):
        assert card[field] == membership[field], (cid, field)
    body = read(f"{base}/{card['card']}")
    slug = cid.split(".")[-1]
    assert body == read(f"skills/startup/references/capabilities/{slug}.md")
    assert re.findall(r"^## (R|I|A1|A2|E|B) ", body, re.M) == "R I A1 A2 E B".split()
    targets = set(re.findall(r"cap[.]solo[.][a-z0-9-]+", body)) - {cid}
    assert targets <= cards.keys(), targets - cards.keys()
    edges.update((cid, target) for target in targets)
print("現役卡、跨卡引用", len(cards), len(edges))
for strict in (False, True):
    counts = Counter(job for c in chosen.values()
                     if not strict or c["status"] == "source-faithful"
                     for job in set(c["serves"]))
    print("排除待查", strict, sum(counts[j] >= 3 for j in jobs), "/", len(jobs))

headers = marked = 0
for name in ("framework", "principle", "case", "counter-example", "glossary"):
    body = read(f"{book}/candidates/{name}.md")
    blocks = re.split(r"^## ", body, flags=re.M)[1:]
    n = sum(bool(re.search(r"^- [*][*](分類|類型)[*][*]", x, re.M)) for x in blocks)
    print(name, len(blocks), n)
    headers += len(blocks)
    marked += n
print("二級標題、帶欄位段落", headers, marked)
```

期望看到 26 張現役卡、61 組引用、9/12 和 8/12 兩種任務統計，以及 528 個標題、501 個有類型或分類的段落。詳細表見 [02](02-content-consistency.md)。

## 外部依據

以下連結指向查閱過的公開原始碼版本。它們提供設計原則，專案的具體問題仍由各篇檔案與測試佐證。

| 來源 | 與本案的關係 |
|---|---|
| [Diátaxis 文件架構](https://github.com/evildmp/diataxis-documentation-framework/blob/6834e5d275f76e693d8997ae8c0eaae26a95a4aa/source/index.rst#L28-L31) | 學習、操作、參考、解釋分開。對應第一次用技能、加入新書、查能力卡、理解三層設計 |
| [Agent Skills 規格](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/docs/specification.mdx#L216-L237) | 先看名稱與描述，觸發後讀入口，按需讀資源。現有入口已在 500 行以內，優先處理互相矛盾的規則 |
| [Agent Skills 寫作實務](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/docs/skill-creation/best-practices.mdx#L86-L90) | 說清何時載入某份資料，可改善相近卡的分流 |
| [Agent Skills 評測指南](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/docs/skill-creation/evaluating-skills.mdx#L9-L46) | 從真實問法和預期輸出開始，再加入具體驗收條件 |
| [倉頡鎖定版本](https://github.com/kangarooking/cangjie-skill/blob/a28de55ba881b9928956a55048f743f7a9e3b23e/SKILL.md#L138-L167) | 比對上游第 3 至第 5 階段、交付條件和本專案選擇保留的流程 |
