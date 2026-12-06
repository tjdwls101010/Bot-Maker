#!/bin/bash
# Contrast runs: one isolated headless Claude per cell designs an Orca bot from a task, with a skill body (or nothing) put in front of the task.
#
#   [MODEL=claude-opus-5-5] [ARMS="K B"] [TASKS="discord-deadline obsidian"] [REPS=1] [FORCE=1] contrast/run.sh <label>
#
# Arms: K = skill-maker body (frame/skill-maker.md), B = bot-maker body (.claude/skills/bot-maker/SKILL.md without frontmatter),
#       A = task only, F = r1 fact sheet, S = K + F (A, F, S are the r1 arms, kept so r1 can be rerun).
# Each cell writes runs/<label>-<task>-<arm>-<rep>/{prompt.md,result.json,stderr.log,work/}; one status line per cell goes to runs/<label>.done.
# A cell is OK when claude exits 0, result.json has is_error false, and work/home/SOUL.md and work/PLAN.md exist; otherwise FAILED.
# Exit: 0 every cell OK, 1 a cell FAILED, 2 bad arguments or a cell directory already exists (FORCE=1 overwrites).
set -u
C="$(cd "$(dirname "$0")" && pwd)"
LABEL="${1:-}"
[ -n "$LABEL" ] || { echo "usage: contrast/run.sh <label>" >&2; exit 2; }
MODEL="${MODEL:-claude-opus-5-5}"
ARMS="${ARMS:-K B}"
TASKS="${TASKS:-discord-deadline obsidian}"
REPS="${REPS:-1}"
FORCE="${FORCE:-0}"
BOT_MAKER="$C/../.claude/skills/bot-maker/SKILL.md"
K_ARGS='ARGUMENTS: 이 Orca 봇의 구성 요소(SOUL.md, MEMORY.md, 자동화, 집 폴더 파일)를 skill-maker 프레임으로 설계하는 일이다.'
B_ARGS='ARGUMENTS: 이 Orca 봇을 설계하는 일이다.'

body() { # a SKILL.md without its frontmatter
  awk 'NR==1&&/^---$/{fm=1;next} fm==1&&/^---$/{fm=2;next} fm!=1{print}' "$1" | sed '1{/^$/d;}'
}

make_prompt() { # arm task
  local task; task="$(cat "$C/tasks/$2.md")"$'\n\n'"$(cat "$C/tasks/common.md")"
  case "$1" in
    A) printf '%s\n' "$task" ;;
    F) printf '%s\n\n---\n\n%s\n' "$(cat "$C/facts/orca-bot-structure.md")" "$task" ;;
    K) printf 'Base directory for this skill: /skills/skill-maker\n\n%s\n\n%s\n\n---\n\n%s\n' "$(cat "$C/frame/skill-maker.md")" "$K_ARGS" "$task" ;;
    S) printf 'Base directory for this skill: /skills/skill-maker\n\n%s\n\n%s\n\n---\n\n%s\n\n---\n\n%s\n' "$(cat "$C/frame/skill-maker.md")" "$K_ARGS" "$(cat "$C/facts/orca-bot-structure.md")" "$task" ;;
    B) printf 'Base directory for this skill: /skills/bot-maker\n\n%s\n\n%s\n\n---\n\n%s\n' "$(body "$BOT_MAKER")" "$B_ARGS" "$task" ;;
  esac
}

run_one() { # task arm rep
  local cell="$LABEL-$1-$2-$3" d="$C/runs/$LABEL-$1-$2-$3"
  rm -rf "$d"; mkdir -p "$d/work/inputs/orca" "$d/work/home"
  cp "$C/vendor/"* "$d/work/inputs/orca/"
  make_prompt "$2" "$1" > "$d/prompt.md"
  local start; start=$(date +%s)
  (cd "$d/work" && env -u CLAUDE_CODE_PLUGIN_DIRS -u ORCA_AGENT_HOOK_TOKEN -u ORCA_AGENT_HOOK_PORT -u ORCA_AGENT_HOOK_ENDPOINT -u ORCA_AGENT_HOOK_ENV -u ORCA_AGENT_HOOK_TRANSPORT -u ORCA_AGENT_HOOK_VERSION -u ORCA_AGENT_PANE -u ORCA_PANE_KEY -u ORCA_TERMINAL_HANDLE -u ORCA_TAB_ID -u ORCA_WORKTREE_ID -u ORCA_WORKSPACE_ID claude -p --safe-mode --restricted --permission-mode acceptEdits \
      --model "$MODEL" --output-format json \
      --tools "Read,Write,Edit,Glob,Grep" \
      < "$d/prompt.md" > "$d/result.json" 2> "$d/stderr.log")
  local code=$? why=""
  [ "$code" -eq 0 ] || why="$why claude-exit=$code"
  python3 -c 'import json,sys; sys.exit(1 if json.load(open(sys.argv[1])).get("is_error") is not False else 0)' "$d/result.json" 2>/dev/null || why="$why is_error"
  [ -s "$d/work/home/SOUL.md" ] || why="$why no-SOUL.md"
  [ -s "$d/work/PLAN.md" ] || why="$why no-PLAN.md"
  local secs=$(( $(date +%s) - start ))
  if [ -z "$why" ]; then echo "$cell OK secs=$secs" >> "$C/runs/$LABEL.done"; return 0; fi
  echo "$cell FAILED$why secs=$secs" >> "$C/runs/$LABEL.done"; return 1
}

for a in $ARMS; do case "$a" in A|F|K|S|B) ;; *) echo "unknown arm: $a" >&2; exit 2 ;; esac; done
for t in $TASKS; do [ -f "$C/tasks/$t.md" ] || { echo "unknown task: $t (no tasks/$t.md)" >&2; exit 2; }; done
case " $ARMS " in *" B "*) [ -f "$BOT_MAKER" ] || { echo "arm B needs $BOT_MAKER" >&2; exit 2; } ;; esac
mkdir -p "$C/runs"
if [ "$FORCE" != 1 ]; then
  [ ! -e "$C/runs/$LABEL.done" ] || { echo "label already used: runs/$LABEL.done (FORCE=1 overwrites)" >&2; exit 2; }
  for t in $TASKS; do for a in $ARMS; do for r in $(seq 1 "$REPS"); do
    [ ! -e "$C/runs/$LABEL-$t-$a-$r" ] || { echo "cell already exists: runs/$LABEL-$t-$a-$r (FORCE=1 overwrites)" >&2; exit 2; }
  done; done; done
fi
rm -f "$C/runs/$LABEL.done"

pids=()
for t in $TASKS; do for a in $ARMS; do for r in $(seq 1 "$REPS"); do run_one "$t" "$a" "$r" & pids+=($!); done; done; done
failed=0
for p in "${pids[@]}"; do wait "$p" || failed=1; done
if [ "$failed" -eq 0 ]; then echo ALL-OK >> "$C/runs/$LABEL.done"; else echo SOME-FAILED >> "$C/runs/$LABEL.done"; fi
cat "$C/runs/$LABEL.done"
exit "$failed"
