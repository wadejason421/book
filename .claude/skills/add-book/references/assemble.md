# 組裝：任務從書裡長出來

## 為什麼不預先列任務清單

**不要先憑常識列一份任務清單，再去找書填。** 三個問題：

1. 清單是猜的，而且**猜的東西看起來跟讀出來的一樣權威**。
2. 後面的書會被往那個框裡塞——書講了框外的東西，容易被當成離題丟掉。
3. 「覆蓋 6/8」這種數字是對著自己的猜測算的，沒有意義。

改成由下往上長：書點名什麼任務，領域就有什麼任務。

## 任務怎麼登記

階段 0 的「作者試圖解決的核心問題」和一級論點，就是這本書**自己點名**的任務。

```yaml
jobs:
  - id: validate-pain
    name: 判斷痛點是真是假          # 用書的說法
    from:
      - { book: ai-solo-company, where: "ch5 pp.079-109" }
    aliases: []
```

規則：

- 每一項都要有 `from`。**沒有來源就是沒有這項任務。**
- 第二本書也點名同一件事 → `from` 加一筆，不要新開一項。
- 像但不完全一樣 → 各自登記，用 `aliases` 互指。合併是後面的事，
  急著合併會把兩本書的差異抹掉。
- 不寫 `out_of_scope`。領域的邊界由累積的任務浮現，
  硬畫邊界等於又回到預先限定。

## 能力卡怎麼掛

實際格式（照 `domains/startup/domain.yaml`，一張卡一行）：

```yaml
capabilities:
  - { id: cap.solo.pain-cost-test, from: ai-solo-company, serves: [test-pain],
      weight: core, status: source-faithful }
```

| 欄位 | 填什麼 |
|---|---|
| `id` | `cap.<領域縮寫>.<卡名>`，卡名對應 `cards/<卡名>.md` 的檔名 |
| `from` | 哪本書的 slug |
| `serves` | 這張卡撐哪幾個 job，可以多個 |
| `weight` | `core`／`supporting`／`contrarian` |
| `status` | `source-faithful`（忠實重建）／`needs_review`。**不要用 `verified`** |

- `weight: contrarian` 是給「跟既有卡唱反調」的卡。
  不要因為衝突就不收——衝突要保留（CLAUDE.md 規則 6）。
- 卡的正本在 `books/<slug>/.cangjie/capabilities/cards/`。
  `domains/` 只記 ID，`skills/` 裡是可覆蓋的副本。

## 缺口怎麼算

```
claimed-not-covered  任務有 from，但 serves 指到它的卡 = 0
card-orphan          卡的 serves 是空的
single-source        任務的 from 只有一筆
conflict             兩本書對同一任務給相反做法
```

`card-orphan` 最值得警惕：它通常代表那張卡是為了湊數做出來的，
或者這本書講了一件沒人問的事。兩種都要在 `coverage.md` 寫清楚是哪一種。

`conflict` 的寫法：

```markdown
### 衝突：<任務名>

- **<書 A>** 主張 …… 適用條件：……（ch? pp.?）
- **<書 B>** 主張 …… 適用條件：……（ch? pp.?）
- 目前判斷：**不折衷**。使用時依適用條件選邊。
```

## 下一本讀什麼

優先序：`conflict` > `claimed-not-covered` > `single-source`。

- `conflict` 最優先——有爭議代表這件事重要且沒有定論，需要第三個來源。
- `claimed-not-covered` 次之——書說這是問題卻沒給方法，該找給方法的書。
- `single-source` 最後——只有一本書撐著的任務，風險在於作者的盲點會整個繼承。

候選書單寫在 `domain.yaml` 的 `candidates:`，每一本都要標它補哪個缺口。
