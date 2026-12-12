# The Robots Moved In: One-Line Joke Contest

![make.fun](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)
![rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/bonzoholda/makefun-robots-moved-in-20261212/rank.svg)
![reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/reward.svg)

A make.fun bounty entry: a small Python program that writes one single-line
joke about robots quietly taking over everyday life to `/output/entry.txt`.

> The robots did not take over; they just started judging - my vacuum now pauses at the rug like it is reading my life choices.

## How it works

`main.py` holds the joke as a constant string (125 characters, within the
240-character cap) and writes it, with no trailing newline, to
`/output/entry.txt`, creating the output directory first if needed.

Run it with:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
