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
# 2026-12-29 擴充範圍：原本只掃 docs/ 和根目錄，漏了產線各層自己的 README
#    （domains/、skills/、test/、verification/、books/<書>/）。
#    整理資料夾最容易做的事就是搬檔案，搬完忘記改連結，README 就變成死路。
# 🔴 出貨的 skill 不准叫 agent 去讀一個不存在的檔（2026-12-29 加）。
#    為什麼要查：skill 裝到別人電腦之後，repo 裡的檔案都不在了。
#    「照 `honesty.md` 的三句順序」這種句子，那邊根本沒有 honesty.md——
#    而且**不會報錯**：agent 默默跳過那一步，唯一的症狀是答得比平常差。
#    （業界兩個 linter 都把斷鏈列為 error：sqs-skills ST001-ST004、skill-lint。
#     它們的孤兒規則 ST005 自評誤報率 medium，所以這裡**只查斷鏈，不查孤兒**。）
for sf in glob.glob(os.path.join(R, "skills", "*", "**", "*.md"), recursive=True):
    base = os.path.join(R, os.path.relpath(sf, R).split(os.sep)[0],
                        os.path.relpath(sf, R).split(os.sep)[1])
    body = open(sf, encoding="utf-8").read()
    # 只抓「叫人去照著做」的引用：`檔名.md` 被反引號包住，且同句有照/見/依
    # 🔴 2026-12-29 補：原本只抓「照 `檔名.md`」這種句子，markdown 連結完全沒查。
    #    故意把 [x](references/limits.md) 改成不存在的檔 → 0 個 ✗，完全沒抓到。
    #    skill 裡的 markdown 連結斷掉，agent 一樣讀不到那個檔。
    for m in re.finditer(r"\]\((?!https?:)([^)#]+\.md)\)", body):
        rel = m.group(1).lstrip("./")
        if rel.startswith("../"):      # 指向 repo 的連結，由上面那段死連結檢查負責
            continue
        p_abs = os.path.join(os.path.dirname(sf), m.group(1))
        t(f"{os.path.relpath(sf, R)} 的連結 {m.group(1)} 真的在 skill 裡",
          os.path.exists(p_abs), "skill 裝出去之後這個檔不存在" if not os.path.exists(p_abs) else "")
    for m in re.finditer(r"[照見依按](?:本檔)?[^。\n]{0,12}`([a-z0-9_-]+\.md)`", body):
        tgt = m.group(1)
        hit = glob.glob(os.path.join(base, "**", tgt), recursive=True)
        t(f"{os.path.relpath(sf, R)} 叫 agent 讀的 {tgt} 真的在 skill 裡",
          bool(hit), "skill 裝出去之後這個檔不存在，agent 會默默跳過" if not hit else "")

docs = glob.glob(os.path.join(R, "docs", "**", "*.md"), recursive=True) + \
       glob.glob(os.path.join(R, "*", "README.md")) + \
       glob.glob(os.path.join(R, "books", "*", "README.md")) + \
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

# ── 🔴 2026-12-29（R10 裁判打出來的）：coverage.md 更正過的缺口，SKILL.md 要同步
#
#    真實傷害：coverage.md 2026-12-25 更正「行銷那一塊原本記成沒有節奏沒有判準，
#    查證後確認記錯了，有節奏也有判準」，但 SKILL.md 的停止條件沒跟著改
#    （到 2026-12-29 還寫著「行銷與生產管線 — 缺口。各只有一句原則與三個詞」）。
#    顧問讀的是 SKILL.md，於是對一個求助者說「這本書整塊沒有」。那個人因此不會去用
#    書裡其實有的三項信任施工、三個最小行銷動作和三題檢核。
#    這是 CLAUDE.md 第 5 條的反面：把一個已經撤回的過度宣稱留在出貨的 skill 裡。
#
#    ⓘ 不是 ✓/✗：第一版我寫成字串比對，而兩邊的措辭本來就不一樣
#    （coverage 寫「沒有節奏、沒有通路、沒有判準」，SKILL 寫「各只有一句原則與三個詞」），
#    所以它一個都抓不到——那就是「不會報錯的測試」，比沒有測試更糟。
#    真要判得準得讀懂兩段話說的是不是同一件事，機器判不了。
#    所以改成：把需要人工核對的那幾組列出來。
print()
print("┌─ 缺口聲明：coverage.md 更正過的，SKILL.md 要人工核對")
cov = open("domains/startup/coverage.md", encoding="utf-8").read()
# 🔴 2026-12-29：原本寫死 skills/startup/SKILL.md，V3 重做期間那個檔不存在，
#    測試整支 Traceback 掛掉——掛掉不等於報錯，後面的檢查全都沒跑。
#    改成：檔不在就說「還沒有出貨的 skill」，然後跳過這一段。
_sk = "skills/startup/SKILL.md"
if not os.path.exists(_sk):
    print(f"  ⓘ {_sk} 不存在，跳過缺口核對（重做期間是正常的）")
    sk_body = ""
else:
    sk_body = open(_sk, encoding="utf-8").read()
sk_stop = sk_body[sk_body.find("## 停止條件"):] if "## 停止條件" in sk_body else ""

retract_topics = []
for blk in re.findall(r"\|\s*\*\*([^*|]{2,20})\*\*\s*\|[^|]*\|([^|]*⚠️[^|]*(?:修正|再修)[^|]*)\|", cov):
    retract_topics.append(blk[0].strip())

if retract_topics:
    print(f"  ⓘ coverage.md 對這 {len(retract_topics)} 個主題發過更正，"
          f"SKILL.md 的停止條件要跟它一致：")
    for topic in retract_topics:
        hit = "有寫" if any(k in sk_stop for k in topic.replace("的", "")) else "沒寫"
        print(f"      「{topic}」→ SKILL.md 停止條件{hit}")
    print("      （2026-12-29 的教訓：coverage 撤回了「行銷沒有節奏判準」，")
    print("        SKILL.md 四天沒跟上，顧問照著對人說了一句不實的話）")
else:
    print("  ⓘ coverage.md 目前沒有標了「修正／再修」的主題")


print(f"\n★ 一致性：{len(ok)} 過、{len(bad)} 不過\n")
sys.exit(1 if bad else 0)
