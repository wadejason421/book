#!/usr/bin/env python3
"""把每張卡的限制抽出來，生成一份限制總表。

為什麼要這支：2026-12-31 的實測發現，限制寫在卡裡、顧問讀得到，
卻還是被漏掉（同一張卡同一個錯犯了兩次）。查過資料：不是 context 放不下
（卡只有 3000 字），是注意力被稀釋，而且位置效應的證據三家說法打架。
唯一一致的建議是「把規則拿到模型外面強制執行」，所以改成由程式抽出來，
不靠顧問自己去卡裡翻。

抽哪些：
  B 段  整段（那一段的定義就是限制）
  E 段  祈使型限制（「你只能⋯」「不可跳」「一次只⋯」）——
        不抽判準題目裡的「不能」（例如「錯了可以修嗎？不能修 → 紅線區」），
        那是判準的內容不是使用限制
  A2 段 末尾的使用條件

用法：python3 .claude/skills/make-skill/scripts/extract-limits.py <卡的目錄> <輸出檔>
"""
import sys, os, re, glob

# E 段的祈使型限制。2026-12-31 驗過：寬鬆版掃 53 張中 44 張，大多是誤報
# （「不可逆」是判準內容、「AI 不可以做」是表格欄位）。縮到這組後 9 張，
# 逐張確認 6 張是真的。新書進來時要回頭看這組夠不夠。
# B 段裡「擋人」的那幾條：說這張卡不該用在誰身上、會誤判誰。
# 不含「素材限制」「數字沒依據」「這是我們的操作化」——那些是出處註記。
BLOCKING = re.compile(r"(不適用|誤殺|判不準|接不住|只測|不要拿來|會誤判|不能用在)")

# 🔴 範圍偵測（2027-01-01 加）：一條限制是擋整張卡，還是只擋它的某一條？
# 加這個的理由：實測抓到顧問把「訊號 3 會誤殺、訊號 4 不適用」讀成
# 「整張卡不適用」，於是把整張丟掉——而那張卡裡唯一幫得上他的那一條，
# 正好不在排除清單裡。查到的文獻（ContextCov）說這是抽取限制的典型失敗：
# 「抽出一條限制卻不帶它的上下文，會把規則套到錯的對象上」，
# 修法是把每條改寫成自帶範圍的句子。所以這裡偵測「有沒有指名某一條」。
# 寫成通則而不是寫死「訊號」：任何書的卡都可能用題、關、站、層來編號。
# 🔴 第一版誤報一次（2027-01-01）：`second-curve-paths` 的「第一條線還沒穩定」
# 被當成指名了卡的第一條，但那是業務線，是內容裡的名詞。
# 分法：真的在指卡裡某一條的寫法，後面會接「這一條失效」的話
#（「會誤殺」「不適用」「無對象」「判不準」「跑不出來」），
# 而內容裡的名詞後面接的是狀態描述（「還沒穩定的階段」）。
SCOPED = re.compile(
    r"((訊號|題|關|站|層|項|步|格|問|檢核)\s*[一二三四五1-9]"
    r"|第\s*[一二三四五1-9]\s*(個|題|關|站|層|項|步|檢核))"
    r"[^，。\n]{0,10}(會誤殺|不適用|無對象|判不準|跑不出來|用不了|失效|沒有對象)")

