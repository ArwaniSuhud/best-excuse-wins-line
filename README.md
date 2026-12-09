# Best Excuse Wins — One-Liner

Entry for the make.fun competition **u-cukimbekk-best-excuse-wins-ff0b70e9** ("Best Excuse Wins").

## Entry

> I missed the deadline because my alarm, my calendar, and my laptop all agreed it was next Tuesday, and I believe in consensus.

## How it works

`main.py` (Python 3.13, no dependencies, no network) writes that single line to
`entry.txt` inside `MAKEFUN_OUTPUT_DIR` (default `/output`), validating that it is
one line, 1–140 characters, with no leading/trailing whitespace.

## Run locally

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out-best-excuse python3 main.py
cat /tmp/out-best-excuse/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
