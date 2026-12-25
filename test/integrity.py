#!/usr/bin/env python3
"""檔案之間對不對：死連結、孤兒卡、正副本、對話層有沒有編造。

規則測的是「有沒有違反中心主旨」，這支測的是「東西有沒有對上」。
一樣不綁任何一本書或領域。
"""
import os, re, sys, glob, filecmp, yaml

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok, bad = [], []
def t(name, passed, detail=""):
    (ok if passed else bad).append(f"{name}{'  ' + detail if detail else ''}")
def read(p):
    with open(p, encoding="utf-8") as f: return f.read()

skills  = [d for d in glob.glob(os.path.join(R, "skills", "*")) if os.path.isfile(os.path.join(d, "SKILL.md"))]
books   = [d for d in glob.glob(os.path.join(R, "books", "*")) if os.path.isfile(os.path.join(d, "README.md"))]

# 卡的六段
SEGS = ["## R", "## I", "## A1", "## A2", "## E", "## B"]
for b in books:
    cards = glob.glob(os.path.join(b, ".cangjie/capabilities/cards/*.md"))
    miss = [os.path.basename(c) for c in cards
            if any(s not in read(c) for s in SEGS)]
    if cards: t(f"{os.path.basename(b)} 的卡六段完整", not miss, " ".join(miss[:3]))

for s in skills:
    name = os.path.basename(s)
    skill_md = read(os.path.join(s, "SKILL.md"))
    card_dir = os.path.join(s, "references", "capabilities")
    cards = {os.path.basename(c)[:-3] for c in glob.glob(os.path.join(card_dir, "*.md"))}

    # frontmatter 只有 name 與 description
    fm = re.match(r"^---\n(.*?)\n---", skill_md, re.S)
    keys = set(re.findall(r"^([a-z_]+):", fm.group(1), re.M)) if fm else set()
    t(f"{name}/SKILL.md frontmatter 只有 name+description", keys == {"name", "description"}, " ".join(sorted(keys)))

    # 本體 500 行內
    t(f"{name}/SKILL.md 在 500 行內", len(skill_md.splitlines()) <= 500, f"{len(skill_md.splitlines())} 行")

    # 對話層與 SKILL.md 提到的卡，檔案都在
    texts = [skill_md] + [read(f) for f in glob.glob(os.path.join(s, "references", "*.md"))]
    named = {m for txt in texts for m in re.findall(r"`([a-z][a-z0-9-]{3,})`", txt)
             if "-" in m and not m.endswith((".md", ".yaml", ".js"))}
    SKIP = {"source-faithful", "needs-review", "claimed-not-covered", "single-source",
            "card-orphan", "ai-solo-company", "check-dialog", "make-skill", "book-deck", "add-book"}
    dead = sorted(n for n in named - cards - SKIP)
    t(f"{name} 沒有死連結", not dead, " ".join(dead))

    # 孤兒卡：每張卡都叫得到
    all_txt = "\n".join(texts)
    orphan = sorted(c for c in cards if c not in all_txt)
    t(f"{name} 沒有孤兒卡", not orphan, " ".join(orphan))

    # 正副本同步
    diff = []
    for c in sorted(cards):
        src = glob.glob(os.path.join(R, "books", "*", ".cangjie/capabilities/cards", f"{c}.md"))
        if not src: diff.append(f"{c}(正本不存在)")
        elif not filecmp.cmp(os.path.join(card_dir, f"{c}.md"), src[0], shallow=False): diff.append(c)
    t(f"{name} 卡的正副本同步", not diff, " ".join(diff[:3]))

    # 對話層有沒有編造數字 —— 最重要的一項
    conv_p = os.path.join(s, "references", "conversation.md")
    if os.path.isfile(conv_p):
        conv = read(conv_p)
        card_txt = "\n".join(read(os.path.join(card_dir, f"{c}.md")) for c in cards)
        # 抓「數字＋單位」，如 30 秒 / 5 次 / 8 個 / 14 天
        nums = {f"{n}{u}" for n, u in re.findall(r"(\d+)\s*(秒|分鐘|小時|天|週|個月|次|成|%)", conv)}
        made_up = sorted(n for n in nums
                         if not re.search(re.escape(n[:-len(re.sub(r'\d','',n))]) + r"\s*" + re.sub(r'\d','',n), card_txt))
        t(f"{name} 對話層的數字都在卡裡找得到", not made_up, " ".join(made_up))

# 說明文件的相對連結
docs = glob.glob(os.path.join(R, "docs", "**", "*.md"), recursive=True) + \
       [os.path.join(R, "README.md"), os.path.join(R, "CLAUDE.md")]
dead_links = []
for f in docs:
    if "/reviews/2026-12-21" in f or "/reviews/2026-12-22" in f: continue   # 歷史紀錄，內文不改
    for m in re.findall(r"\[[^\]]*\]\(([^)#:]+)\)", read(f)):
        if m.startswith(("http", "mailto")): continue
        if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), m))):
            dead_links.append(f"{os.path.relpath(f, R)} → {m}")
t("說明文件沒有死連結", not dead_links, "; ".join(dead_links[:3]))

for s in ok:  print(f"  ✓ {s}")
for s in bad: print(f"  ✗ {s}")
print(f"\n★ 一致性：{len(ok)} 過、{len(bad)} 不過\n")
sys.exit(1 if bad else 0)
