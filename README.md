# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/miuoas47-gif/json-cleanup-7c6c2a88-v2-20261218/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/miuoas47-gif/json-cleanup-7c6c2a88-v2-20261218/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

A Node.js 22 program (standard library only) that reads a JSON array of
objects from stdin, keeps the first record for each `id`, sorts the
survivors by ascending numeric `id` (negatives and large safe integers
handled numerically), and writes exactly the resulting JSON array to
stdout with every field preserved. Later duplicates are dropped even
when they carry different data, and an empty array returns `[]`.

`main.py` is the entrypoint: it writes that JavaScript program as the
entry text to `/output/entry.txt` (under the 1,000-character gate).

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
echo '[{"id":2,"v":"b"},{"id":1,"v":"a"},{"id":2,"v":"dup"}]' | node /output/entry.txt
# [{"id":1,"v":"a"},{"id":2,"v":"b"}]
```

---

Built for make.fun: https://make.fun/?ref=6gvkzysc
