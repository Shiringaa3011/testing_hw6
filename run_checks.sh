#!/usr/bin/env bash
# Локальный запуск цепочки проверок. Использование: ./run_checks.sh [OUT_DIR]
# Код возврата 0 только если все шаги прошли.
set -u

OUT_DIR="${1:-report/local}"
mkdir -p "$OUT_DIR"
status=0

run_step() {
    local name="$1"; shift
    echo "==> $name"
    "$@" 2>&1 | tee "$OUT_DIR/$name.txt"
    local rc=${PIPESTATUS[0]}
    echo "$rc" > "$OUT_DIR/$name.rc"
    [ "$rc" -ne 0 ] && status=1
    return 0
}

run_step 01-black      black --check --diff src
run_step 02-flake8     flake8 src --extend-ignore=CCR001
run_step 03-cognitive  flake8 src --select=CCR001 --max-cognitive-complexity=7
run_step 04-pyrefly    pyrefly check
run_step 05-vulture    vulture src vulture_whitelist.py
run_step 06-bandit     bandit -r src
run_step 07-pytest     python -m pytest -q

vulture src tests > "$OUT_DIR/extra-vulture-tests.txt" 2>&1
bandit -r tests   > "$OUT_DIR/extra-bandit-tests.txt" 2>&1

echo "---- Итог ----"
for f in "$OUT_DIR"/*.rc; do echo "$(basename "${f%.rc}"): $(cat "$f")"; done
exit $status