#!/bin/sh
# clear-replies.sh start|remind|status|light|full|off <data folder>
# start, remind: called by the hooks, print the rules or the one-line reminder of the current level.
# light, full, off: save the level, then print the rules so they apply right away.
# The level is one word in <data folder>/level. Missing or unknown: full.
action=${1:-status}
data=${2:-}
rules=$(CDPATH= cd -- "$(dirname -- "$0")/../rules" && pwd) || exit 0

level=full
if [ -n "$data" ] && [ -f "$data/level" ] && [ ! -L "$data/level" ]; then
  read -r saved < "$data/level"
  case "$saved" in light|full|off) level=$saved ;; esac
fi

case "$action" in
  start)
    [ "$level" = off ] || cat "$rules/$level.md" ;;
  remind)
    [ "$level" = off ] || cat "$rules/reminder-$level.md" ;;
  status)
    echo "level: $level" ;;
  light|full|off)
    [ -n "$data" ] || { echo "no data folder given: level not saved" >&2; exit 1; }
    { mkdir -p "$data" && echo "$action" > "$data/level.new" && mv -f "$data/level.new" "$data/level"; } || { echo "level not saved" >&2; exit 1; }
    echo "level saved: $action"
    cat "$rules/$action.md" ;;
  *)
    echo "usage: clear-replies.sh start|remind|status|light|full|off <data folder>" >&2; exit 1 ;;
esac
