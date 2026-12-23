#!/bin/sh
# Checks the script without calling Claude: sh tests/test.sh
cd "$(dirname "$0")/.." || exit 1
s=scripts/clear-replies.sh; t=$(mktemp -d); d="$t/data folder"; bad=0
check() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1: got [$2], expected [$3]"; bad=1; fi; }
check "default is full" "$(sh $s status "$d")" "level: full"
check "start prints full" "$(sh $s start "$d")" "$(cat rules/full.md)"
sh $s light "$d" > /dev/null
check "light saved" "$(sh $s status "$d")" "level: light"
check "start prints light" "$(sh $s start "$d")" "$(cat rules/light.md)"
check "reminder follows" "$(sh $s remind "$d")" "$(cat rules/reminder-light.md)"
sh $s off "$d" > /dev/null
check "off: start silent" "$(sh $s start "$d")" ""
check "off: reminder silent" "$(sh $s remind "$d")" ""
echo nonsense > "$d/level"
check "unknown level is full" "$(sh $s status "$d")" "level: full"
sh $s bogus "$d" > /dev/null 2>&1; check "bad word refused" "$?" "1"
sh $s full "" > /dev/null 2>&1; check "no data folder refused" "$?" "1"
echo "temporary folder left: $t"
exit $bad
