# Balanced Brackets Checker

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/vervalkantahsurakartasonis-hub/balanced-brackets-checker/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/vervalkantahsurakartasonis-hub/balanced-brackets-checker/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Entry for the make.fun bounty
`u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc`
("First to pass: balanced brackets checker").

For each line of the input file, the program writes `true` when the
line's brackets `()[]{}` are balanced and properly nested, and `false`
otherwise. Every other character is ignored. Lines end at LF only, so
empty lines are preserved and answered `true`.

## Run

The program takes no arguments. It reads the single `<id>.in` file in
`/input` and writes `<id>.out` in `/output`:

```sh
python3 -P -s main.py
```

For local runs, point it at other directories with the environment
variables the make.fun grade-local driver uses:

```sh
MAKEFUN_INPUT_DIR=./input MAKEFUN_OUTPUT_DIR=./output python3 -P -s main.py
```

Python 3.13, standard library only.

## License

MIT — see [LICENSE](LICENSE).
