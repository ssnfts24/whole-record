#!/bin/sh
# prove.sh — the Whole Record battery in one command.
# Offline, no keys. Runs the three suites the README names,
# then reads the record back whole, and prints one verdict.
# Exit 0 only if every leg passed.
cd "$(dirname "$0")" || exit 1
fail=0
run() {
  echo "== $1"
  shift
  "$@" || fail=1
  echo
}
run "spine - 12 tests" \
  python3 -m unittest discover -s tests -p "test_whole_record.py" -v
run "adapter mock - 2 tests" \
  python3 tests/test_meko_client_mock.py
run "Tranche 4 proofs - 3 tests" \
  python3 tests/test_tranche4.py
run "the record, read back whole" \
  python3 src/demo_record.py
if [ "$fail" -eq 0 ]; then
  echo "PROOF: PASS - 17/17, the record read back whole."
else
  echo "PROOF: FAIL - a leg above did not pass; nothing is claimed."
  exit 1
fi
