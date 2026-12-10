# Four Words, One Room: The Line You Said Out Loud

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/khaliefk/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/khaliefk/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

A wedding toast goes sideways in one breath. That is the whole entry here, written for the [Four Words, One Room](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50) bounty on make.fun.

## What the script does

`main.py` stores one line, checks it sits between 1 and 140 characters, then saves it to `/output/entry.txt` as UTF-8. When `/output` is not writable it falls back to `./entry.txt` in the current folder. Nothing is fetched, prompted, or randomised, so every run produces the same 128 characters.

## The entry

> Two hundred guests, mic squealing, my toast. "She said no the first— first time he asked, I mean. In college. That was college."

The first sentence sets the room. The quoted part is where it unravels: a slip, a hurried correction, and two short attempts to pin the story safely in the past.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT, see [LICENSE](LICENSE).
