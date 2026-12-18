# 常用指令（直接貼給 Claude）

## 萃取單書
```
讀 library/<slug>/ 的 meta.yaml、notes.md 與 raw/，
依 templates/book-distill.md 的結構產出 library/<slug>/distill.md。
素材沒講到的不要補，寫進「素材未涵蓋」。
```

## 綜合主題
```
依 topics/ai-startup/topic.yaml 列的 books，讀它們的 distill.md，
重新生成 synthesis.md、playbook.md、evidence.md（重寫，不是追加）。
衝突要保留，每條主張都要在 evidence.md 有來源。
```

## 生成／更新 skill
```
依 topics/ai-startup/ 重新生成 skills/ai-startup/SKILL.md，
更新 CHANGELOG.md 寫明這次哪本書改變了什麼，
並把 topic.yaml 的 skill.version 與 last_synthesized 更新。
```

## 加一本新書（全套）
```
我讀完 <書名>，素材在 library/<slug>/。
請跑完整流程：distill → 加進 topic.yaml → 重新綜合 → 重生 skill → 更新 CHANGELOG 與 README 表格。
```

## 找下一本該讀什麼
```
看 topics/ai-startup/synthesis.md 的「缺口」，
告訴我接下來讀什麼最能補齊，並說明理由。
```

## 檢查可追溯性
```
檢查 skills/ai-startup/SKILL.md 的每條主張是否都在 evidence.md 有對應，
列出孤兒主張。
```
