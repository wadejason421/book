#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make-skill 的規則，編出來的 skill 有沒有繼承。

2026-12-27 的 P2 驗證發現：make-skill 的 dialog.md 寫了五條規則，
編進 skills/startup/ 的只有一條。顧問讀不到製作工具，那四條等於不存在。

這支查的是 test/inherit.yaml 列的每一條，在每個 skills/<領域>/ 裡找不找得到。
**沒有這支的話，下一本書重新編譯時同樣的漏會再發生一次**——
而這個 repo 的目的就是書愈加愈多，所以漏會一直累積。
"""
import glob, os, re, sys

ok = fail = 0
def t(name, cond, detail=""):
    global ok, fail
    if cond: ok += 1
    else:
        fail += 1
        print(f"  ✗ {name}" + (f"\n      {detail}" if detail else ""))

print("┌─ 規則有沒有從 make-skill 編進 skill")

# 讀清單（手寫的極簡 parser，不裝 yaml）
rules, cur = [], None
for line in open("test/inherit.yaml", encoding="utf-8"):
    line = line.rstrip("\n")
    if line.startswith("- rule:"):
        if cur: rules.append(cur)
        cur = {"rule": line.split(":", 1)[1].strip()}
    elif cur and re.match(r"^\s+(check|why|from):", line):
        k, v = line.strip().split(":", 1)
        cur[k] = v.strip()
if cur: rules.append(cur)

# 反向對帳：dialog.md 標 🔒 的規則，inherit.yaml 有沒有守
#
# 🔴 2026-12-31 改法：原本靠小節裡有沒有寫「這一條是⋯測試打出來的」來認規則，
#    那是靠措辭認，一改寫法就認不出來。改成 dialog.md 自己標 🔒，
#    inherit.yaml 每條用 from 指回那個標題，兩邊對帳。
#
#    為什麼要對帳：dialog.md 寫了「一次問一題」，skill 沒編進去，
#    inherit.yaml 也沒守——於是五個真實案例全部違反（回答 1,100–1,400 字），
#    三場測試一次都沒抓到。**規則寫在 make-skill 不會生效，要編進去才會。**
DIALOG = ".claude/skills/make-skill/references/dialog.md"
if os.path.exists(DIALOG):
    body = open(DIALOG, encoding="utf-8").read()
    locked = set(re.findall(r"^## 🔒 (.+)$", body, re.M))
    froms = {r.get("from") for r in rules if r.get("from")}

    if not locked:
        t("dialog.md 有標 🔒 的規則", False,
          "一條都沒有——記號可能被改掉了，這一關等於沒測")
    else:
        missing = sorted(locked - froms)
        t("dialog.md 標 🔒 的規則，inherit.yaml 都有守", not missing,
          f"漏了：{' / '.join(missing)}" if missing else f"{len(locked)} 條都有")

        stale = sorted(froms - locked)
        t("inherit.yaml 的 from 都指得到 dialog.md 的 🔒 標題", not stale,
          f"指不到：{' / '.join(stale)}（改名或刪掉了？）" if stale else "")

    no_from = sorted(r["rule"] for r in rules if not r.get("from"))
    t("inherit.yaml 每一條都有 from", not no_from,
      f"少了 from：{' / '.join(no_from)}" if no_from else "")

# 正向檢查：清單的每一條，每個 skill 裡找不找得到
scanned = 0
for skill in sorted(glob.glob("skills/*/")):
    name = os.path.basename(skill.rstrip("/"))
    # 底線開頭的不納入組裝（CLAUDE.md 規則 7）。_archive 裡是作廢的舊版，
    # 它們本來就不該繼承後來才加的規則——掃它們只會製造誤報。
    if name.startswith("_"): continue
    files = glob.glob(os.path.join(skill, "**", "*.md"), recursive=True)
    if not files: continue
    scanned += 1
    blob = "\n".join(open(f, encoding="utf-8").read() for f in files)
    # check 當 regex 跑（像 gates.py 那樣找意圖，不找死字串）。
    # 🔴 純字串在 regex 下也成立，所以舊的條目不受影響；
    #    但 regex 寫壞了會「永遠不匹配」而看起來像規則漏了，
    #    所以編不起來要當成測試自己的錯報出來，不能靜悄悄算不匹配。
    missing = []
    for r in rules:
        try:
            hit = re.search(r["check"], blob) is not None
        except re.error as e:
            t(f"inherit.yaml 的 check 編得起來：{r['rule']}", False, f"regex 壞了：{e}")
            continue
        if not hit:
            missing.append(r)
    t(f"{name} 繼承了全部 {len(rules)} 條規則",
      not missing,
      "漏掉：\n      " + "\n      ".join(
          f"· {r['rule']}\n          漏掉會怎樣：{r.get('why','')}" for r in missing))

# 一個 skill 都沒掃到時要報錯，不然「0 過 0 不過」會是綠的
if scanned == 0:
    t("skills/ 底下有可檢查的 skill（扣掉 _ 開頭的）", False,
      "一個都沒掃到。還沒出貨就是這樣，但不要把它讀成『規則都繼承了』")

print(f"★ 規則繼承：{ok} 過、{fail} 不過")
sys.exit(1 if fail else 0)
