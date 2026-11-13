#!/usr/bin/env bash
# The twelve gates, run one after another, unpiped, with every exit printed.
#
# Pipe a gate and you read the exit of the pipe; ask a gate for its report and
# you read the exit of a checker that was told to report. Neither is a gate
# result. This script runs each checker with the flags its own strict mode
# needs, captures the exit in a variable, prints it, and never lets a failing
# gate stop the run: a gate run that stops at the first red tells you one thing,
# and this one tells you twelve.
#
#   tools/run_all_gates.sh                the run, and polity/work/GATE-RUN-<date>.tsv
#   tools/run_all_gates.sh --no-write     the run only
#
# Exit 0 when all twelve are 0, 1 when any is not. The three instruments that
# are open by plan (current affairs, links, and the plates under budget) are run
# after the twelve, printed with their exits, and named in the summary: they are
# not counted in the twelve, and they are not left out either.
set -u

cd "$(dirname "$0")/.." || exit 2
DATE="${GATE_DATE:-$(date +%Y-%m-%d)}"
TSV="polity/work/GATE-RUN-${DATE}.tsv"
WRITE=1
[ "${1:-}" = "--no-write" ] && WRITE=0

# name | script | flags
GATES=(
  "figures|figcheck.py|--strict"
  "chapters|check_chapter.py|--strict"
  "gaps|coverage_audit.py|--gaps --strict"
  "parity|check_parity.py|"
  "render|check_render.py|"
  "markers|check_markers.py|"
  "numbering|check_numbering.py|"
  "units|check_units.py|"
  "keys|check_keys.py|--quiet"
  "images|check_images.py|"
  "plate context|check_plate_context.py|"
  "dashes|nodash.py|"
)

# The gates that are run and reported and are not part of the twelve.
OPEN=(
  "current affairs|check_current_affairs.py|"
  "links|check_links.py|"
  "plates|check_plates.py|"
  "copy|check_copy.py|"
  "annot|check_annot.py|"
  "fonts|check_fonts.py|"
  "self contained|check_selfcontained.py|"
  "facsimile|check_facsimile.py|"
  "station words|station_words.py|"
  "register|register_check.py|"
  "by hand|byhand_check.py|"
  "transcripts|check_transcripts.py|"
)

rows=()
fails=0

run_one() {
  local name="$1" script="$2" flags="$3" band="$4"
  local path="tools/${script}"
  local code out last
  if [ ! -f "$path" ]; then
    printf '%-16s %4s  %s\n' "$name" "n/a" "tool absent: $path"
    rows+=("${band}	${name}	${script}	${flags:-none}	absent	tool absent")
    [ "$band" = "twelve" ] && fails=$((fails + 1))
    return
  fi
  # shellcheck disable=SC2086
  out=$(python3 "$path" $flags 2>&1)
  code=$?
  last=$(printf '%s\n' "$out" | grep -v '^$' | tail -1 | cut -c1-96)
  printf '%-16s %4s  %s\n' "$name" "$code" "$last"
  rows+=("${band}	${name}	${script}	${flags:-none}	${code}	${last}")
  if [ "$band" = "twelve" ] && [ "$code" -ne 0 ]; then
    fails=$((fails + 1))
  fi
}

echo "THE TWELVE GATES, $DATE, from $(pwd)"
echo
for g in "${GATES[@]}"; do
  IFS='|' read -r name script flags <<<"$g"
  run_one "$name" "$script" "$flags" twelve
done

echo
echo "RUN AND REPORTED, NOT COUNTED IN THE TWELVE"
echo
for g in "${OPEN[@]}"; do
  IFS='|' read -r name script flags <<<"$g"
  run_one "$name" "$script" "$flags" open
done

if [ "$WRITE" = 1 ]; then
  {
    printf 'band\tgate\tscript\tflags\texit\tlast line\n'
    for r in "${rows[@]}"; do printf '%s\n' "$r"; done
  } > "$TSV"
  echo
  echo "WROTE: $TSV"
fi

echo
if [ "$fails" -eq 0 ]; then
  echo "VERDICT: GREEN. twelve of twelve exited 0 on $DATE."
  exit 0
fi
echo "VERDICT: RED. $fails of twelve did not exit 0 on $DATE."
exit 1
