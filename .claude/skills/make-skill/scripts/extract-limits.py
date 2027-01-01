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
        n_b += bool(b); n_e += bool(e_lines); n_a2 += bool(a2_cond)
        rows.append((slug, b, e_lines, a2_cond))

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
            for slug, _, e_lines, _ in hot:
                f.write(f"- **`{slug}`**：{e_lines[0][:60]}\n")
            f.write("\n")
        f.write("## 全部\n\n")
        f.write("　".join(f"`{r[0]}`" for r in rows) + "\n\n---\n\n")
        for slug, b, e_lines, a2_cond in rows:
            f.write(f"## `{slug}`\n\n")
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
