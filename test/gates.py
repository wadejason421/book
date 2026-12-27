#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""三道關跑不跑得起來。

不是檢查 SKILL.md 有沒有「寫」這三關——是檢查卡有沒有給它「材料」。
關寫在文件裡但卡沒有不適用清單，第一關就無從跑起。

這三關是 verification/ 那幾輪打出來的，每一支都對應一個真的犯過的錯：
  關一  用了一張自己寫著「不適用於這種人」的卡
  關二  把我們補的判準講成「照這套判準」
  關三  書裡沒處理，卻說「你下一個動作是定死的」
"""
import glob, os, re, sys

ok = fail = 0
def t(name, cond, detail=""):
    global ok, fail
    if cond:
        ok += 1
    else:
        fail += 1
        print(f"  ✗ {name}" + (f"\n      {detail}" if detail else ""))

print("┌─ 四道關")

for skill in sorted(glob.glob("skills/*/")):
    name = os.path.basename(skill.rstrip("/"))
    sk = os.path.join(skill, "SKILL.md")
    if not os.path.exists(sk):
        continue
    body = open(sk, encoding="utf-8").read()
    cards = sorted(glob.glob(os.path.join(skill, "references/capabilities/*.md")))
    if not cards:
        continue

    # ── 關一的材料：卡要有排除條款，否則沒東西可擋
    #    排除條款散在 B 段與 A2 段末尾兩處（格式未統一，見 SKILL.md 第一關）
    EXCL = (r"不適用|不要用這|不要用它|本卡不處理|超出本卡|領域限制|會誤殺"
            r"|不要(拿|用)(這|本)|這張卡只攔|階段限制|不涵蓋|那是.{2,12}那張卡的事")
    no_excl, only_a2 = [], []
    for c in cards:
        txt = open(c, encoding="utf-8").read()
        stem = os.path.basename(c)[:-3]
        mb = re.search(r"^## B[\s—\-].*$", txt, re.M)
        if not mb:
            no_excl.append(stem + "（沒有 B 段）")
            continue
        in_b = bool(re.search(EXCL, txt[mb.end():]))
        ma = re.search(r"^## A2[\s—\-].*$", txt, re.M)
        a2 = txt[ma.end():mb.start()] if ma else ""
        in_a2 = bool(re.search(EXCL, a2))
        if not in_b and not in_a2:
            no_excl.append(stem)
        elif not in_b:
            only_a2.append(stem)

    t(f"{name} 每張卡都有排除條款可以擋（B 段或 A2 段）",
      not no_excl, f"兩邊都沒有的：{' '.join(no_excl)}")
    # 這一項不算失敗，只提醒：格式還沒統一，所以第一關要讀兩個地方
    if only_a2:
        print(f"  ⓘ 排除條款只在 A2 不在 B（{len(only_a2)} 張）：{' '.join(sorted(only_a2))}")
        print(f"      第一關必須讀兩個地方，只讀 B 段會漏掉這些。")

    # ── 關二的材料：有 ⚠️ 的卡，卡裡要講明「素材沒有這個說法」
    #    ⚠️ 有兩種用法：「見下註」是指標、真正的補丁標示才帶說明。
    #    所以按卡查，不按段落查——一張卡裡有 ⚠️，卡裡某處就要有對應的說明。
    SAID = (r"素材(本身)?(沒有|未|不)|書(本身)?(沒有|裡沒有|未)|無依據|沒有依據"
            r"|我們補|補上去|補寫|暫行做法|作者自(己)?設|不是實證|素材未|未說明")
    unmarked = []
    for c in cards:
        txt = open(c, encoding="utf-8").read()
        if "⚠" in txt and not re.search(SAID, txt):
            unmarked.append(os.path.basename(c)[:-3])
    t(f"{name} 標了 ⚠️ 的卡都講明了「素材沒有這個說法」",
      not unmarked, f"沒講明的：{' '.join(sorted(unmarked))}")

    # ── 三道關本身要在 SKILL.md 裡，而且要在路由表前面（用卡前就要跑）
    gate_at = body.find("用卡之前，先跑這四道關")
    route_at = body.find("先對位：使用者說什麼，翻哪張卡")
    t(f"{name} SKILL.md 有「用卡之前，先跑這四道關」", gate_at > 0)
    t(f"{name} 有第四關（說得出是哪一張）", "### 第四關" in body)
    t(f"{name} 四道關排在路由表之後、主線流程之前",
      gate_at > route_at > 0 and gate_at < body.find("## 主線流程"),
      f"關在 {gate_at}、路由在 {route_at}")

    # ── 三關各自的核心句都要在（被改掉就報錯）
    for must, why in [
        ("先把這張卡的排除條款讀完", "關一：不先讀就擋不住"),
        ("這一句是我們補的", "關二：補丁要標明"),
        ("排除條款散在兩個地方", "關一：只讀 B 段會漏掉"),
        ("不要替他決定", "關三：一半一半不准下定論"),
        ("有沒有一個關鍵環節是書裡找不到的", "關三的判斷方式"),
        ("我在這一輪丟掉的事實，有沒有彼此相關", "回頭看：被一件一件移出的事實"),
        ("不准說「照這套判準」", "關四：說不出是哪一張就是誤用的溫床"),
        ("括號裡附卡名", "關四：怎麼標"),
        ("每次都回去讀那一條的原文", "關一：不要照 SKILL.md 的縮寫版判斷"),
        ("那一條判準自己有沒有限制", "關一下半：⚠️ 框裡的判準限制，排除條款抓不到"),
        ("這個判準接不住某種情況", "關一下半：怎麼問"),
        ("可用的替代做法", "關一下半：⚠️ 附替代做法時要去跑那個"),
        ("要「診斷他」，還是要「叫他做事」", "關一：處方型用法才是漏讀 B 段的地方"),
        ("判定單位照卡寫的", "關二：多題判準的答否單位"),
    ]:
        t(f"{name} 保留了「{must}」（{why}）", must in body)

print(f"★ 四道關：{ok} 過、{fail} 不過")
sys.exit(1 if fail else 0)
