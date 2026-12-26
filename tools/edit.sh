#!/usr/bin/env bash

set -u

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root" || exit 1

page_size="${EDIT_PAGE_SIZE:-20}"

mapfile -t paths < <(find content -type f -name '*.md' ! -name '_index.md' ! -name 'all.md' -print | LC_ALL=C sort)
total=${#paths[@]}

if (( total == 0 )); then
  echo "対象ファイルがありません: content/" >&2
  exit 1
fi

pages=$(( (total + page_size - 1) / page_size ))
page=1

show_page() {
  local start=$(( (page - 1) * page_size ))
  local end=$(( start + page_size ))
  local i
  (( end > total )) && end=$total
  printf '\n--- %d-%d / %d (page %d/%d) ---\n' "$((start + 1))" "$end" "$total" "$page" "$pages"
  for (( i = start; i < end; i++ )); do
    printf '%3d) %s\n' "$((i + 1))" "${paths[i]#content/}"
  done
}

while :; do
  show_page
  printf '番号 (空Enter: 次ページ, p: 前ページ, q: 終了): '
  IFS= read -r answer || break
  case "$answer" in
    q|Q|quit|exit)
      break
      ;;
    '')
      if (( page == pages )); then
        page=1
      else
        (( page++ ))
      fi
      ;;
    p|P)
      if (( page == 1 )); then
        page=$pages
      else
        (( page-- ))
      fi
      ;;
    [0-9]*)
      if [[ "$answer" =~ ^[0-9]+$ ]] && (( ${#answer} <= 9 )) && (( 10#$answer >= 1 && 10#$answer <= total )); then
        "${EDITOR:-vim}" -- "${paths[$((10#$answer - 1))]}"
      else
        printf '無効な番号です: %s\n' "$answer" >&2
      fi
      ;;
    *)
      printf '無効な入力です: %s\n' "$answer" >&2
      ;;
  esac
done
