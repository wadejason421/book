#!/usr/bin/env python3
"""CLAUDE.md 的八條不可違反——能自動測的都在這裡。

這支是中心主旨的守門員。改任何東西之前跑一次，改完再跑一次。
不綁任何一本書或任何一個領域：有幾本書、幾個領域就測幾個。
"""
import os, re, sys, yaml

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok, bad = [], []

def t(name, passed, detail=""):
    (ok if passed else bad).append(f"{name}{'  ' + detail if detail else ''}")

def read(p):
    with open(os.path.join(R, p), encoding="utf-8") as f: return f.read()

def ls(p):
    d = os.path.join(R, p)
    return sorted(os.listdir(d)) if os.path.isdir(d) else []

books   = [b for b in ls("books") if not b.startswith("_")
           and os.path.isfile(os.path.join(R, "books", b, "README.md"))]
domains = [d for d in ls("domains")
           if os.path.isfile(os.path.join(R, "domains", d, "domain.yaml"))]

# 規則 1 — 不要憑記憶蒸餾：每張卡都要有來源註記
no_src = [f"{b}/{f}" for b in books
          for f in ls(f"books/{b}/.cangjie/capabilities/cards") if f.endswith(".md")
          and "來源" not in read(f"books/{b}/.cangjie/capabilities/cards/{f}")[:400]]
t("規則 1  每張卡都有來源註記", not no_src, " ".join(no_src[:3]))

# 規則 2 — 投影片不准超出素材：被淘汰的標題不准出現在 deck/
leaked = []
for b in books:
    rej, deck = f"books/{b}/archive/rejected", f"books/{b}/deck/slides"
    if not os.path.isdir(os.path.join(R, rej)) or not os.path.isdir(os.path.join(R, deck)):
        continue
    deck_txt = "\n".join(read(f"{deck}/{f}") for f in ls(deck))
    for f in ls(rej):
        if not f.endswith(".md") or f == "README.md": continue
        m = re.search(r"^#\s+(.+)$", read(f"{rej}/{f}"), re.M)
        if m and m.group(1).strip() in deck_txt:
            leaked.append(f"{b}: {m.group(1).strip()}")
t("規則 2  淘汰的內容沒有回到投影片", not leaked, "; ".join(leaked))

# 規則 3 — 不要改使用者的原料：source/ 要被 .gitignore 擋住
t("規則 3  source/ 不進版控",
  bool(re.search(r"books/\*+/source/", read(".gitignore"))) if os.path.isfile(os.path.join(R, ".gitignore")) else False)

# 規則 4 — 能力卡要可追溯：每個 capability 指得回 books/ 的卡
untraceable = []
for d in domains:
    y = yaml.safe_load(read(f"domains/{d}/domain.yaml"))
    for c in y.get("capabilities", []):
        slug = c["id"].split(".")[-1]
        if not os.path.isfile(os.path.join(R, f"books/{c['from']}/.cangjie/capabilities/cards/{slug}.md")):
            untraceable.append(f"{d}: {c['id']}")
t("規則 4  每張卡都指得回 books/", not untraceable, "; ".join(untraceable[:3]))

# 規則 5 — 缺口要誠實：coverage.md 要有四種缺口
GAPS = ["claimed-not-covered", "card-orphan", "single-source", "conflict"]
for d in domains:
    p = f"domains/{d}/coverage.md"
    cov = read(p) if os.path.isfile(os.path.join(R, p)) else ""
    miss = [g for g in GAPS if g not in cov]
    t(f"規則 5  {d} 的四種缺口都有記", not miss, " ".join(miss))

# 規則 6 — 衝突要保留：要有記衝突的地方（第二本書進來才測得到真衝突）
for d in domains:
    t(f"規則 6  {d} 有記衝突的欄位", "conflict" in read(f"domains/{d}/coverage.md"))

# 規則 7 — _inbox 不納入組裝
inbox = [d for d in domains if "_inbox" in read(f"domains/{d}/domain.yaml")]
t("規則 7  _inbox 沒有被組裝進來", not inbox, " ".join(inbox))

# 規則 8 — 任務不預先畫定：每個 job 要有 from，且不准有 out_of_scope
for d in domains:
    y = yaml.safe_load(read(f"domains/{d}/domain.yaml"))
    no_from = [j["id"] for j in y.get("jobs", []) if "from" not in j]
    t(f"規則 8  {d} 每個任務都有 from", not no_from, " ".join(no_from))
    t(f"規則 8  {d} 沒有 out_of_scope", "out_of_scope" not in y)

for s in ok:  print(f"  ✓ {s}")
for s in bad: print(f"  ✗ {s}")
print(f"\n★ 規則：{len(ok)} 過" + (f"、{len(bad)} 不過\n" if bad else "、0 不過\n"))
sys.exit(1 if bad else 0)
