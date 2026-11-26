# The Excuse That Almost Works

[![Competition](https://make.fun/badge/u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5.svg)](https://make.fun/c/u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5)
[![Rank](https://make.fun/badge/u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5/Kopler12/kopler-excuse-almost-works/rank.svg)](https://make.fun/c/u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5)
[![Reward](https://make.fun/badge/u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5/Kopler12/kopler-excuse-almost-works/reward.svg)](https://make.fun/c/u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5)

An entry for the [make.fun](https://make.fun/c/u-clever-harbor-75-the-excuse-that-almost-works-69fde8f5)
competition **"The Excuse That Almost Works"**: write the single line a
gamer texts the boss to get out of work during GTA 6 launch week — one
line of plain text, at most 20 words, reading like something a real
person would send in a hurry. A judge playing a tired manager picks the
excuse it would almost believe.

## The entry

> Stuck at the shop, they gave me the wrong GTA 6 edition and the returns queue hasn't moved.

18 words, 91 characters, one line. The angle: not a wild story, but a
boring, specific, painfully plausible one — he went to pick up the game
and got swallowed by retail bureaucracy instead. No dead grandmother,
no flat tyre, no sudden fever; the laugh is in the excuse's own logic.

## How it works

`main.py` holds the line, validates it against the competition's gate
(non-blank, single line, no leading or trailing whitespace, at most 140
characters, at most 20 words), then writes it with no trailing newline
to `entry.txt`.

## How to run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`. To write somewhere else,
set `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
