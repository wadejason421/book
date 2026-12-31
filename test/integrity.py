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
    # 🔴 2026-12-29 改成通用：卡在哪有兩種做法，兩種都要支援。
    #   (a) skill 自己帶一份副本 references/capabilities/ —— 第一版的做法
    #   (b) 不複製，卡留在 books/ 由 domain.yaml 接 —— V3 的做法
    # 原本寫死 (a)，V3 一進來整組檢查就變成「每張卡都是死連結」（53 個誤報）。
    card_dir = os.path.join(s, "references", "capabilities")
    has_copy = os.path.isdir(card_dir)
    if has_copy:
        card_files = {os.path.basename(c)[:-3]: c for c in glob.glob(os.path.join(card_dir, "*.md"))}
    else:
        card_files = {os.path.basename(c)[:-3]: c
                      for c in glob.glob(os.path.join(R, "books", "*", ".cangjie/capabilities/cards/*.md"))}
    cards = set(card_files)
    # 任務 id 長得跟卡名一樣（kebab-case），不是死連結
    jobs = set()
    for y in glob.glob(os.path.join(R, "domains", "*", "domain.yaml")):
        jobs |= set(re.findall(r"^\s*-\s+id:\s*([a-z][a-z0-9-]+)\s*$", read(y), re.M))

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
    dead = sorted(n for n in named - cards - SKIP - jobs)
    t(f"{name} 沒有死連結", not dead, " ".join(dead))

    all_txt = "\n".join(texts)

    # 孤兒卡：這個領域接進來的卡，skill 都叫得到嗎
    #   有副本 → 副本裡的每一張；沒副本 → domain.yaml 接進來的每一張
    if has_copy:
        wired = cards
    else:
        wired = set()
        for y in glob.glob(os.path.join(R, "domains", "*", "domain.yaml")):
            wired |= {m.split(".")[-1] for m in re.findall(r"id:\s*(cap\.[a-z0-9.\-]+)", read(y))}
        wired &= cards
    # 🔴 要比對反引號引用，不是裸字串：卡名出現在註解或說明裡不算「叫得到」。
    # 反向測試發現的洞——把 `vpc-adversarial` 的反引號拿掉，原本的寫法照樣放行。
    orphan = sorted(c for c in wired if f"`{c}`" not in all_txt)
    t(f"{name} 沒有孤兒卡（接進來的卡都叫得到）", not orphan, " ".join(orphan[:6]))

    # 正副本同步 —— 只有 (a) 那種做法才有副本可比
    if has_copy:
        diff = []
        for c in sorted(cards):
            src = glob.glob(os.path.join(R, "books", "*", ".cangjie/capabilities/cards", f"{c}.md"))
            if not src: diff.append(f"{c}(正本不存在)")
            elif not filecmp.cmp(card_files[c], src[0], shallow=False): diff.append(c)
        t(f"{name} 卡的正副本同步", not diff, " ".join(diff[:3]))

    # 對話層有沒有編造數字 —— 最重要的一項
    # 🔴 原本只看 references/conversation.md（第一版的單檔結構）。
    # V3 把對話層拆成一關一檔，那支檢查就整個不跑了——這一項是最重要的一項，
    # 不跑等於沒有。現在掃 references/ 底下所有 .md。
    conv_files = [f for f in sorted(glob.glob(os.path.join(s, "references", "**", "*.md"), recursive=True))
                  if os.path.basename(f) != "README.md"]
    if conv_files:
        conv = "\n".join(read(f) for f in conv_files)
        used = sorted(c for c in cards if f"`{c}`" in conv)
        # 合法來源＝卡，加上這個領域自己的分流紀錄。skill 講自己的覆蓋狀況時
        # （「這一站書只掃到 17 條候選，5%」）引的是那些產物，不是卡。
        # 範圍只放到這三種檔名，不是「任何檔案」——放寬到那樣這項檢查就失效了。
        ledger = [f for f in glob.glob(os.path.join(R, "books", "*", ".cangjie", "*.md"))
                  if os.path.basename(f) in ("triage.md", "by-station.md", "BOOK_OVERVIEW.md")]
        card_txt = "\n".join([read(card_files[c]) for c in used] + [read(f) for f in ledger])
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

