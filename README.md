# The Plant Got Promoted

[![make.fun bounty](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![entry](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

An entry for **The One-Sentence Office Joke-Off** on make.fun:
one original office-life joke, in a single sentence, under
200 characters, judged head to head on humor, originality
and clarity.

## The joke

> Our stand-up ran so long the office plant filed for overtime, and management promoted it for showing the most growth.

## How it works

`main.py` (Python 3.13, standard library only) builds the joke
from its setup and punchline, checks it against the gate's
limits — 1 to 199 characters, not only white space, exactly
one sentence — and writes it to `/output/entry.txt`, where
the judge reads it. Set `OUTPUT_DIR` to write somewhere else
for a local check:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT, see [LICENSE](LICENSE).
