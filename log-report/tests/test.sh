#!/bin/bash
set -eo pipefail

mkdir -p /logs/verifier

pytest /tests/test_outputs.py --json-ctrf=/logs/verifier/ctrf.json > /logs/verifier/pytest.log 2>&1

if [ $? -eq 0 ]; then
    echo "1" > /logs/verifier/reward.txt
else
    echo "0" > /logs/verifier/reward.txt
fi