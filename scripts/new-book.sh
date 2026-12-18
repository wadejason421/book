#!/usr/bin/env bash
# 建立一本新書的資料夾
# 用法: ./scripts/new-book.sh "書名" [topic1,topic2]
set -euo pipefail

if [ $# -lt 1 ]; then
  echo "用法: $0 \"書名\" [topic1,topic2]" >&2
  exit 1
fi

title="$1"
topics_csv="${2:-}"
repo="$(cd "$(dirname "$0")/.." && pwd)"

# 產生 slug：英數轉小寫，空白與標點轉 '-'，中文字保留
slug="$(printf '%s' "$title" \
  | tr '[:upper:]' '[:lower:]' \
  | sed -E 's/[[:space:][:punct:]]+/-/g; s/^-+//; s/-+$//')"
if [ -t 0 ]; then
  read -r -p "資料夾 slug [$slug]: " input || true
  slug="${input:-$slug}"
fi
if [ -z "$slug" ]; then
  echo "無法由書名產生 slug，請手動指定" >&2
  exit 1
fi

dir="$repo/library/$slug"
if [ -e "$dir" ]; then
  echo "已存在: $dir" >&2
  exit 1
fi

mkdir -p "$dir/raw"

topics_yaml="[]"
if [ -n "$topics_csv" ]; then
  topics_yaml="[$(printf '%s' "$topics_csv" | sed 's/,/, /g')]"
fi

sed -e "s|^title: \"\"|title: \"$title\"|" \
    -e "s|^topics: \[\]|topics: $topics_yaml|" \
    -e "s|^  started: \"\"|  started: \"$(date +%F)\"|" \
    "$repo/templates/book-meta.yaml" > "$dir/meta.yaml"

cat > "$dir/notes.md" <<NOTES
# $title — 讀書筆記

> 格式不拘，想到什麼寫什麼。標頁碼最有用。
> 寫完請 Claude：讀 library/$slug/ 產出 distill.md

## 讀到的

## 想到的

## 要查的
NOTES

cat > "$dir/raw/.gitkeep" <<'K'
K

echo "建立完成: library/$slug/"
echo "  meta.yaml  — 補書籍資訊"
echo "  notes.md   — 寫你的筆記"
echo "  raw/       — 丟 PDF 節錄、劃線匯出、照片、逐字稿"
