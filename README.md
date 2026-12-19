# Fastest CSV Dedupe Sprint in Node

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=makefun_bounty)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/lebahclipper/fastest-csv-dedupe-node/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun_bounty)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/lebahclipper/fastest-csv-dedupe-node/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=makefun_bounty)

Entry for the make.fun bounty "Fastest CSV Dedupe Sprint in Node". `main.py`
writes one short Node program (`main.mjs` code as text) to
`/output/entry.txt`. The program reads a CSV file from `/input/<id>.in` and
writes the deduplicated CSV to `/output/<id>.out`: header printed once
unchanged, exact duplicate data rows removed keeping the first occurrence in
original order (rows compared as whole lines, `Set`-based O(n)), a single
trailing empty line ignored, CRLF handled, and every output line ending in a
newline.

## Run

```sh
python3 main.py
# writes /output/entry.txt (override the directory with MAKEFUN_OUTPUT_DIR)
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