# ── 通用投影片不准塞單書的數字（CLAUDE.md：該通用的要通用）
#
# 🔴 docs/ 底下的投影片講的是「這個 repo 怎麼運作」，換一本書也要能用。
#    寫死某本書的卡數、書名、作者，換一本書就得整份重做。
#    （實際發生過：stages.html 的階段數字是照第一本書填的。）
#    例子可以留，但要標明是例子——跟 CLAUDE.md 對 skill 的要求同一條。
BOOK_SPECIFIC = re.compile(
    r"洪德明|一人公司經營學"
    r"|\b(?:53|26)\s*張(?!.{0,8}例)"
    r"|(?<![0-9])12\s*個?章節(?!.{0,8}例)")
# 🔴 範圍只有 docs/deck/：講「這個 repo 怎麼運作」的架構投影片，
#    換一本書也要能用，所以不准寫死某本書的卡數、書名、章數。
#
#    刻意不含的兩類（都誤報過，各一次）：
#    ・docs/reviews/      歷史審查紀錄，內文本來就在講第一本書
#    ・docs/deck-v3/      它的主題就是「V1 的 26 張 vs V3 的 53 張」，
#                         數字是內容本身，不是寫死的參數
generic_decks = [f for f in glob.glob(os.path.join(R, "docs", "deck", "**", "*.html"), recursive=True)
                 if "/archive/" not in f]
if not generic_decks:
    t("docs/deck/ 掃得到投影片", False, "一頁都沒有——路徑可能變了，這一關等於沒測")
else:
    hits = []
    for f in generic_decks:
        body = read(f)
        for m in BOOK_SPECIFIC.finditer(body):
            # 「例」「例如」「舉例」附近的放行（例子可以留，但要標明）
            around = body[max(0, m.start()-60):m.end()+60]
            if re.search(r"例如|舉例|以.{0,12}為例|〔例〕|（例）", around):
                continue
            hits.append(f"{os.path.relpath(f, R)}：「{m.group(0)}」")
    t(f"通用投影片沒有寫死單書的數字或書名（掃了 {len(generic_decks)} 頁）",
      not hits, "; ".join(hits[:4]))

# ── 宣稱做了，產物要在
#
# 🔴 CHANGELOG 和 README 會寫「加了 `test/xxx.py`」「新增 `references/yyy.md`」。
#    寫了而檔案不在，讀的人會以為有，而且下一次重編會照著那份清單走。
#    只查「加/新增/改成/補了」這類句型後面的路徑，避免把舉例的路徑也當真。
CLAIMED = re.compile(r"(?:新增|加了|補了|改成|寫進|做成|編進)[^。\n]{0,20}`([a-z0-9_./-]+\.(?:py|js|md|yaml|json|html|css|sh))`")
claim_files = [os.path.join(R, "README.md"), os.path.join(R, "CLAUDE.md")] + \
              glob.glob(os.path.join(R, "**", "CHANGELOG.md"), recursive=True) + \
              glob.glob(os.path.join(R, "*", "README.md")) + \
              glob.glob(os.path.join(R, "test", "README.md"))
missing = []
checked = 0
for f in sorted(set(claim_files)):
    if not os.path.exists(f) or "/_archive/" in f:
        continue
    for m in CLAIMED.finditer(read(f)):
        rel = m.group(1)
        checked += 1
        # 相對於 repo 根，或相對於這個檔自己的位置，有一個在就算數
        if not (os.path.exists(os.path.join(R, rel))
                or os.path.exists(os.path.join(os.path.dirname(f), rel))
                or glob.glob(os.path.join(R, "**", os.path.basename(rel)), recursive=True)):
            missing.append(f"{os.path.relpath(f, R)} 說有 {rel}")
t(f"說「做了某個檔」的地方，檔案真的在（查了 {checked} 處）",
  not missing, "; ".join(missing[:4]))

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
