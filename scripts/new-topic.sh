#!/usr/bin/env bash
# 建立一個新主題（topics/ + skills/ 一組）
# 用法: ./scripts/new-topic.sh <slug> "主題中文名"
set -euo pipefail

if [ $# -lt 2 ]; then
  echo "用法: $0 <slug> \"主題中文名\"" >&2
  exit 1
fi

slug="$1"
name="$2"
repo="$(cd "$(dirname "$0")/.." && pwd)"

if [ -e "$repo/topics/$slug" ]; then
  echo "已存在: topics/$slug" >&2
  exit 1
fi

mkdir -p "$repo/topics/$slug" "$repo/skills/$slug/references" "$repo/skills/$slug/assets"

sed -e "s|^slug: \"\"|slug: \"$slug\"|" \
    -e "s|^name: \"\"|name: \"$name\"|" \
    -e "s|skills/<topic>|skills/$slug|" \
    "$repo/templates/topic.yaml" > "$repo/topics/$slug/topic.yaml"

for f in synthesis playbook evidence; do
  printf '# %s — %s\n\n> 尚未綜合。納入第一本書後請 Claude 生成。\n' "$name" "$f" \
    > "$repo/topics/$slug/$f.md"
done

sed -e "s|<skill-slug>|$slug|" "$repo/templates/SKILL.template.md" \
  > "$repo/skills/$slug/SKILL.md"

cat > "$repo/skills/$slug/CHANGELOG.md" <<CL
# $name skill — 變更紀錄

## [0.1.0] - $(date +%F)
- 建立骨架，尚未納入任何書
CL

touch "$repo/skills/$slug/references/.gitkeep" "$repo/skills/$slug/assets/.gitkeep"

echo "建立完成: topics/$slug/ 與 skills/$slug/"
