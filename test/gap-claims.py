#!/usr/bin/env python3
"""skill 說「書沒有」的地方，要證明查過卡。

為什麼有這支測試（2026-12-31 加）：
  1.1.0 的五個案例裡，四個顧問告訴求助者「這套方法沒有教怎麼問」，
  而卡庫裡有四張卡帶著問法表。顧問沒有讀錯——
  skill 自己在五個地方寫死了「訪談怎麼開場、怎麼避免引導、怎麼問出真話——全書沒有」。

  更糟的是：我發現後手工 grep 去修，查了四個檔案，**漏掉第五個**
  （station-1.md），是再 grep 一次才抓到的。

  所以這不是「寫的時候小心一點」能解決的事，要機械查。

怎麼查（通用，不綁任何一本書的詞）：
  🔴 只掃「這一站接不住的地方」那一類小節——也就是**真的會傳給求助者**的缺口宣告。
  不掃給顧問看的規則（「不准只回『書裡沒有』就結束」那種），
  因為那些本來就要寫出這幾個字才說得清楚。

  第一版沒分這兩種，六處全部誤報（三檔回答規則、⚠️ 標記的處理方式、
  兩處正確的揭露）。CLAUDE.md：**誤報的測試比沒有測試更糟。**

  每一處宣告都必須在同一節內滿足其中一項：
    (a) 點名至少一張卡，說明是查過那張卡才這樣講的
    (b) 帶著 🔴 標記，明文寫出「不准說成什麼」
    (c) 指向另一個檔案的證據表（`見 xxx.md`）
    (d) 接了一個具體的替代做法（「能做的是⋯」）
  四項都沒有的，就是一句沒有依據的否定——報錯。

  🔴 這支測試不判斷缺口本身對不對（那要讀書）。
  它只要求：說「書沒有」之前，要留下查過的痕跡。
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
passed = failed = 0

def t(name, ok, detail=""):
    global passed, failed
    if ok:
        passed += 1
        print(f"  ✓ {name}")
    else:
        failed += 1
        print(f"  ✗ {name}")
        if detail:
            for line in detail.split("\n"):
                print(f"      {line}")

# 「書沒有」這類宣告的寫法（通用：不綁任何書的詞彙）
CLAIM = re.compile(
    r"(全書沒有|書沒有教|書沒有寫|書沒寫|書都沒有|素材沒有|沒有任何一張卡|"
    r"整本書沒有|書裡沒有|書完全沒有|一張卡都沒有)")

# 依據的四種形式
CARD   = re.compile(r"`[a-z0-9-]{4,}`")          # 點名了卡
GUARD  = re.compile(r"🔴\s*\*\*不准說")           # 明文寫了不准說成什麼
POINTS = re.compile(r"見\s*`?[\w/-]+\.md")        # 指向證據表
ALT    = re.compile(r"能做的是|可以用|改用|頂著")    # 接了具體的替代做法

# 🔴 只看這一類小節的標題：真的會傳給求助者的缺口宣告
GAP_SECTION = re.compile(r"^#{1,4}.*(接不住|缺口|沒有卡|撐不住|這一站.*沒有)", re.M)

def sections(text):
    """切成節：以 ## 或 --- 為界。一個宣告的依據要在同一節裡。"""
    parts, cur = [], []
    for line in text.split("\n"):
        if line.startswith("##") or line.strip() == "---":
            if cur:
                parts.append("\n".join(cur))
            cur = [line]
        else:
            cur.append(line)
    if cur:
        parts.append("\n".join(cur))
    return parts

def check(root_dir):
    """回傳 (查了幾個檔案, 找到幾處宣告, 沒有依據的清單)"""
    files = claims = 0
    naked = []
    for f in sorted(pathlib.Path(root_dir).rglob("*.md")):
        if "_archive" in str(f) or f.name == "CHANGELOG.md":
            continue   # CHANGELOG 是歷史記錄，當時的狀況不改
        files += 1
        text = f.read_text(encoding="utf-8")
        for sec in sections(text):
            # 🔴 只查缺口小節；規則小節本來就要寫出這幾個字
            if not GAP_SECTION.search(sec):
                continue
            for m in CLAIM.finditer(sec):
                claims += 1
                if not (CARD.search(sec) or GUARD.search(sec)
                        or POINTS.search(sec) or ALT.search(sec)):
                    line_no = text[:text.index(sec) + m.start()].count("\n") + 1
                    naked.append(f"{f.relative_to(ROOT)}:{line_no}  「{m.group(1)}」"
                                 f"附近沒有卡名、沒有🔴不准說、沒有指向證據表，也沒給替代做法")
    return files, claims, naked

print("★ 缺口宣告要有依據")
skills = ROOT / "skills"
if not skills.is_dir():
    t("skills/ 找得到", False, "沒有 skills/ 目錄")
else:
    files, claims, naked = check(skills)
    # 防呆：一個檔案都沒掃到，或一處宣告都沒找到 → 測試自己壞了
    t("掃到了 skill 檔案", files > 0, f"只掃到 {files} 個 .md")
    t("找得到「書沒有」這類宣告", claims > 0,
      "一處都沒找到——CLAIM 的寫法可能跟 skill 的用字對不上，\n"
      "這種情況下這支測試永遠會過，比沒有測試更糟")
    t(f"每一處宣告都有依據（共 {claims} 處）", not naked, "\n".join(naked))

print()
print(f"★ 缺口宣告：{passed} 過" + (f"　{failed} 不過" if failed else ""))
sys.exit(1 if failed else 0)
