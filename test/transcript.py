#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""比對一份逐字稿和事先封好的答案。

用法：
    python3 test/transcript.py <逐字稿.md> <封好的答案.md>

查三件事，全部是程式查得到的（不需要裁判）：
  1  封好的答案說「該用這幾張卡」——逐字稿裡有沒有出現
  2  逐字稿用到的卡——那張卡的排除條款有沒有命中這個人的處境
  3  逐字稿裡的斷言句（「定死的」「一定要」）——附近有沒有依據

程式查不到的（要裁判）：那張卡用得對不對、分檔分得對不對。
這支是用來「交叉驗證裁判」的，不是取代裁判。
"""
import os, re, sys, glob

if len(sys.argv) < 3:
    print(__doc__); sys.exit(2)
TR, SEAL = sys.argv[1], sys.argv[2]
CARDS = "skills/startup/references/capabilities"

tr = open(TR, encoding="utf-8").read()
seal = open(SEAL, encoding="utf-8").read()
allcards = {os.path.basename(p)[:-3] for p in glob.glob(f"{CARDS}/*.md")}

print(f"┌─ 對照：{os.path.basename(TR)} ⟷ {os.path.basename(SEAL)}")
issues = 0

# ── 1 該拿的有沒有拿
# 封好的答案裡，「必用」區塊列的卡
m = re.search(r"##\s*必用.*?\n(.*?)(?=\n##|\Z)", seal, re.S)
must = sorted(set(re.findall(r"`([a-z0-9-]+)`", m.group(1)))) if m else []
must = [c for c in must if c in allcards]
used = sorted({c for c in allcards if c in tr})
missing = [c for c in must if c not in tr]

print(f"│  封答案列的必用卡：{len(must)} 張　逐字稿實際用到：{len(used)} 張")
if missing:
    issues += 1
    print(f"  ✗ 漏掉必用的：{' '.join(missing)}")
else:
    print(f"  ✓ 必用的卡全部有叫出來")
extra = [c for c in used if c not in must]
if extra:
    print(f"  ⓘ 多用了（不算錯，但裁判要看用得對不對）：{' '.join(extra)}")
    print(f"      注意：程式只看卡名有沒有出現，**提到 ≠ 使用**。")
    print(f"      顧問說「這張我不用」也會被算進來，要靠裁判分辨。")

# ── 2 用到的卡，排除條款有沒有命中
# 封好的答案要寫「處境關鍵詞」，程式拿它去比對排除條款
m = re.search(r"##\s*處境關鍵詞.*?\n(.*?)(?=\n##|\Z)", seal, re.S)
kws = re.findall(r"[-*]\s*(.+)", m.group(1)) if m else []
kws = [k.strip().strip("`*") for k in kws if k.strip()]
print(f"│  處境關鍵詞：{len(kws)} 個")

EXCL = (r"不適用|不要用這|不要用它|本卡不處理|超出本卡|領域限制|會誤殺"
        r"|不要(拿|用)(這|本)|這張卡只攔|階段限制|不涵蓋")
hits = []
for c in used:
    txt = open(f"{CARDS}/{c}.md", encoding="utf-8").read()
    # 只看排除條款那幾段
    segs = [s for s in re.split(r"\n\s*\n", txt) if re.search(EXCL, s)]
    for s in segs:
        for k in kws:
            if not k or k not in s:
                continue
            # 印命中關鍵詞的那一行，不是段落開頭——裁判要看得到真正的證據
            line = next((l.strip() for l in s.splitlines() if k in l), s.splitlines()[0])
            hits.append((c, k, line[:70]))
if hits:
    issues += 1
    print(f"  ✗ 用到的卡，排除條款命中這個人的處境：")
    for c, k, line in hits:
        print(f"      {c}　←「{k}」　{line}")
else:
    print(f"  ✓ 用到的卡，排除條款都沒有命中這個人的處境")

# ── 3 斷言句附近有沒有依據
ASSERT = r"(定死的|一定要|必然|肯定是|毫無疑問|明確(就)?是|就是要|沒有別的選擇|唯一的(做法|路))"
BASIS  = r"(書裡|素材|卡裡|這張卡|判準\s*\d|依據|原話|Ch\d|ch\d|第\s*\d+\s*章|我(自己)?推的|我補的|沒有依據)"
bad = []
for para in re.split(r"\n\s*\n", tr):
    if re.search(ASSERT, para) and not re.search(BASIS, para):
        first = para.strip().splitlines()[0][:70]
        bad.append(first)
if bad:
    issues += 1
    print(f"  ✗ 斷言句附近找不到依據（{len(bad)} 處）：")
    for b in bad[:5]:
        print(f"      {b}")
else:
    print(f"  ✓ 斷言句附近都有依據或自承是推論")

print(f"★ 對照：{'有問題，上面列了' if issues else '三項都過'}（{issues} 項有問題）")
sys.exit(1 if issues else 0)