# 🔴 2027-01-02 加：擋掉幾條之後，剩下哪幾條要跑？
# 加這個的理由，是前一版只修了一半：表上標了「逐條排除」之後，顧問確實
# 不再把整張卡丟掉（實測那張卡過關了），但宣告「其餘幾條照樣成立」之後
# **一條都沒真的跑**——裁判說「把排除得嚴謹做成了什麼都不判」，而求助者
# 因此拿不到那張卡唯一能給他的處置。所以光標「不是整張」不夠，
# 要把剩下哪幾條算出來寫在表上，讓它沒有含混過去的餘地。
UNIT = r"(?:訊號|題|關|站|層|項|步|格|問|檢核)"
_CJK = {"一": "1", "二": "2", "三": "3", "四": "4", "五": "5", "六": "6", "七": "7"}
_num = lambda s: _CJK.get(s, s)
_FAIL = r"(?:會誤殺|不適用|無對象|判不準|跑不出來|用不了|失效|沒有對象)"
# 指名某一條失效（＝那一條不能用）。兩種寫法：「訊號 3 會誤殺」「第 3 個檢核無對象」
BLOCKED_ITEM = re.compile(rf"{UNIT}\s*([0-9一二三四五])[^，。\n]{{0,10}}{_FAIL}"
                          rf"|第\s*([0-9一二三四五])\s*(?:個)?{UNIT}[^，。\n]{{0,10}}{_FAIL}")
# 🔴 跟上面不同：「會誤判」是警告不是排除——那一條還是要跑，只是要附警語。
# （`five-stop-signals` 的「第 5 個訊號會誤判」寫在 B 段頂層，不在「不適用」底下。）
WARNED_ITEM = re.compile(rf"{UNIT}\s*([0-9一二三四五])[^，。\n]{{0,6}}會誤判"
                         rf"|第\s*([0-9一二三四五])\s*(?:個)?{UNIT}[^，。\n]{{0,6}}會誤判")

def _nums(rx, text):
    return {_num(g) for m in rx.finditer(text) for g in m.groups()
            if g and g in "0123456789一二三四五"}

def card_items(body):
    """這張卡一共有幾條？看 E 段（或 I 段）第一欄是編號的那張表。
    回 (單位詞, [編號])。找不到就回 (None, [])——那種卡沒有「條」可以算。"""
    for letter in ("E", "I"):
        for tbl in re.findall(r"(?:^\|.*$\n)+", section(body, letter), re.M):
            rows = [r for r in tbl.splitlines() if r.startswith("|")]
            if not rows or not re.match(rf"\|\s*{UNIT}\s*\|", rows[0]):
                continue
            unit = re.match(r"\|\s*(\S+)", rows[0])[1]
            nums = [c[1] for r in rows[2:]
                    if (c := re.match(r"\|\s*([0-9一二三四五六七]+)\b", r))]
            if len(nums) >= 3:
                return unit, [_num(n) for n in nums]
    return None, []

# 表格裡的動作約束。比 IMPERATIVE 窄：只收「怎麼做」的限制，
# 不收判準題目答案欄裡的「不能」（那是條件，不是限制）。
IN_TABLE = re.compile(r"(一次只|不能再改|不可跳|只能給|最多只|不准)")

IMPERATIVE = re.compile(
    r"(你只能|不能補充|不可跳|不准|不能再改|這一步不能|一次只|最多只)")

def section(body, letter):
    """抽某一段。段落標題長得像 "## E — 執行"，下一個 "## 大寫字母" 就是下一段。"""
    m = re.search(rf"^## {re.escape(letter)}\b.*$", body, re.M)
    if not m:
        return ""
    rest = body[m.end():]
    nxt = re.search(r"^## [A-Z]", rest, re.M)
    return rest[:nxt.start()] if nxt else rest

