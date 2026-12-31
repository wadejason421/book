#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""skill 引卡的時候，章節標對了沒。

🔴 2026-12-31 加的，因為發現一個真錯：
   station-1.md 的強制揭露段把「至少 50 個不同的人」標成「（第 5 章）」，
   而 fifty-people-threshold.md 的卡頭寫「來源: Ch9」。
   那一段是 skill 裡**規定必須講**的一段，而它引的章節是錯的。

   更糟的是，它說另一個數字在「另一處」——查下去兩個數字**都在 Ch9**。
   所以不只章節標錯，「書在兩個地方給了不同數字」這個敘述本身也不對：
   是同一章裡就給了兩個。

**寫法**：skill 裡標章節，要寫成 (`卡名`，ChN) 或 (`卡名`, ChN)。
只寫「（第 5 章）」沒有卡名的，機器查不了，也違反 SKILL.md 的第四關
（說得出是哪一張卡），所以這一關也會把它找出來當提示。
"""
import glob, os, re, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok = bad = 0

def t(name, passed, detail=""):
    global ok, bad
    print(f"  {'✓' if passed else '✗'} {name}" + (f"  {detail}" if detail else ""))
    if passed: ok += 1
    else: bad += 1

print("┌─ skill 引卡時標的章節，跟卡頭對不對得上")

# 卡頭：<!-- 來源: Ch9 六階段獲利路徑 -->　可能一張卡跨多章
src = {}
for f in glob.glob(os.path.join(R, "books", "*", ".cangjie/capabilities/cards/*.md")):
    head = open(f, encoding="utf-8").read()[:600]
    m = re.search(r"<!--\s*來源:\s*(.+?)-->", head)
    if m:
        src[os.path.basename(f)[:-3]] = set(re.findall(r"Ch\s*(\d+)", m.group(1)))

if not src:
    t("掃得到卡頭的「來源」", False, "一張都沒有——卡頭格式可能變了，這一關等於沒測")
else:
    print(f"  ⓘ {len(src)} 張卡有來源章節")
    skill_files = [f for f in glob.glob(os.path.join(R, "skills", "*", "**", "*.md"), recursive=True)
                   if "/_" not in f and not os.path.basename(os.path.dirname(f)).startswith("_")]
    # (`卡名`，Ch9) / (`卡名`, Ch 9) / （`卡名`，第 9 章）
    CITE = re.compile(r"[（(]\s*`([a-z][a-z0-9-]{3,})`\s*[，,、]\s*(?:Ch\s*(\d+)|第\s*(\d+)\s*章)")
    checked = 0
    for f in sorted(skill_files):
        rel = os.path.relpath(f, R)
        for slug, ch1, ch2 in CITE.findall(open(f, encoding="utf-8").read()):
            ch = ch1 or ch2
            checked += 1
            if slug not in src:
                t(f"{rel} 引的 `{slug}` 找得到卡", False, "卡不存在，或名字拼錯")
            else:
                t(f"{rel} 引 `{slug}` 標 Ch{ch}", ch in src[slug],
                  "" if ch in src[slug] else f"卡頭寫的是 Ch{'/Ch'.join(sorted(src[slug]))}")
    if checked == 0:
        t("skill 裡有可查的章節標註", False,
          "一個都沒有。還沒寫就是這樣，但不要把它讀成『章節都對』")

    # 提示：標了章節卻沒附卡名的地方（機器查不了，也違反第四關）
    BARE = re.compile(r"[（(]\s*(?:Ch\s*\d+|第\s*\d+\s*章)\s*[）)]")
    bare_hits = [(os.path.relpath(f, R), n)
                 for f in sorted(skill_files)
                 for n, line in enumerate(open(f, encoding="utf-8"), 1)
                 if BARE.search(line) and "`" not in line]
    if bare_hits:
        print(f"  ⓘ 標了章節但沒附卡名（查不了，也違反第四關）："
              + "、".join(f"{p}:{n}" for p, n in bare_hits[:6]))

print(f"\n★ 引卡章節：{ok} 過、{bad} 不過")
sys.exit(1 if bad else 0)
