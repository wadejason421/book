#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""驗證的結論有沒有洩漏進 skill 讀得到的檔案。

為什麼要測這一條：**我已經犯過兩次**（verification/2026-12-28-R2/P3/VOID.md）。

1. 把一個求助者的原話寫進 SKILL.md → 顧問把它當成「眼前這個人」的自述
2. 把一個案例的分析與正解寫進 coverage.md → 顧問照著執行，並自己報告說是照抄的

機制是同一個：agent 會把寫在它讀得到的地方的東西當成可取用的事實。
所以缺口本身要登錄，但不可以帶上案例的身分與那一輪的正解。

skill 讀得到：skills/*/、domains/*/coverage.md
skill 不讀：  verification/        ← 驗證的細節全部放這裡
"""
import glob, os, re, sys

ok = fail = 0
def t(name, cond, note=""):
    global ok, fail
    if cond: ok += 1; print(f"  ✓ {name}" + (f"  {note}" if note else ""))
    else:    fail += 1; print(f"  ✗ {name}" + (f"  {note}" if note else ""))

print("┌─ 驗證結論有沒有洩漏進 skill 讀得到的檔案")

# skill 在跑的時候會讀到的檔案
# 🔴 2026-12-29 擴大範圍：原本只收 SKILL.md 與 references/。
# 但驗證時顧問拿到的是「skills/<領域>/ 這個目錄」，它讀得到裡面每一個檔，
# CHANGELOG.md 也在內。底線開頭的目錄是退役版本，不納入（CLAUDE.md 規則 7）。
watched = sorted(f for f in (glob.glob("skills/*/**/*.md", recursive=True)
                             + glob.glob("domains/*/coverage.md"))
                 if not os.path.basename(os.path.dirname(f)).startswith("_")
                 and "/_" not in f)

# 一、外部案例的身分：原始貼文連結
#    （卡的 R 段引書裡的案例是另一回事，那是素材；這裡抓的是「驗證用的真人貼文」）
LINK = re.compile(r"(news\.ycombinator\.com/item|indiehackers\.com/post|reddit\.com/r/\w+/comments)")
for f in watched:
    body = open(f, encoding="utf-8").read()
    hits = LINK.findall(body)
    t(f"{f} 沒有驗證案例的原始貼文連結", not hits,
      f"找到 {len(hits)} 個" if hits else "")

# 二、「驗證裡它做對了什麼」這種評語——等於把正解寫給它看
VERDICT = re.compile(r"驗證裡(它|顧問)(做到|做對)|裁判判(它|顧問)|這一輪(它|顧問)(答對|做對)")
for f in watched:
    body = open(f, encoding="utf-8").read()
    m = VERDICT.search(body)
    t(f"{f} 沒有「驗證裡它做對了什麼」的評語", m is None,
      f"第一處：{m.group(0)}" if m else "")

# 三、具體到可以認出是哪個案例的數字組合
#     （規約型數字、書裡案例的數字不算——那些本來就該在卡裡）
PERSONA = re.compile(r"(年營收|一年大概|月營收)\s*\d+\s*(萬美金|萬美元|美金|萬台幣)"
                     r"|\d+\s*家(公司)?在付錢"
                     r"|跑了?\s*\d+\s*天.{0,6}\$?\d+\s*(美金|美元)?\s*(的)?廣告")
for f in watched:
    body = open(f, encoding="utf-8").read()
    m = PERSONA.search(body)
    t(f"{f} 沒有認得出是哪個求助者的數字", m is None,
      f"第一處：{m.group(0)}" if m else "")

# 四、指向某一輪測試的敘述
#     🔴 2026-12-29 加的，因為前三項都沒抓到我這次犯的那一種。
#     查到的資料把它叫 indirect contamination，舉的例子一字不差就是這件事：
#     "engineers adding failed eval conversations into the assistant's prompt"
#     （distilledpatterns.org/patterns/evaluation-data-contamination/）
#
#     連結、評語、數字都只是答案紙的三種形狀。第四種是**案例的處境敘述**：
#     「實測時對一個從沒提過 X 的人搬出了 Y」——沒有連結、沒有數字、沒有評語，
#     但 agent 讀了就認得出那一題，而且知道正解是什麼。
#
#     規則與設計理由要留（那是通用的）；把規則寫成「上次那個案例長這樣」才是洩漏。
EPISODE = re.compile(
    r"實測(發生過|時|打出來|被抓)"          # 「實測發生過：…」
    r"|(被|給)裁判(抓|判)"                   # 「被裁判抓到」
    r"|那一場(的)?(skill|顧問|測試)"          # 「那一場 skill 輸給了…」
    r"|(輸|贏)給(了)?(沒有 skill 的)?對照組"  # 「輸給了沒有 skill 的對照組」
    r"|(兩|三|四|五|\d+)\s*個案例都(踩|犯|錯)"  # 「兩個案例都踩過」
    r"|這一輪(的)?(人設|正解|封答案)"
    r"|verification/\d{4}-")                 # 直接指向某一輪的資料夾
for f in watched:
    body = open(f, encoding="utf-8").read()
    m = EPISODE.search(body)
    t(f"{f} 沒有指向某一輪測試的敘述", m is None,
      f"第一處：「{m.group(0)}」——規則留著，但把『上次那個案例長這樣』拿掉" if m else "")

print(f"★ 沒洩漏：{ok} 過、{fail} 不過")
sys.exit(1 if fail else 0)