def main(cards_dir, out_path):
    rows, n_b, n_e, n_a2 = [], 0, 0, 0
    for path in sorted(glob.glob(os.path.join(cards_dir, "*.md"))):
        slug = os.path.basename(path)[:-3]
        body = open(path, encoding="utf-8").read()

        # B 段只抽「擋人」的那幾條。整段抽會把「素材限制：二手整理稿」
        # 「這個數字沒依據」也收進來——那些是出處的註記，不是使用限制。
        # 2026-12-31：第一版整段抽，產出 784 行，等於把 53 張卡的 B 段複製一遍，
        # 又回到「太長會被稀釋」的老問題。
        b_lines, keep = [], False
        for l in section(body, "B").splitlines():
            if "E 段還有一條限制" in l:        # 我們自己加的指路，內容從 E 段重抽
                continue
            # 只有頂層項目（"1." "- " 貼齊左邊）重新判斷；縮排的子項跟著父項。
            # 2026-12-31：第一版子項也重判，「不適用：」底下的細項被砍掉一半。
            if re.match(r"^(\d+\.|[-*] )", l):
                keep = bool(BLOCKING.search(l))
            if keep and l.strip():
                b_lines.append(l.rstrip())

        # 表格行要分兩種：判準題目（「錯了可以修嗎？| 不能修 → 紅線區」——
        # 「不能」在答案欄，是條件）vs 動作約束（「可以加碼，但一次只加一個維度」）。
        # 2026-12-31：第一版一律排除表格行，漏掉三張（限制就寫在表格裡）。
        # 所以表格行用更窄的一組字：只留描述「怎麼做」的約束。
        e_lines = []
        for l in section(body, "E").splitlines():
            t = l.strip()
            if not t:
                continue
            if t.startswith("|"):
                if IN_TABLE.search(t):
                    e_lines.append(re.sub(r"^\|?\s*|\s*\|?$", "", t).replace("|", "　→　"))
            elif IMPERATIVE.search(t):
                e_lines.append(t)
        a2 = section(body, "A2").strip().splitlines()
        a2_cond = [l.strip() for l in a2
                   if re.search(r"(使用條件|什麼時候不要|前提是|除非|不要用在)", l)]

        b = "\n".join(b_lines).strip()
        if not (b or e_lines or a2_cond):
            continue
        # 🔴 範圍：這張卡的排除是擋整張，還是只擋它的某幾條？
        # 判法：看「不適用」底下那些子項，是不是每一條都指名了某一條
        #（「訊號 3 會誤殺」「訊號 4 不適用」）。全都指名 → 逐條排除。
        subs = [l for l in b_lines if re.match(r"^\s+[-*] ", l)]
        per_item = bool(subs) and all(SCOPED.search(l) for l in subs)
        # 🔴 逐條排除的卡，算出「擋了哪幾條、剩下哪幾條要跑」。
        # 算不出來（卡裡沒有編號的條）就留空，表上不寫——寧可不寫也不要寫錯。
        unit, items = card_items(body)
        bsec = section(body, "B")
        blocked = sorted(_nums(BLOCKED_ITEM, bsec) & set(items), key=int)
        warned = sorted(_nums(WARNED_ITEM, bsec) & set(items), key=int)
        remain = [i for i in items if i not in blocked] if blocked else []
        scope = (unit, items, blocked, warned, remain) if remain else None
        n_b += bool(b); n_e += bool(e_lines); n_a2 += bool(a2_cond)
        rows.append((slug, b, e_lines, a2_cond, per_item, scope))

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("# 限制總表（程式產生，不要手改）\n\n")
        f.write("由 `.claude/skills/make-skill/scripts/extract-limits.py` 從卡抽出來。\n")
        f.write("卡改了就重跑一次。`test/limits.py` 會對帳。\n\n")
        f.write("🔴 **用任何一張卡之前，先在這裡查它。**\n")
        f.write("這份表存在的理由：限制寫在卡裡是讀得到的，但實測證明會被漏掉——\n")
        f.write("同一張卡同一條限制漏過兩次。所以把它們抽出來放在一起，不要靠翻卡。\n\n")
        f.write(f"**{len(rows)} 張卡有限制**　·　"
                f"B 段 {n_b} 張　·　E 段祈使型 {n_e} 張　·　A2 使用條件 {n_a2} 張\n\n")
        # 索引：這份表是拿來「查」的，不是拿來「讀」的。
        # 顧問一次只用 3–5 張卡，要能一眼找到它們。
        hot = [r for r in rows if r[2]]
        if hot:
            f.write("## 🔴 這幾張的限制藏在 E 段，查 B 段查不到\n\n")
            for slug, _, e_lines, _, _, _ in hot:
                f.write(f"- **`{slug}`**：{e_lines[0][:60]}\n")
            f.write("\n")
        f.write("## 全部\n\n")
        f.write("　".join(f"`{r[0]}`" for r in rows) + "\n\n")
        scoped = [r for r in rows if r[4] or r[5]]
        if scoped:
            f.write("## 🔴 這幾張是「逐條排除」：擋掉幾條之後，剩下的你要跑完\n\n")
            f.write("它們的排除條款各自指名了卡裡的某一條（某個訊號、某一題）。\n")
            f.write("對上了只表示**那一條**不能用。\n\n")
            f.write("🔴 **排除完之後要做的事**：把**剩下哪幾條**明寫出來，**逐條給結果**。\n")
            f.write("寫「其餘幾條照樣成立」然後換下一段，等於一條都沒跑——\n")
            f.write("實測就是這樣漏掉一張卡唯一能給那個人的處置。\n\n")
            for slug, _, _, _, _, sc in scoped:
                if sc:
                    unit, items, blocked, warned, remain = sc
                    line = (f"- **`{slug}`**（共 {len(items)} 條）："
                            f"可能被擋 {unit} {'、'.join(blocked)}　→　"
                            f"🔴 **剩下要跑完：{unit} {'、'.join(remain)}**")
                    if warned:
                        line += f"（{unit} {'、'.join(warned)} 要附 B 段的誤判警語）"
                    f.write(line + "\n")
                else:
                    f.write(f"- `{slug}`（排除指名到條，剩下幾條算不出來，回卡裡數）\n")
            f.write("\n")
        f.write("## 🔴 一張卡不適用 ≠ 這整套方法沒有\n\n")
        f.write("一張卡擋住，能說的是「**這張卡**接不住你這件事」。\n")
        f.write("要說「這整套方法沒有」，得先去 `domains/<領域>/coverage.md` 查，\n")
        f.write("那裡登記的缺口才算。查不到就不要往上放大——\n")
        f.write("實測：三張卡各自擋住，回答寫成「你真正需要的那件事它什麼都沒有」，\n")
        f.write("而那個缺口在 `coverage.md` 裡根本沒登記。\n\n")
        f.write("---\n\n")
        for slug, b, e_lines, a2_cond, per_item, scope in rows:
            f.write(f"## `{slug}`\n\n")
            if scope:
                unit, items, blocked, warned, remain = scope
                f.write(f"> 🔴 **逐條排除**（這張卡共 {len(items)} 條）："
                        "下面的排除條款指的是某幾條，**不是整張卡不適用**。\n>\n")
                f.write(f"> | 可能被擋 | {unit} {'、'.join(blocked)} |\n> |---|---|\n")
                f.write(f"> | 🔴 **剩下這幾條你要跑完** | "
                        f"**{unit} {'、'.join(remain)}** |\n")
                if warned:
                    f.write(f"> | 要附警語才能給 | {unit} {'、'.join(warned)}"
                            "（B 段說它會誤判，**但還是要跑**） |\n")
                f.write(">\n> 🔴 **逐條給結果**：跑完每一條都要說「這一條對上沒有」，"
                        "不要只寫「其餘照樣成立」。\n\n")
            elif per_item:
                f.write("> 🔴 **逐條排除**：下面的排除條款指的是卡裡的某幾條，"
                        "**不是整張卡不適用**。剩下幾條回卡裡數，逐條跑完。\n\n")
            if e_lines:
                f.write("🔴 **E 段的限制**（查 B 段查不到，最容易漏）\n\n")
                for l in e_lines:
                    f.write(f"- {l.lstrip('-* ')}\n")
                f.write("\n")
            if a2_cond:
                f.write("**A2 的使用條件**\n\n")
                for l in a2_cond:
                    f.write(f"- {l.lstrip('-* ')}\n")
                f.write("\n")
            if b:
                f.write("**B 段**\n\n")
                f.write("\n".join("> " + l if l.strip() else ">" for l in b.splitlines()))
                f.write("\n\n")
            f.write("---\n\n")
    print(f"✓ {len(rows)} 張卡寫進 {out_path}")
    print(f"  B 段 {n_b}　E 段祈使型 {n_e}　A2 使用條件 {n_a2}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
