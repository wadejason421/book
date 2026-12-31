#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""卡的警語有沒有傳下去。

🔴 這支測試是 2026-12-31 加的，因為 V3 第一輪的五個裁判抓到同一件事：

    `pain-cost-test` 的 B 段最後一條寫著
    「🔴 這張卡不保證有效：篩掉假需求不等於找到真需求」，
    而三個用到這張卡的顧問**全部沒有把它傳給對方**，
    於是三個都下了卡無權支持的結論：
      ・「這是不是噱頭，由代價決定」
      ・「這是裝飾品」
      ・「一個答案回來是錢、責難或焦慮，那就是你的定位」

這不是三個顧問各自失誤。B 段的「不適用」（擋人用的）他們都讀了，
B 段的「不保證有效」（擋結論用的）全部漏掉——因為它在 B 段最後，
而 E 段的判準又很好用，讀到 E 段就夠回答了。

**所以這一關測的是：skill 裡拿這些卡做判定的地方，有沒有把「不保證」帶上。**
卡裡寫著不算，要編進 skill 才算（跟 inherit.py 同一個道理）。

用意圖比對，不是找死字串——同一件事有很多種寫法。
"""
import glob, os, re, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok = bad = 0

def t(name, passed, detail=""):
    global ok, bad
    print(f"  {'✓' if passed else '✗'} {name}" + (f"  {detail}" if detail else ""))
    if passed: ok += 1
    else: bad += 1

# 「這張卡不保證有效」這一類的話，卡裡怎麼寫都算
CAVEAT_IN_CARD = re.compile(r"不保證有效|不保證.{0,8}有效|通過.{0,12}仍然可能沒有市場")

# skill 裡把它傳下去，這些寫法都算
CAVEAT_IN_SKILL = re.compile(
    r"不保證有效"
    r"|(通過|篩掉|過了).{0,16}(不等於|不代表|≠).{0,16}(有市場|找到真需求|會成功|有人要)"
    r"|(沒通過|答否|都答否|三題都|選 ?4).{0,20}(不等於|不代表|≠).{0,16}(沒有市場|沒市場|不值得做)"
    r"|(說得清楚|清楚).{0,10}(不等於|不代表|≠).{0,10}有市場"
    r"|只(保證|能保證)忠實重建")

print("┌─ 卡的「不保證有效」有沒有編進 skill")

cards = {}
for f in glob.glob(os.path.join(R, "books", "*", ".cangjie/capabilities/cards/*.md")):
    slug = os.path.basename(f)[:-3]
    body = open(f, encoding="utf-8").read()
    b = body.split("## B")[-1] if "## B" in body else body
    if CAVEAT_IN_CARD.search(b):
        cards[slug] = f

if not cards:
    t("有卡帶「不保證有效」這類警語", False,
      "一張都沒掃到——卡的路徑或 B 段格式可能變了，這一關等於沒測")
else:
    print(f"  ⓘ {len(cards)} 張卡帶這類警語：{', '.join(sorted(cards))}")

    # 每張卡在 skill 的哪些檔案裡被拿來用（反引號引用才算「用到」）
    skill_files = [f for f in glob.glob(os.path.join(R, "skills", "*", "**", "*.md"), recursive=True)
                   if "/_" not in f and not os.path.basename(os.path.dirname(f)).startswith("_")]
    if not skill_files:
        t("skills/ 底下有可檢查的 skill", False, "一個檔案都沒掃到")
    else:
        used_in = {}
        for f in skill_files:
            txt = open(f, encoding="utf-8").read()
            for slug in cards:
                if f"`{slug}`" in txt:
                    used_in.setdefault(slug, []).append(f)

        for slug in sorted(cards):
            where = used_in.get(slug)
            if not where:
                continue   # skill 沒用到這張卡，不必帶警語
            # 同一個資料夾裡任一個檔帶了就算（顧問讀得到整個目錄）
            dirs = {os.path.dirname(f) for f in where}
            for d in sorted(dirs):
                sibling = glob.glob(os.path.join(d, "*.md"))
                hit = any(CAVEAT_IN_SKILL.search(open(f, encoding="utf-8").read()) for f in sibling)
                rel = os.path.relpath(d, R)
                t(f"{slug} 用在 {rel}/，那裡有帶「不保證有效」", hit,
                  "" if hit else "卡自己寫了，skill 沒傳——顧問只會讀到判準")


# ── 第二類警語：規約型數字（「這個數字素材沒給依據」）
#
# 🔴 V3 第一輪五個案例裡，人數門檻的強制揭露 4/5 沒做或不完整。
#    裁判說得最準：對方剛被用六種方式告知這些建議未經驗證，
#    會合理地推斷唯一被斬釘截鐵講出來的那個東西——那個數字——就是紮實的那部分，
#    而那是整份回答裡最不紮實的東西。
print("\n┌─ 卡的「這個數字沒給依據」有沒有編進 skill")

NUM_IN_CARD = re.compile(r"(數字|門檻).{0,12}(素材)?沒給依據|沒說為什麼是|作者(自己設|的經驗門檻)")
NUM_IN_SKILL = re.compile(
    r"(素材|書)?沒給依據|沒說為什麼是|作者自己設的|當量級看"
    r"|(這個|這些|兩個)?數字.{0,12}(沒有|沒給).{0,6}(依據|根據)"
    r"|規約型數字")

numcards = {}
for f in glob.glob(os.path.join(R, "books", "*", ".cangjie/capabilities/cards/*.md")):
    slug = os.path.basename(f)[:-3]
    body = open(f, encoding="utf-8").read()
    b = body.split("## B")[-1] if "## B" in body else body
    if NUM_IN_CARD.search(b):
        numcards[slug] = f

if not numcards:
    t("有卡帶「數字沒給依據」這類警語", False,
      "一張都沒掃到——卡的 B 段格式可能變了，這一關等於沒測")
else:
    print(f"  ⓘ {len(numcards)} 張卡帶規約型數字：{', '.join(sorted(numcards))}")
    for slug in sorted(numcards):
        where = [f for f in skill_files if f"`{slug}`" in open(f, encoding="utf-8").read()]
        if not where:
            continue
        for d in sorted({os.path.dirname(f) for f in where}):
            hit = any(NUM_IN_SKILL.search(open(f, encoding="utf-8").read())
                      for f in glob.glob(os.path.join(d, "*.md")))
            rel = os.path.relpath(d, R)
            t(f"{slug} 用在 {rel}/，那裡有講「這個數字沒給依據」", hit,
              "" if hit else "卡自己寫了，skill 沒傳——對方會把那個數字當成最紮實的部分")

print(f"\n★ 警語繼承：{ok} 過、{bad} 不過")
sys.exit(1 if bad else 0)
