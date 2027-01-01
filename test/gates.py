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

print("┌─ 用卡之前的必做動作")

# 🔴 2026-12-29：底線開頭不納入組裝（CLAUDE.md 規則 7）。_archive/ 裡是退役的版本，
#    它們的規則停在退役那天，拿現在的尺去量只會製造誤報。
skill_dirs = [d for d in sorted(glob.glob("skills/*/"))
              if not os.path.basename(d.rstrip("/")).startswith("_")]
for skill in skill_dirs:
    name = os.path.basename(skill.rstrip("/"))
    sk = os.path.join(skill, "SKILL.md")
    if not os.path.exists(sk):
        continue
    body = sk_body = open(sk, encoding="utf-8").read()  # sk_body 永遠只是 SKILL.md
    # 🔴 2026-12-29 改成通用：卡在哪有兩種做法。第一版複製一份進 skill，
    # V3 不複製、指回 books/ 由 domain.yaml 接。原本只認第一版那種，
    # V3 一進來這整支就 continue 掉，印「0 過 0 不過」。
    cards = sorted(glob.glob(os.path.join(skill, "references/capabilities/*.md")))
    if not cards:
        # 沒有副本：取這個 skill 實際叫得到的卡（反引號引用）
        refs = [sk] + sorted(glob.glob(os.path.join(skill, "references", "**", "*.md"), recursive=True))
        called = set()
        for f in refs:
            called |= set(re.findall(r"`([a-z][a-z0-9-]{3,})`", open(f, encoding="utf-8").read()))
        cards = sorted(c for c in glob.glob("books/*/.cangjie/capabilities/cards/*.md")
                       if os.path.basename(c)[:-3] in called)
        body = "\n".join(open(f, encoding="utf-8").read() for f in refs)  # 對話層拆成多檔時，整個 skill 一起看
    if not cards:
        continue

    # ── 關一的材料：卡要有排除條款，否則沒東西可擋
    #    排除條款散在 B 段與 A2 段末尾兩處（格式未統一，見 SKILL.md 第一關）
    EXCL = (r"不適用|不要用這|不要用它|本卡不處理|超出本卡|領域限制|會誤殺"
            r"|不要(拿|用)(這|本)|這張卡只攔|階段限制|不涵蓋|那是.{2,12}那張卡的事"
            r"|會誤判|不要用在|只在.{0,16}才(可以)?用")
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
    # 🔴 2026-12-31 第二次不綁措辭：骨架從「四道關」改成「三個必做動作」
    #    （依據 research/2026-12-31-card-priority/：禁令會衰減、要求會留存，
    #    所以四關重寫成三個「先做什麼」的動作，並把限制的來源從兩處擴到四處）。
    #    守的仍是「用卡前要檢查」這個要求本身。
    # 🔴 位置檢查只看 SKILL.md：body 在上面可能被換成「SKILL.md + 全部 references」
    #    串接，那時「之後還有章節」永遠成立，這一項就永遠過（2026-12-31 發現，
    #    反向驗證時抓到：把整節搬到最後，測試照樣說過）。
    gate_at = max(sk_body.find(h) for h in
                  ("用卡之前，先跑這四道關", "用卡之前：三個必做動作"))
    # 🔴 2026-12-29 改成不綁措辭：原本寫死「先對位：使用者說什麼，翻哪張卡」
    #    和「## 主線流程」，那是 v1 的標題。守的是「關要在路由之後、給方法之前」
    #    這個要求，不是當初的字。換個骨架就報錯的測試是誤報。
    # 骨架換過三次，路由那一節的標題也換過三次。守的是位置關係，不是當初的字。
    route_at = max(sk_body.find(h) for h in
                   ("先對位：使用者說什麼，翻哪張卡", "定位：他說的話落在哪一格",
                    "第一步永遠是判站，不是翻卡"))
    t(f"{name} SKILL.md 有「用卡之前要先檢查」那一節", gate_at > 0)
    t(f"{name} 有「說得出是哪一張」那一關",
      bool(re.search(r"(### 第四關)|(說得出是哪一張)", body)))
    # 🔴 2026-12-31 第三次不綁措辭：下界原本綁三個標題，其中一個被合併掉就報錯
    #    （同一支測試第二次因為改標題而誤報）。守的是位置關係：
    #    「用卡前的檢查」要在路由之後、在任何「怎麼給答案」的章節之前。
    #    所以下界改成「三個動作那一節之後出現的第一個 ## 標題」，不綁名字。
    after = [m.start() for m in re.finditer(r"^## ", sk_body, re.M) if m.start() > gate_at]
    t(f"{name} 那一節排在路由表之後、給方法之前",
      gate_at > route_at > 0 and bool(after),
      f"關在 {gate_at}、路由在 {route_at}、之後還有 {len(after)} 個章節")

    # ── 四道關各自的「要求」都要在
    #    用 regex 不用固定字串：守的是那個要求，不是當初的措辭。
    #    改進寫法不該報錯，拿掉要求才該報錯。
    for label, pat, why in [
        ("關一要先處理排除條款",
         r"排除條款[^。\n]{0,30}(讀完|逐字引|引出來)", "不先讀就擋不住"),
        # 🔴 2026-12-31：從「兩個地方」擴成「至少三個」。實測漏過一次——
        #    vibe-prototype 擋「已寫過長篇自述的人」的限制在 E 段，B 段裡沒有。
        # 🔴 2026-12-31 第三次不綁措辭：做法從「去卡裡查 N 個地方」改成
        #    「去 LIMITS.md 查」（程式抽出來的總表）。理由見
        #    research/2026-12-31-card-priority/：寫在卡裡會被漏掉，
        #    同一張卡同一條限制漏過兩次。守的仍是「限制不只在 B 段」這個要求。
        ("限制要讀不只一個地方",
         r"(兩個地方都要(讀|引))|(排除條款散在兩個地方)|(限制寫在[三四五]個地方)"
         r"|(LIMITS\.md)",
         "只讀 B 段會漏掉 A2 段末尾與 E 段那兩種"),
        ("🔴 E 段的限制也要讀",
         r"(E 段的輸入契約)|(限制藏在 E 段)|(E 段.{0,8}查 B 段查不到)",
         "vibe-prototype 的「只能給一句話開場」寫在 E 段，B 段沒有"),
        ("引得出原文",
         r"引不出(來|原文)", "「讀了」要有證據，不能靠自覺"),
        ("關二要標明補丁", r"這一句是我們補的", "補丁要標明"),
        ("關二的答否單位", r"判定單位照卡寫的", "多題判準一題答否整關答否"),
        ("判準自己的限制",
         r"(那一條判準自己有沒有限制)|(跑得起來.{0,2}但\*\*判不準\*\*)|(接不住某種情況)",
         "⚠️ 框裡的限制，排除條款抓不到"),
        ("那個限制怎麼問", r"這個判準接不住某種情況", ""),
        ("附了替代做法要去跑", r"可用的替代做法", ""),
        ("關三：一半一半不准下定論", r"不要替他決定", ""),
        ("關三的判斷方式", r"有沒有一個關鍵環節是書裡找不到的", ""),
        ("不准說「照這套判準」",
         r"(不准說「照這套判準」)|(被講成「照這套判準」)", "說不出是哪一張就是誤用的溫床"),
        ("怎麼標", r"(括號裡附卡名)|(括號裡寫)", ""),
        ("回頭看：丟掉的事實", r"我在這一輪丟掉的事實，有沒有彼此相關", ""),
    ]:
        t(f"{name} {label}（{why}）" if why else f"{name} {label}",
          re.search(pat, body) is not None)

    # ── 2026-12-27 四個案例打出來的，這一圈補的三條
    #    （依據與逐字稿：verification/2026-12-27-P345/、verification/fixes/LOG.md）
    # 🔴 2027-01-01 第四次不綁措辭：這一項原本綁死「不要在這裡列各張卡的條件」
    #    這句話，改寫成「各張卡的條件不要列在這裡，改成去 LIMITS.md 查」就誤報。
    #    守的是「卡的條件不在 SKILL.md、有一個明確去處」這個要求本身。
    t(f"{name} 卡的條件不列在 SKILL.md，而且指明了去哪裡查",
      re.search(r"各張卡的條件(不要列在這裡|）?，?\s*改成)|不要在這裡列各張卡的條件", body)
      is not None and "LIMITS.md" in body,
      "摘要放進 SKILL.md 會被拿去代替原文，所以條件要留在卡／總表裡")
    t(f"{name} 「我沒有」那一檔有上限（只說沒有會讓人退一格）",
      re.search(r"「我沒有」這句話有上限", body) is not None)
    t(f"{name} 有區分「這張卡擋你」與「這本書沒有」（兩個案例都踩過）",
      re.search(r"「這張卡擋你」不等於「這本書沒有」", body) is not None)
    t(f"{name} 卡名要說但條號不要唸（來問的人明確要求過）",
      re.search(r"卡名要說，?(但)?條號不要唸(出來)?", body) is not None)
    t(f"{name} 「完全沒有」要接一個明標為推測的做法",
      re.search(r"明標為推測\**的\**具體做法|明標為推測的做法"
                r"|這是我猜的、書沒有這樣寫|這一步是我推的", body) is not None)

    # ── 2026-12-27 裁判查到的：規則文件自己違反自己的規則
    # 研究說「例子跟指令衝突，通常是例子贏」（verification/fixes/LOG.md 第 1 圈），
    # 所以一個示範了違規行為的 ✅ 範例，比沒有範例更糟。
    good_ex = re.findall(r"^>\s*✅\s*(.+)$", body, re.M)
    bad_ex  = [e for e in good_ex if re.search(r"判準\s*\d|B-\d|第\s*\d+\s*題", e)]
    t(f"{name} 的 ✅ 範例沒有示範它自己列為 ❌ 的行為",
      not bad_ex,
      f"這些 ✅ 範例唸了條號：{bad_ex}" if bad_ex else "")

    # ── 2026-12-29 第三批打出來的結構性缺口
    #    三個互相看不到的裁判都指出：前提檢查原本只寫在 conversation.md，
    #    而那份被框成「路由表接不住時的兜底」，所以走路由的人讀不到。
    #    修法是在四道關之前加一句指路。這一條守住它不被改回去。
    # 🔴 2026-12-29 改成查意圖，不查死字串。
    # 原本寫死第一版 SKILL.md 的章節標題（「用卡之前，先跑這四道關」「### 第一關」
    # 「conversation.md」）。V3 換了結構，這兩條就變成誤報——而規則本身是對的，
    # 只是它在新結構裡換了個地方寫。意圖用多個等價寫法比對，跟 inherit.yaml 一樣。
    t(f"{name} 前提檢查寫在走得到的地方（不是只寫在兜底那一段）",
      re.search(r"先確認它的前提成立|它成立的前提是|這一關的判準，輸入是什麼|前提不成立", body) is not None,
      "前提檢查只寫在兜底那一段，走路由的人讀不到（三個互相看不到的裁判都指出這件事）")

    t(f"{name} 已經講清楚處境的人不會再被丟選單",
      re.search(r"這張表命中的時候，走表|命中.{0,8}不要.{0,8}兜底"
                r"|已經說清楚處境.{0,20}不要再問|順序不能顛倒", body) is not None,
      "三個裁判都誤讀成「照規則該走兜底」，因為原文只寫了「對不進任何一列時」")

    # ── 不可以再出現的東西（回歸守門）
    #    這張摘要表曾經讓顧問讀摘要代替讀原文，而且表裡有一列是錯的。
    t(f"{name} 沒有把各張卡 B 段條件的摘要表加回來",
      not re.search(r"B 段的條件（原文關鍵字）", body),
      "摘要一旦放進來就會被拿去代替原文（verification/fixes/LOG.md 第 1 圈）")

# 🔴 2026-12-29 補：原本一個 skill 都沒掃到時印「0 過、0 不過」，測試還是綠的。
#    把 v1 v2 搬進 _archive/ 那一刻就發生了——最該報錯的時候它靜悄悄。
#    這一支的工作就是檢查出貨的 skill，沒有東西可檢查本身就是要講出來的事。
if ok == 0 and fail == 0:
    print("  ✗ skills/ 底下沒有任何可檢查的 skill（扣掉 _ 開頭的）")
    print("    這一支測不到東西等於沒跑。重做期間是預期的，做完要補回來。")
    fail += 1

print(f"★ 用卡之前：{ok} 過、{fail} 不過")
sys.exit(1 if fail else 0)
