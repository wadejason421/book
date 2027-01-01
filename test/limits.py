#!/usr/bin/env python3
"""守限制總表：卡改了，表要跟著重跑。

為什麼要這支：2026-12-31 的實測發現，限制寫在卡裡會被漏掉
（同一張卡同一條限制漏過兩次）。改成用程式抽出來放進 LIMITS.md，
但那只在「表是最新的」時才成立——卡改了表沒重跑，表就是錯的，
而且比沒有表更糟（顧問會信它）。

這支的做法是**重跑抽取程式，比對產出**。純字串比對，不會誤報。
"""
import os, subprocess, sys, tempfile, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, ".claude/skills/make-skill/scripts/extract-limits.py")

ok = bad = 0
def t(name, cond, detail=""):
    global ok, bad
    if cond:
        ok += 1
    else:
        bad += 1
        print(f"  ✗ {name}" + (f"\n      {detail}" if detail else ""))

print("┌─ 限制總表")

for skill in sorted(glob.glob(os.path.join(ROOT, "skills/*/"))):
    name = os.path.basename(skill.rstrip("/"))
    if name.startswith("_"):
        continue
    table = os.path.join(skill, "references/LIMITS.md")
    if not os.path.exists(table):
        continue

    # 這個 skill 用哪些書的卡：從 domain.yaml 找，找不到就全掃
    cards_dirs = sorted(glob.glob(os.path.join(ROOT, "books/*/.cangjie/capabilities/cards")))
    t(f"{name} 有卡可以抽", bool(cards_dirs))
    if not cards_dirs:
        continue

    with tempfile.NamedTemporaryFile("w+", suffix=".md", delete=False) as tmp:
        pass
    try:
        r = subprocess.run([sys.executable, SCRIPT, cards_dirs[0], tmp.name],
                           capture_output=True, text=True)
        t(f"{name} 抽取程式跑得起來", r.returncode == 0, r.stderr[:200])
        fresh = open(tmp.name, encoding="utf-8").read()
        live = open(table, encoding="utf-8").read()
        t(f"{name} LIMITS.md 是最新的（卡改了要重跑抽取程式）", fresh == live,
          "重跑：python3 .claude/skills/make-skill/scripts/extract-limits.py "
          f"{os.path.relpath(cards_dirs[0], ROOT)} {os.path.relpath(table, ROOT)}")
    finally:
        os.unlink(tmp.name)

    # skill 本體要指得到這份表，否則顧問不知道有它
    sk = open(os.path.join(skill, "SKILL.md"), encoding="utf-8").read()
    t(f"{name} SKILL.md 指得到 LIMITS.md", "LIMITS.md" in sk,
      "表做出來沒人讀等於沒做")

print(f"★ 限制總表：{ok} 過、{bad} 不過" if bad else f"★ 限制總表：{ok} 過")
sys.exit(1 if bad else 0)
