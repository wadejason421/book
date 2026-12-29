#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make-skill 的規則，編出來的 skill 有沒有繼承。

2026-12-27 的 P2 驗證發現：make-skill 的 dialog.md 寫了五條規則，
編進 skills/startup/ 的只有一條。顧問讀不到製作工具，那四條等於不存在。

這支查的是 test/inherit.yaml 列的每一條，在每個 skills/<領域>/ 裡找不找得到。
**沒有這支的話，下一本書重新編譯時同樣的漏會再發生一次**——
而這個 repo 的目的就是書愈加愈多，所以漏會一直累積。
"""
import glob, os, re, sys

ok = fail = 0
def t(name, cond, detail=""):
    global ok, fail
    if cond: ok += 1
    else:
        fail += 1
        print(f"  ✗ {name}" + (f"\n      {detail}" if detail else ""))

print("┌─ 規則有沒有從 make-skill 編進 skill")

# 讀清單（手寫的極簡 parser，不裝 yaml）
rules, cur = [], None
for line in open("test/inherit.yaml", encoding="utf-8"):
    line = line.rstrip("\n")
    if line.startswith("- rule:"):
        if cur: rules.append(cur)
        cur = {"rule": line.split(":", 1)[1].strip()}
    elif cur and re.match(r"^\s+(check|why):", line):
        k, v = line.strip().split(":", 1)
        cur[k] = v.strip()
if cur: rules.append(cur)

# dialog.md 的章節，有沒有在清單裡（反向檢查：加了規則卻忘了加進清單）
DIALOG = ".claude/skills/make-skill/references/dialog.md"
if os.path.exists(DIALOG):
    heads = re.findall(r"^## (.+)$", open(DIALOG, encoding="utf-8").read(), re.M)
    listed = {r["rule"] for r in rules}
    # 只查那些明說是測試打出來的規則（其他是格式說明，不是行為規則）
    body = open(DIALOG, encoding="utf-8").read()
    from_test = []
    for h in heads:
        i = body.index(f"## {h}")
        # 範圍到下一個 ## 為止——短章節用固定字元數會跨節誤抓
        nxt = body.find("\n## ", i + 3)
        seg = body[i:nxt if nxt > 0 else len(body)][:400]
        if re.search(r"這一條是.{0,20}(測試|盲測).{0,10}打出來的", seg) and h not in listed:
            from_test.append(h)
    t("dialog.md 裡「測試打出來的」規則都在 inherit.yaml 清單裡",
      not from_test, f"漏了：{' / '.join(from_test)}")

# 正向檢查：清單的每一條，每個 skill 裡找不找得到
scanned = 0
for skill in sorted(glob.glob("skills/*/")):
    name = os.path.basename(skill.rstrip("/"))
    # 底線開頭的不納入組裝（CLAUDE.md 規則 7）。_archive 裡是作廢的舊版，
    # 它們本來就不該繼承後來才加的規則——掃它們只會製造誤報。
    if name.startswith("_"): continue
    files = glob.glob(os.path.join(skill, "**", "*.md"), recursive=True)
    if not files: continue
    scanned += 1
    blob = "\n".join(open(f, encoding="utf-8").read() for f in files)
    missing = [r for r in rules
               if not any(c.strip() in blob for c in r["check"].split("|"))]
    t(f"{name} 繼承了全部 {len(rules)} 條規則",
      not missing,
      "漏掉：\n      " + "\n      ".join(
          f"· {r['rule']}\n          漏掉會怎樣：{r.get('why','')}" for r in missing))

# 一個 skill 都沒掃到時要報錯，不然「0 過 0 不過」會是綠的
if scanned == 0:
    t("skills/ 底下有可檢查的 skill（扣掉 _ 開頭的）", False,
      "一個都沒掃到。還沒出貨就是這樣，但不要把它讀成『規則都繼承了』")

print(f"★ 規則繼承：{ok} 過、{fail} 不過")
sys.exit(1 if fail else 0)
