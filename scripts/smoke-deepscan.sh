#!/usr/bin/env bash
# smoke-deepscan.sh — Run Warden deep scan on a target project and log output.
#
# Usage: ./scripts/smoke-deepscan.sh [TARGET_PATH]
# Default target: ~/Development/Personal/freemcp.space-backend

set -euo pipefail

# ── LLM credentials: read from target project's .warden/config.yaml if set ──────
# Warden only reads QWEN_API_KEY / QWEN_ENDPOINT from env vars (config.py:619-627),
# so we extract them from config.yaml and export when env vars are not already set.
_TARGET_FOR_CREDS="${1:-$HOME/Development/Personal/freemcp.space-backend}"
_WARDEN_CFG="$_TARGET_FOR_CREDS/.warden/config.yaml"
if [[ -f "$_WARDEN_CFG" ]]; then
    _cfg_key="$(grep -E '^\s+api_key:' "$_WARDEN_CFG" | grep -v '\${' | awk '{print $2}' | tr -d '"' | head -1)"
    _cfg_endpoint="$(grep -E '^\s+endpoint:' "$_WARDEN_CFG" | grep -v '\${' | awk '{print $2}' | tr -d '"' | head -1)"
    [[ -n "$_cfg_key" && -z "${QWEN_API_KEY:-}" ]]      && export QWEN_API_KEY="$_cfg_key"
    [[ -n "$_cfg_endpoint" && -z "${QWEN_ENDPOINT:-}" ]] && export QWEN_ENDPOINT="$_cfg_endpoint"
fi

# ── Config ─────────────────────────────────────────────────────────────────────
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WCORE_ROOT="$(dirname "$SCRIPT_DIR")"
TARGET="${1:-$HOME/Development/Personal/freemcp.space-backend}"
TIMESTAMP="$(date '+%Y-%m-%d %H:%M:%S')"
DATE_TAG="$(date '+%Y-%m-%d')"
OUTPUT_FILE="$WCORE_ROOT/tests/SMOKE-DEEPSCAN-OUTPUT-${DATE_TAG}.md"
TIMEOUT_SEC=120  # 2 minutes — CI mode (no verification/fortification) should complete well under this

# Warden binary: use warden-core venv if available, else PATH
WARDEN_BIN=""
if [[ -x "$WCORE_ROOT/.venv/bin/warden" ]]; then
    WARDEN_BIN="$WCORE_ROOT/.venv/bin/warden"
elif command -v warden &>/dev/null; then
    WARDEN_BIN="$(command -v warden)"
else
    echo "ERROR: warden binary not found (tried $WCORE_ROOT/.venv/bin/warden and PATH)" >&2
    exit 2
fi

WARDEN_VERSION="$("$WARDEN_BIN" version 2>&1 | grep -Eo 'v[0-9]+\.[0-9]+\.[0-9]+' | head -1 || echo 'unknown')"
WCORE_HEAD="$(git -C "$WCORE_ROOT" rev-parse --short HEAD 2>/dev/null || echo 'unknown')"
WCORE_BRANCH="$(git -C "$WCORE_ROOT" rev-parse --abbrev-ref HEAD 2>/dev/null || echo 'unknown')"

# ── Helpers ────────────────────────────────────────────────────────────────────
log() { echo "[$(date '+%H:%M:%S')] $*"; }

# ── Pre-conditions ─────────────────────────────────────────────────────────────
log "=== WCORE SMOKE DEEPSCAN ==="
log "Target    : $TARGET"
log "Warden    : $WARDEN_BIN ($WARDEN_VERSION)"
log "Branch    : $WCORE_BRANCH @ $WCORE_HEAD"
log "Output    : $OUTPUT_FILE"
log "Timeout   : ${TIMEOUT_SEC}s"

if [[ ! -d "$TARGET" ]]; then
    log "ERROR: Target directory not found: $TARGET"
    {
        echo "# Smoke Deepscan Output — $DATE_TAG"
        echo ""
        echo "**ERROR:** Target directory not found: \`$TARGET\`"
        echo ""
        echo "**Exit code:** 2"
        echo ""
        echo "SMOKE_DEEPSCAN_DONE exit=2"
    } > "$OUTPUT_FILE"
    exit 2
fi

# ── Cache cleanup (case-by-case) ───────────────────────────────────────────────
WARDEN_DIR="$TARGET/.warden"
log "Checking cache dirs in $WARDEN_DIR ..."

CLEANUP_LOG=""
for subdir in cache baseline intelligence; do
    full_path="$WARDEN_DIR/$subdir"
    if [[ -d "$full_path" ]]; then
        file_count="$(find "$full_path" -type f 2>/dev/null | wc -l | tr -d ' ')"
        log "  Removing $full_path ($file_count files)"
        rm -rf "$full_path"
        CLEANUP_LOG="${CLEANUP_LOG}  - $subdir: removed ($file_count files)\n"
    else
        log "  Skipping $subdir (not present)"
        CLEANUP_LOG="${CLEANUP_LOG}  - $subdir: not present (skip)\n"
    fi
done
log "Cache cleanup complete."

# ── Run scan ───────────────────────────────────────────────────────────────────
log "Starting deep scan (timeout=${TIMEOUT_SEC}s)..."
SCAN_START="$(date +%s)"

# Frames: resilience (primary — #657 target) + security (regression check)
# Reduced from 5 frames to 2: deep scan with LLM across 5 frames exceeds timeout budget.
# --frame is list[str]: each frame must be a separate flag
FRAMES="resilience,security"
FRAME_FLAGS=(--frame resilience --frame security)

