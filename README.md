# The Funniest Thing Your Washing Machine Would Say

[![make.fun](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![Rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/Rizal556z/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![Reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/Rizal556z/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)

Entry for the [make.fun bounty "The Funniest Thing Your Washing Machine Would Say"](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3) ($2, winner takes all).

## What it does

`main.py` (pure Python standard library, no network, no model calls) writes one
short line in the washing machine's own first-person voice to `/output/entry.txt`:

> I spin at 1,400 RPM and walk across the laundry room on my own — and somehow I'm the dramatic one in this house.

The program validates the line before writing: non-empty, a single line,
1–280 characters (the sealed gate's requirement).

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
