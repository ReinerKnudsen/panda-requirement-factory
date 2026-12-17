#!/bin/bash
set -euo pipefail

work="$(cd "$(dirname "$0")" && pwd)"
target='/Agentic RE'
log="$work/upload-success.txt"
failures="$work/upload-failures.txt"
rmapi=/opt/homebrew/bin/rmapi
touch "$log"
: > "$failures"
if ! "$rmapi" ls "$target" </dev/null > "$work/remote-before.txt" 2> "$work/remote-error.txt"; then
    "$rmapi" ls / </dev/null >/dev/null
    "$rmapi" mkdir "$target" </dev/null
    "$rmapi" ls "$target" </dev/null > "$work/remote-before.txt"
fi

total="$(wc -l < "$work/upload-list.txt" | tr -d ' ')"
completed=0
while IFS= read -r pdf; do
    name="$(basename "$pdf")"
    if /usr/bin/grep -Fxq "$name" "$log"; then
        completed=$((completed + 1))
        continue
    fi
    if "$rmapi" put --content-only "$pdf" "$target" </dev/null > "$work/upload-last.txt" 2>&1; then
        printf '%s\n' "$name" >> "$log"
        completed=$((completed + 1))
        if (( completed % 10 == 0 || completed == 1 || completed == total )); then
            printf '%s von %s übertragen\n' "$completed" "$total"
        fi
    else
        printf '%s\n' "$name" >> "$failures"
        cat "$work/upload-last.txt" >&2
        if (( completed == 0 )); then
            exit 1
        fi
    fi
done < "$work/upload-list.txt"

"$rmapi" ls "$target" </dev/null > "$work/remote-after.txt"
test "$completed" -eq "$total"
