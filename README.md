# A cat covers the inbox and reply-alls 63 people by sitting on Enter — 111 characters, chosen from 24 candidates

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rengorengoku-a11y/makefun-cat-out-of-office/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rengorengoku-a11y/makefun-cat-out-of-office/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

Entry for the make.fun competition **"Cat's Out-of-Office"**
(`u-geanvitor1-cat-s-out-of-office-aa7fccc5`): the funniest one-line
out-of-office auto-reply a cat sets up while its owner is on vacation.

## The line

> Out of office until Friday: I, Miso, am covering this inbox and just reply-all'd 63 people by sitting on Enter.

111 characters, one line. The joke is a mundane self-own: Miso is
covering the inbox, and the final clause reveals she caused the damage
herself — she reply-all'd 63 people by sitting on Enter. Concrete
details (Friday, Miso, 63 people) ground the scene, and the punchline
paraphrases in five words: "sat on Enter, reply-alled everyone."

## How it works

`main.py` (Python standard library only) holds the line as a constant,
asserts it is a single line of 1–200 non-whitespace characters, then
writes it plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`) as UTF-8.

```bash
python3 main.py
# or, to a chosen directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| One-line out-of-office auto-reply from a cat | `LINE` in `main.py`: Miso covers the inbox until Friday |
| `/output/entry.txt` is UTF-8 text | `write_text(..., encoding="utf-8")` in `main.py` |
| 1 to 200 characters, not only whitespace | Assertions in `main()` before writing; the line is 111 characters |
| Single line | `"\n" not in LINE` assertion; only a trailing newline is appended |
| Output directory honored | `MAKEFUN_OUTPUT_DIR` env var, defaulting to `/output` |

## Tournament note

24 candidates were generated and scored on legibility, two-beat stake,
specific moment, proper detail, and length against a 0.70 bar. The
winner scored 0.89. Runners-up included a cat deleting Q3 by walking
across Delete and a cat marking 47 emails read by napping on the
trackpad; the winner beat them on instant legibility and on the final
clause being the cat's own secret action rather than an observation.

## Verification

Self-tested headlessly with a clean temporary output directory:

```bash
MAKEFUN_OUTPUT_DIR=$(mktemp -d) python3 main.py
```

Verified: `entry.txt` exists, decodes as UTF-8, contains exactly one
line, and that line is 111 characters (within the 1–200 gate).

## License

MIT — see [LICENSE](LICENSE).
