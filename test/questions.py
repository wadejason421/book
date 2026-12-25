#!/usr/bin/env python3
"""題目測試：真實的提問打進來，接不接得住。

這支只做機械檢查——「這一題預期的那一關，有沒有東西接」。
「這一題實際會落到哪一關」要讀得懂語意，腳本判不出來，那部分在報告裡人工驗。
"""
import os, re, sys, yaml, glob

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok, bad, warn = [], [], []
def t(n, p, d=""): (ok if p else bad).append(f"{n}{'  ' + d if d else ''}")

bank = yaml.safe_load(open(os.path.join(R, "test/questions/bank.yaml"), encoding="utf-8"))["questions"]

for skill in glob.glob(os.path.join(R, "skills", "*")):
    conv_p = os.path.join(skill, "references", "conversation.md")
    if not os.path.isfile(conv_p): continue
    name = os.path.basename(skill)
    conv = open(conv_p, encoding="utf-8").read()

    # 切出每一關
    gates = {}
    for m in re.finditer(r"^### 第 (\d+) 關[：:](.+?)$", conv, re.M):
        start = m.end()
        nxt = re.search(r"^### ", conv[start:], re.M)
        gates[int(m.group(1))] = {"title": m.group(2).strip(),
                                  "body": conv[start:start + (nxt.start() if nxt else len(conv))]}

    # 兜底入口
    fb = re.search(r"^## .*兜底.*$", conv, re.M)
    fb_body = conv[fb.end():conv.find("\n### ", fb.end())] if fb else ""

    print(f"\n── {name}：{len(gates)} 關、{len(bank)} 題 ──")

    # 每一題預期的關卡，接不接得住
    for q in bank:
        exp = q["expect"]
        targets = ([exp] if isinstance(exp, int)
                   else q.get("between", []) if exp == "ambiguous" else [])
        if exp == "fallback":
            has_opts = len(re.findall(r"^\d\s{2,}.+→", fb_body, re.M))
            t(f"{q['id']}  兜底接得住「{q['ask'][:14]}…」", bool(fb) and has_opts >= 3, f"{has_opts} 個選項")
            continue
        for g in targets:
            if g not in gates:
                bad.append(f"{q['id']}  第 {g} 關不存在"); continue
            b = gates[g]["body"]
            checks = [("有第一題", "**第一題**" in b),
                      ("有選項", len(re.findall(r"^\d\s{2,}.+→", b, re.M)) >= 2),
                      ("有卡或標明缺", "**用到的卡**" in b)]
            missing = [c for c, p in checks if not p]
            t(f"{q['id']}  第 {g} 關接得住「{q['ask'][:14]}…」", not missing, " ".join(missing))

    # 每一關都有題目打到
    from collections import Counter
    hit = Counter()
    for q in bank:
        e = q["expect"]
        for g in ([e] if isinstance(e, int) else q.get("between", [])): hit[g] += 1
    for g in sorted(gates):
        t(f"第 {g} 關（{gates[g]['title'][:8]}）有題目打到", hit[g] >= 2, f"{hit[g]} 題")

for s in ok:   print(f"  ✓ {s}")
for s in bad:  print(f"  ✗ {s}")
print(f"\n★ 題目：{len(ok)} 過、{len(bad)} 不過\n")
sys.exit(1 if bad else 0)
