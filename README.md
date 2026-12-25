[![make.fun · u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/thanhvu261090/makefun-u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/thanhvu261090/makefun-u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)

# The Door Brought Receipts

Entry for the make.fun bounty **Late Again: The One-Line Excuse Contest**
(`u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89`).

Everyone has been ambushed by their own front door at least once.
The entry is a single line (104 characters), written to
`/output/entry.txt` when the program runs:

> Sorry I'm late — my front door staged an intervention about my time management, and it brought receipts.

## Run

```sh
python3 main.py
```

This writes `entry.txt` into `$MAKEFUN_OUTPUT_DIR` (default `/output`),
creating the directory if needed, and prints the line. Standard library
only; no dependencies.

To test locally without touching `/output`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
