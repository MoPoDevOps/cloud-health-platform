#!/usr/bin/env bash
set -euo pipefail

lab_dir=$(mktemp -d)
cleanup() {
  rm -f "$lab_dir/note.txt"
  rmdir "$lab_dir"
}
trap cleanup EXIT

printf 'Shell process\n'
ps -p "$$" -o pid,ppid,comm
printf 'Agent file\n' > "$lab_dir/note.txt"
chmod 640 "$lab_dir/note.txt"
ls -l "$lab_dir/note.txt"
