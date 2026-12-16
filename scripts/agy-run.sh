#!/usr/bin/env bash
# agy delegation wrapper (2026-12-14, Jesse-approved plan + Grok notes)
# Usage: agy-run.sh <brief-file> [effort] [timeout] [conversation_id] [settings-json]
# Brief file must contain Goal / Context / Constraints / Deliverable sections.
# Defaults: effort medium, timeout 15m, plan mode + sandbox, JSON output.
# Follow-ups: pass conversation_id from the previous JSON result (never -c,
# which resumes "most recent" and can pick the wrong conversation).
# Keep --model/--effort identical across follow-up turns (cache claim, cheap to honor).
# GODEBUG=http2client=0 is opt-in only: AGY_HTTP2_FALLBACK=1 (single-source tip).
# Avoid long background commands (dev servers, big recursive searches) in briefs:
# CLI 1.5.30 task-log rewrite bug wears disk while background commands run.
set -u
AGY="$HOME/workspace/tools/antigravity/bin/agy"
BRIEF_FILE="${1:?brief file required}"
EFFORT="${2:-medium}"
TIMEOUT="${3:-15m}"
CONV_ID="${4:-}"
SETTINGS_JSON="${5:-}"
LOG="$HOME/workspace/logs/gemini-run-log.md"
mkdir -p "$(dirname "$LOG")"

[ -s "$BRIEF_FILE" ] || { echo "agy-run: brief missing/empty: $BRIEF_FILE" >&2; exit 2; }
case "${AGY_MODE:-plan}" in plan|auto|accept-edits) ;; *) echo "agy-run: invalid AGY_MODE=${AGY_MODE}" >&2; exit 2;; esac
brief="$(cat "$BRIEF_FILE")"
before="$("$AGY" usage 2>/dev/null | tr '\n' ';')"
start=$(date +%s)
err_file="$(mktemp)"
args=(-p "$brief" --output-format json --effort "$EFFORT" --print-timeout "$TIMEOUT" --mode "${AGY_MODE:-plan}" --sandbox)
[ -n "$CONV_ID" ] && args+=(--conversation "$CONV_ID")
[ -n "$SETTINGS_JSON" ] && args+=(--settings "$SETTINGS_JSON")
if [ "${AGY_HTTP2_FALLBACK:-0}" = "1" ]; then
  out="$(GODEBUG=http2client=0 "$AGY" "${args[@]}" 2>"$err_file")"; rc=$?
else
  out="$("$AGY" "${args[@]}" 2>"$err_file")"; rc=$?
fi
dur=$(( $(date +%s) - start ))
after="$("$AGY" usage 2>/dev/null | tr '\n' ';')"
status="$(printf '%s' "$out" | python3 -c 'import sys,json
try:
    d=json.load(sys.stdin); print(d.get("status","NO_STATUS"))
except Exception: print("UNPARSEABLE")' 2>/dev/null)"
conv="$(printf '%s' "$out" | python3 -c 'import sys,json
try:
    d=json.load(sys.stdin); print(d.get("conversation_id",""))
except Exception: print("")' 2>/dev/null)"
soft_denied=0
grep -qi "denied\|permission" "$err_file" && soft_denied=1
printf '%s' "$out" | python3 -c 'import sys,json
try:
    d=json.load(sys.stdin)
    sys.exit(1 if (d.get("denied_actions") or not str(d.get("response","")).strip()) else 0)
except SystemExit: raise
except Exception: sys.exit(0)' || soft_denied=1
{
  echo "- $(date -Is) effort=$EFFORT timeout=$TIMEOUT rc=$rc status=$status dur=${dur}s soft_denied=$soft_denied conv=$conv brief=$BRIEF_FILE"
  echo "  usage_before: $before"
  echo "  usage_after:  $after"
} >> "$LOG"
printf '%s\n' "$out"
if [ -s "$err_file" ]; then echo "--- stderr ---" >&2; cat "$err_file" >&2; fi
rm -f "$err_file"
echo "agy-run: rc=$rc status=$status dur=${dur}s soft_denied=$soft_denied conversation_id=$conv" >&2
# Any status other than SUCCESS is a failure; soft-denied also fails the run.
if [ "$rc" -ne 0 ] || [ "$status" != "SUCCESS" ] || [ "$soft_denied" -eq 1 ]; then exit 1; fi
exit 0
