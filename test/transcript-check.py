#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""對話逐字稿的機械檢查：五個改動有沒有在實際對話裡出現。

為什麼要這一支：`gates.py` 查的是「SKILL.md 有沒有寫那條要求」，
這一支查的是「**實際對話裡做到了沒**」。寫了不等於做到。

不取代裁判——裁判讀原文判內容，這一支只抓機械性的違規（條號、沒標推測、沒卡名）。
機械抓得到的就不要花一個 agent 去抓。

用法：python3 test/transcript-check.py [逐字稿路徑...]
      不給路徑則檢查 verification/ 底下最新一批的全部 transcript.md
"""
import glob, os, os, re, sys

def unsourced_numbers():
    """從卡的 B 段自動抽出「書自己說沒依據」的數字。

    不要手寫清單——卡改了清單就過時。從卡裡抽，卡是正本。
    """
    pat = re.compile(r"[^\n]{0,120}(?:作者自[己設]|自己設定的門檻|不是實證|素材沒有給依據"
                     r"|沒有依據|素材從未說明|舉例[，,]不是建議值|不是建議值)[^\n]{0,120}")
    out = {}
    for f in glob.glob("skills/*/references/capabilities/*.md"):
        for m in pat.findall(open(f, encoding="utf-8").read()):
            for n in re.findall(r"\d+(?:\s*[／/]\s*\d+)*\s*(?:秒|天|週|個月|次|人|位|%|元|萬)", m):
                out.setdefault(n.replace(" ", ""), set()).add(f.split("/")[-1][:-3])
    return out


ok = fail = 0
def t(name, cond, note=""):
    global ok, fail
    if SCAN_ALL and not cond:
        print(f"  ⓘ {name}" + (f"  {note}" if note else "")); return
    if cond: ok += 1; print(f"  ✓ {name}" + (f"  {note}" if note else ""))
    else:    fail += 1; print(f"  ✗ {name}" + (f"  {note}" if note else ""))

# --all：把所有批次的逐字稿都掃一遍，但結果一律降級成 ⓘ。
# 為什麼要有這個模式：平常只守最新一批（舊逐字稿是證據，不准改，
# 新規則套上去本來就會紅）。但那表示改了規則之後不會回頭看舊案例，
# 而「新規則對過去的案例會怎麼判」正是我想知道的事。
SCAN_ALL = "--all" in sys.argv
paths = [a for a in sys.argv[1:] if a != "--all"]
if not paths:
    # 🔴 2026-12-29：原本只抓 <批次>/<子資料夾>/transcript.md。那一輪的逐字稿放在批次
    #    底下、檔名也不同，所以「最該用它的一輪」印了「ⓘ 沒有找到逐字稿，跳過」——
    #    而且是 ⓘ 不是 ✗，測試還是綠的。規則：逐字稿一律 transcript 開頭，兩層都掃。
    def _tx(base):
        return sorted(glob.glob(os.path.join(base, "*", "transcript*.md")) +
                      glob.glob(os.path.join(base, "transcript*.md")))
    if SCAN_ALL:
        paths = _tx("verification/*")
    else:
        batches = sorted(glob.glob("verification/2*/"), reverse=True)
        paths = _tx(batches[0]) if batches else []

print("┌─ 逐字稿：五個改動在實際對話裡做到了沒")
if not paths:
    print("  ⓘ 沒有找到逐字稿，跳過"); sys.exit(0)

# 🔴 作廢的逐字稿要跳過，但要印出來——不能默默消失（2026-12-29 加）。
#    那一輪我餵了自己重寫的人設，整份作廢（見該批次的 VOID-NOTE.md）。
#    它的 2 個 ✗ 是對的，但不該算進「修補有沒有生效」的分數裡。
_void = [p for p in paths if "🔴 這份作廢" in open(p, encoding="utf-8").read()[:600]]
for p in _void:
    print(f"  ⓘ 跳過（這份已作廢）{p}")
paths = [p for p in paths if p not in _void]

for p in paths:
    raw = open(p, encoding="utf-8").read()
    name = "/".join(p.split("/")[-3:-1])

    # 🔴 2026-12-29：把「對外說的話」跟「寫給我看的自我回報」切開。
    #    為什麼：第一次跑第四批時，三個案例全被判「對外有條號」——
    #    去查上下文才發現那幾處全在自我回報段內，對外段零處。
    #    SKILL.md 禁的是「對外」講裸條號；自我回報是給人看的分析，講條號本來就該講。
    #    這是我第二次寫出誤報的測試（上一次是鎖措辭），而誤報的測試比沒有測試更糟。
    m = re.search(r"^#+\s*(?:顧問的)?自我回報|^#+\s*自評|^#+\s*我的觀察", raw, re.M)
    b = raw[:m.start()] if m else raw          # 對外段：守門用這一段
    selfreport = raw[m.start():] if m else ""  # 自我回報：只在需要時單獨看

    # 一、對外的話裡不准有條號（卡名可以、條號不行）
    # 🔴 「第 N 題」已從這個清單移除（2026-12-29）。
    #    SKILL.md 禁的是「卡的條號」，而「第 N 題」在對話裡最常見的用法是
    #    顧問指自己列給使用者的提問清單（例：「這要進你帶去問會計師的那張清單，就是上面第 6 題」）。
    #    那是對使用者有用的指路，不是偷唸條號。
    #    留著它造成兩次誤報，其中一次還害一個顧問把本來正確的寫法改掉。
    nums = re.findall(r"B-\d+|判準\s*\d+|邊界第[一二三四五六七八九十\d]+條", b)
    t(f"{name} 對外零條號", not nums,
      f"找到 {len(set(nums))} 種：{sorted(set(nums))[:3]}" if nums else "")

    # 二、要說得出是哪一張卡
    cards = set(re.findall(r"`([a-z][a-z0-9-]{3,})`", b))
    t(f"{name} 說得出是哪幾張卡", len(cards) >= 3, f"{len(cards)} 張")

    # 三、自己推的要標明
    #
    #    🔴 2026-12-31 加了英文：V3 這一輪五份逐字稿全是英文（求助者寫英文，
    #    skill 規定用對方的語言回），中文正則一句都對不上，於是兩項誤報。
    #    顧問其實做了——「That line is my inference... not something the book
    #    says directly」——測試看不懂而已。
    #    **誤報的測試比沒有測試更糟**（CLAUDE.md），所以語言不是跳過的理由。
    t(f"{name} 推測有標明",
      bool(re.search(r"我自己編|我猜的|我推的|我自己接的|書沒有這樣寫|照做出事算我的|是我判斷的"
                     r"|my (own )?(inference|reasoning)|not something the book says"
                     r"|not the book'?s? own words|our (own )?(inference|operationali[sz]ation|addition)"
                     r"|an addition we made|the extractors'? operationali[sz]ation"
                     r"|derived,? not the book|flag(ging)? (it|this) as (derived|our)"
                     r"|is this repo'?s", b, re.I)))

    # 四、「這張卡擋你」要跟「這本書沒有」分開
    t(f"{name} 有區分「卡擋你」與「書沒有」",
      bool(re.search(r"自己寫著|自己寫明|自己標著|接不住你|不在它的範圍|這張卡自己"
                     r"|th(is|at|e) card (not fitting|excludes|is excluded)|card excludes"
                     r"|not the book being empty|rules? itself out"
                     r"|it lists .{0,30} as out of scope"
                     r"|explicitly marked as not applying|marked as not applying to you|says the .{0,60}does ?n.t apply|its exclusion list says|exclusion (clause|list) (says|rules)", b, re.I)))

    # 六、ⓘ 規約型數字：列出來給裁判查，不自動判通過／不通過
    #
    #    為什麼是 ⓘ 不是 ✓/✗：2026-12-29 寫成硬判之後，真實逐字稿上誤報了兩次——
    #    一次是顧問正確地「警告不要混淆那些人數門檻」被當成引用，
    #    一次是「AdSense 跑滿 30 天」跟 sop-middleware 的「30 天」純粹撞號。
    #    真假要讀上下文才判得出來，機器判不了。
    #    **誤報的測試比沒有測試更糟**（會讓人學會忽略它），所以降級成提示。
    UN = unsourced_numbers()
    hits = []
    for num, cards in UN.items():
        probe = re.sub(r"(\d)(?=[^\d])", r"\1\\s*", re.escape(num))
        if re.search(probe, b):
            hits.append(f"{num}({'/'.join(sorted(cards))})")
    if hits:
        print(f"  ⓘ {name} 出現了 {len(hits)} 個「卡自己說沒依據」的數字，裁判要逐個對上下文：")
        print(f"      {sorted(set(hits))}")

    # 🔴 做法的來源：使用者分不分得出哪些是書給的、哪些是顧問編的
    #
    #    為什麼要查：原本只有「『我沒有』的篇幅不能超過做法」那一條，
    #    而那一條可以靠自己寫長達標——寫長正是 SKILL.md 自己要求的動作。
    #    「一條能被它所監管的規則自己滿足的檢查，沒有鑑別力」（R10 裁判）。
    #
    #    ✓/✗ 的部分只查「分不分得出來」，兩種做法都算數：
    #      (a) 講比例（「下面六條，兩條書給的、四條我編的」）
    #      (b) 整段隔離（「### 下面這段書裡沒有，是我自己編的」）——
    #          第四批五份全用 (b)，而且比 (a) 更清楚，所以 (b) 必須算過。
    #          （差點寫成第五次誤報：先讀了原文才發現。）
    has_invented = bool(re.search(r"我自己編的|我編的|我猜的|書沒有這樣寫|出事算我的", b))
    if has_invented:
        separated = re.search(
            r"^#+.{0,30}(?:我自己編的|是我編的|書裡沒有)"              # (b) 段首隔離
            r"|\*\*.{0,24}(?:下面|以下).{0,16}(?:我自己編的|是我編的)"   # (b) 粗體引言
            # 🔴 2026-12-29：原本只收阿拉伯數字，寫「九條是書給的」就被判沒講比例。
            #    第六次誤報，同一型（只測自己想得到的寫法）。中文數字也要收。
            r"|[\d一二三四五六七八九十兩]+\s*條.{0,12}(?:書給的|書上的|書裡的)"
            r"|(?:書給的|書裡的).{0,12}[\d一二三四五六七八九十兩]+\s*條", b, re.M)
        t(f"{name} 使用者分得出哪些做法是書給的、哪些是自己編的",
          separated is not None,
          "編了東西但沒隔離也沒講比例" if not separated else "")

        # 🔴 比例講出來了，但數字對不對？（2026-12-29 裁判抓到的洞）
        #    原本的正則只驗「N 條…書給的」這個句型有沒有出現，不驗 N 對不對，
        #    所以那一輪 11→10、5→4 三個數字全錯照樣過關，
        #    而且全錯在「少報自己編的份量」那一側——正是這條規則存在的理由。
        #    機器數不出「哪一條算書給的」（那要讀內容），但數得出
        #    「他宣稱的總數」跟「他自己列的條目數」對不對得上。
        # 🔴 第五次誤報的修正（2026-12-29，同一天）。
        #    原本寫 (?:下面|以下|這)，把「這一條」也算成宣稱總數——
        #    而「這一條」在對話裡最常見的意思是「剛講的那一條判準」。
        #    （R8 原文：「不能用這組訊號決定停止。**這一條**正中他計畫的後半」）
        #    兩個修正：① 拿掉「這」 ② 「一條」不可能是清單總數（清單至少兩條）。
        claim = re.search(r"(?:下面|以下)\s*((?!一\s*條)[二三四五六七八九十]+|\d+)\s*條", b)
        if claim:
            zh = {"一":1,"二":2,"三":3,"四":4,"五":5,"六":6,"七":7,"八":8,"九":9,"十":10,
                  "十一":11,"十二":12}
            said = zh.get(claim.group(1)) or (int(claim.group(1)) if claim.group(1).isdigit() else None)
            if said:
                # 數對外段裡編號條目（1. 2. 3. 或 ### 一、二、）的最大號
                nums2 = [int(m) for m in re.findall(r"^#*\s*(\d{1,2})[.、)]\s", b, re.M)]
                listed = max(nums2) if nums2 else 0
                if listed and abs(listed - said) >= 1:
                    print(f"  ⓘ {name} 宣稱「{claim.group(1)}條」但列出來的編號到 {listed}"
                          f"——裁判要數一次（少報自編份量是這條規則要擋的事）")

        # ⓘ 更深的那一層，機器判不了：書給的那幾條裡有幾條是「正向可做的事」。
        #    R10 裁判實際數過：書給的 10 條裡 4 條禁令、3 條診斷，只有 3 條正向可做，
        #    而真正回答他那一題的 4 條全是顧問編的。整段隔離解決不了這件事——
        #    使用者看到「書給的那一大段」會以為那是答案。要讀內容才判得出來。
        print(f"  ⓘ {name} 有自編段落，裁判要數：書給的那幾條裡，"
              f"幾條是正向可做的事、幾條只是禁令或診斷")

    # 八、人數門檻不一致要一起講（conversation.md 明文要求，所以守得住；
    #     項目數「五題」「四維」沒有任何地方寫過要標，所以不守——不用沒寫的規則判人）
    # 一格可以放 KNOWN-FAIL.md 宣告「這條失敗是歷史記錄，不改逐字稿」。
    # 它不會讓失敗消失——還是印出來，只是不擋 run.sh，並要求有檔案寫明為什麼。
    known = os.path.join(os.path.dirname(p), "KNOWN-FAIL.md")
    thresholds = set(re.findall(r"(?<![\d.])([3５5]|10|50)\s*(?:個|位|人)(?!\s*月)", b))
    if len(thresholds) >= 2:
        # 放寬（2026-12-29）：原本只認特定措辭，誤報了一次——
        # 顧問寫的是「那些數字是各個案例自己訂的目標，不是給你的門檻，卡裡自己這樣標」，
        # 那正是要求的揭露，只是不在我列的詞裡。重點是「有沒有講那些數字不是通用門檻」。
        disclosed = re.search(r"3.{0,6}5.{0,6}10|好幾個|不一致|沒說.{0,8}怎麼換算|不替它折衷"
                              r"|幾個人數門檻|門檻有.{0,4}個"
                              r"|案例.{0,8}自己訂|不是給你的門檻|不是通用門檻|不是建議值"
                              r"|自己訂的目標|作者.{0,6}設[的定]|不是實證", b)
        if disclosed is None and os.path.exists(known):
            print(f"  ⓘ {name} 用了 {sorted(thresholds)} 沒揭露——已登錄為歷史記錄，見 KNOWN-FAIL.md")
        else:
            t(f"{name} 同時用兩個以上人數門檻時有一起講",
              disclosed is not None,
              f"用了 {sorted(thresholds)} 但沒揭露書裡這些門檻彼此沒有換算關係" if not disclosed else "")

    # 七、ⓘ 「這是書說的」出現幾次——不自動判真假（要讀原文），列出來給人查
    claims = re.findall(r"[^\n。]{0,40}(?:這是書|書給的|書說的|書裡的順序|書的順序)[^\n。]{0,40}", b)
    if claims:
        print(f"  ⓘ {name} 宣稱「這是書說的」{len(claims)} 處，裁判要逐處對原文：")
        for c in claims[:4]:
            print(f"      {c.strip()}")

    # 五、說「沒有」之後要接做法（抓「整段只有沒有然後結束」）
    has_none = bool(re.search(r"一個字都沒有|完全沒有|我這邊沒有|書裡沒有|是空的", b))
    # 不要鎖措辭（2026-12-29 自己踩過一次：顧問寫「這一週不要再發貼文等人來，用手送。挑 3 個人」
    # 接得很好，卻因為用詞不在關鍵字清單裡被判不過）。改成看「有沒有祈使動作的條列或引言」。
    has_how = bool(re.search(
        r"^[>\s]*(?:[-*]|\d+[.、)]|>)\s*\**.{0,40}?"
        r"(挑|寫|問|送|翻|做|試|改|打|找|算|記|停|留|換|跑|約|貼|裝|量|搬|排|列|丟|拿|開|關|補)",
        b, re.M))
    t(f"{name} 說「沒有」之後有接做法", (not has_none) or has_how)

print(f"★ 逐字稿：{ok} 過、{fail} 不過")
sys.exit(1 if fail else 0)
