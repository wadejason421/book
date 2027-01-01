#!/usr/bin/env bash
# 全部跑一次。改任何東西之後跑這支。
#   ./test/run.sh
cd "$(dirname "$0")/.." || exit 1
fail=0

echo "┌─ 一、中心主旨：CLAUDE.md 的八條"
python3 test/rules.py || fail=1

echo "┌─ 二、一致性：檔案之間對不對"
python3 test/integrity.py || fail=1

echo "┌─ 三、規則繼承：make-skill 的規則有沒有編進 skill"
python3 test/inherit.py || fail=1
echo
python3 test/caveats.py || fail=1
echo
python3 test/citations.py || fail=1
echo
python3 test/gap-claims.py || fail=1

echo "┌─ 四、四道關：用卡之前擋不擋得住"
python3 test/limits.py || fail=1
python3 test/gates.py || fail=1
echo
python3 test/no-leak.py || fail=1
echo
python3 test/transcript-check.py || fail=1

echo "┌─ 五、對話層：死路與選項"
# 🔴 2026-12-29：原本的條件是「有 references/conversation.md 才檢查」，
# 那是第一版 skill 的單檔結構。V3 把對話層拆成一關一檔，這一整段就靜悄悄跳過了。
# 現在的條件是「有 SKILL.md 就檢查」，底線開頭的不算（CLAUDE.md 規則 7）。
_any=0
for s in skills/*/; do
  case "$(basename "$s")" in _*) continue ;; esac
  [ -f "$s/SKILL.md" ] || continue
  _any=1
  node .claude/skills/make-skill/scripts/check-dialog.js "$s" || fail=1
done
[ "$_any" = 0 ] && echo "  （還沒有出貨的 skill，跳過）"

echo "┌─ 六、題目：真實的提問打進來接不接得住"
python3 test/questions.py | tail -12 || fail=1

echo "┌─ 七、投影片：有沒有頁被切掉"
for d in books/*/deck docs/deck*; do   # 🔴 deck* 不是 deck：2026-12-29 加了 docs/deck-versions/ 才發現寫死的路徑漏掉它
  [ -f "$d/deck.json" ] || continue
  ids=$(python3 -c "import json;print(' '.join(json.load(open('$d/deck.json'))['order']))")
  printf "  %-22s " "$d"   # 🔴 印出是哪個 deck：三個 deck 只印兩行，看不出漏了誰
  node .claude/skills/book-deck/scripts/fit.js "$d" $ids 2>&1 | grep '會被切（必修）' 
  node .claude/skills/book-deck/scripts/fit.js "$d" $ids 2>&1 | grep -q '會被切（必修）：0 頁' || fail=1
done

echo
[ $fail -eq 0 ] && echo "══ 全部通過 ══" || echo "══ 有項目不過，上面有詳情 ══"
exit $fail
