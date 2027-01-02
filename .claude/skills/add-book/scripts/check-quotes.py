#!/usr/bin/env python3
"""把「某張卡明寫『X』」這種宣稱列出來，給人對一次。

🔴 **這支不是測試，是提醒清單。** 故意不放進 `test/run.sh`。

為什麼不做成測試：轉述本來就會改字。實測跑過一次，兩處可疑裡有一處是
誤報——卡裡寫「回饋量極少的時候（三五則）」，缺口表寫「回饋量極少（三五則）
不適用」，意思完全一樣。判斷「轉述得對不對」需要理解，不是字串比對。
而 CLAUDE.md 的教訓是：**誤報的測試比沒有測試更糟**（最嚴重的一次害一個
顧問把本來正確的寫法改掉）。

為什麼還是要有這支：2027-01-02 實測抓到一句真的錯——缺口表寫
「`five-stop-signals` 與 `five-go-signals` 明寫『免費工具不適用』」，
而後者的 B 段**完全沒有「免費」這兩個字**，前者也只有訊號 4 不適用。
那一句直接把一個顧問引去整張卡都不翻，於是那個人沒拿到整套方法裡
唯一回答得了他問題的那一條。**顧問不是漏讀，是照著那句錯話做的。**

用法：python3 .claude/skills/add-book/scripts/check-quotes.py <卡的目錄> <要掃的檔案...>
      輸出每一處宣稱，以及引號裡哪些字在卡裡找不到。
      🔴 **找不到不等於錯**（可能只是換了說法）——要打開卡自己判。
"""
import sys, os, re, glob

PAT = re.compile(r"`([a-z0-9-]+)`[^|\n]{0,40}?(?:明寫|寫著|寫明|自己寫)[^|\n]{0,6}「([^」]{2,30})」")

def main(cards_dir, files):
    cards = {os.path.basename(p)[:-3]: open(p, encoding="utf-8").read()
             for p in glob.glob(os.path.join(cards_dir, "*.md"))}
    n, sus = 0, 0
    for f in files:
        if not os.path.exists(f):
            continue
        for m in PAT.finditer(open(f, encoding="utf-8").read()):
            slug, quoted = m.group(1), m.group(2)
            n += 1
            if slug not in cards:
                print(f"🔴 {f}\n   `{slug}` — 這張卡不存在\n"); sus += 1; continue
            missing = [x.strip() for x in re.split(r"[，、。/／]", quoted)
                       if x.strip() and x.strip() not in cards[slug]]
            if missing:
                sus += 1
                print(f"⚠️  {f}\n   `{slug}` 說明寫「{quoted}」"
                      f"\n   卡裡找不到：{'、'.join(missing)}"
                      f"\n   🔴 打開卡自己看：是換了說法（沒問題），還是寫錯了？\n")
    print(f"掃了 {n} 處宣稱，{sus} 處要人工看"
          if sus else f"掃了 {n} 處宣稱，每一處的字都在卡裡找得到")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