SCAN_OUTPUT=""
SCAN_EXIT=0

# Resolve timeout command: prefer system timeout, then gtimeout (Homebrew coreutils),
# then fall back to a pure-bash background-process approach.
_timeout_cmd=""
if command -v timeout &>/dev/null; then
    _timeout_cmd="timeout"
elif command -v gtimeout &>/dev/null; then
    _timeout_cmd="gtimeout"
fi

# Run with timeout; capture output + exit code
set +e
if [[ -n "$_timeout_cmd" ]]; then
    SCAN_OUTPUT="$(
        cd "$TARGET" && "$_timeout_cmd" "$TIMEOUT_SEC" "$WARDEN_BIN" scan . \
            --level standard \
            --ci \
            "${FRAME_FLAGS[@]}" \
            --force \
            --benchmark \
            --no-update-baseline \
            2>&1
    )"
    SCAN_EXIT=$?
else
    # macOS fallback: run in background, kill after TIMEOUT_SEC
    _tmp_out="$(mktemp)"
    (
        cd "$TARGET" && "$WARDEN_BIN" scan . \
            --level standard \
            --ci \
            "${FRAME_FLAGS[@]}" \
            --force \
            --benchmark \
            --no-update-baseline \
            > "$_tmp_out" 2>&1
    ) &
    _bg_pid=$!
    _elapsed=0
    while kill -0 "$_bg_pid" 2>/dev/null && [[ $_elapsed -lt $TIMEOUT_SEC ]]; do
        sleep 5
        _elapsed=$(( _elapsed + 5 ))
    done
    if kill -0 "$_bg_pid" 2>/dev/null; then
        kill "$_bg_pid" 2>/dev/null || true
        wait "$_bg_pid" 2>/dev/null || true
        SCAN_EXIT=124  # mimic timeout exit code
    else
        wait "$_bg_pid"
        SCAN_EXIT=$?
    fi
    SCAN_OUTPUT="$(cat "$_tmp_out")"
    rm -f "$_tmp_out"
fi
set -e

SCAN_END="$(date +%s)"
SCAN_DURATION=$(( SCAN_END - SCAN_START ))

if [[ $SCAN_EXIT -eq 124 ]]; then
    SCAN_STATUS="TIMEOUT"
    log "WARN: scan timed out after ${TIMEOUT_SEC}s"
elif [[ $SCAN_EXIT -eq 0 ]]; then
    SCAN_STATUS="OK"
    log "Scan completed successfully (${SCAN_DURATION}s)"
else
    SCAN_STATUS="ERROR"
    log "Scan exited with code $SCAN_EXIT (${SCAN_DURATION}s)"
fi

# ── Parse finding counts ───────────────────────────────────────────────────────
HIGH_COUNT="$(echo "$SCAN_OUTPUT"    | grep -cE '\b(HIGH|CRITICAL)\b'   || true)"
MEDIUM_COUNT="$(echo "$SCAN_OUTPUT"  | grep -cE '\bMEDIUM\b'            || true)"
LOW_COUNT="$(echo "$SCAN_OUTPUT"     | grep -cE '\bLOW\b'               || true)"
INFO_COUNT="$(echo "$SCAN_OUTPUT"    | grep -cE '\bINFO\b'              || true)"
TOTAL_FINDINGS="$(echo "$SCAN_OUTPUT" | grep -cE 'Finding|finding|FINDING' || true)"

# ── Write output file ──────────────────────────────────────────────────────────
{
    echo "# Warden Smoke Deepscan Output"
    echo ""
    echo "| Field | Value |"
    echo "|-------|-------|"
    echo "| Date | $TIMESTAMP |"
    echo "| Target | \`$TARGET\` |"
    echo "| Warden version | $WARDEN_VERSION |"
    echo "| Branch | $WCORE_BRANCH |"
    echo "| HEAD | $WCORE_HEAD |"
    echo "| Frames | \`$FRAMES\` |"
    echo "| Level | standard |"
    echo "| Duration | ${SCAN_DURATION}s |"
    echo "| Exit code | $SCAN_EXIT ($SCAN_STATUS) |"
    echo ""
    echo "## Cache Cleanup"
    echo ""
    printf '%b\n' "$CLEANUP_LOG"
    echo ""
    echo "## Finding Counts (grep-based)"
    echo ""
    echo "| Severity | Count |"
    echo "|----------|-------|"
    echo "| HIGH/CRITICAL | $HIGH_COUNT |"
    echo "| MEDIUM | $MEDIUM_COUNT |"
    echo "| LOW | $LOW_COUNT |"
    echo "| INFO | $INFO_COUNT |"
    echo "| Total finding refs | $TOTAL_FINDINGS |"
    echo ""
    echo "## Raw Scan Output"
    echo ""
    echo '```'
    echo "$SCAN_OUTPUT"
    echo '```'
    echo ""
    echo "SMOKE_DEEPSCAN_DONE exit=${SCAN_EXIT}"
} > "$OUTPUT_FILE"

log "Output written: $OUTPUT_FILE"
log "Exit code: $SCAN_EXIT ($SCAN_STATUS), Duration: ${SCAN_DURATION}s"
log "Findings (grep): HIGH/CRITICAL=$HIGH_COUNT MEDIUM=$MEDIUM_COUNT LOW=$LOW_COUNT"

exit "$SCAN_EXIT"
