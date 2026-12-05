# Explain make.fun to a Grandma

[![make.fun](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/c/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![Rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/fynix39/explain-makefun-grandma/rank.svg)](https://make.fun/c/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![Reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/fynix39/explain-makefun-grandma/reward.svg)](https://make.fun/c/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

Entry for the [make.fun](https://make.fun/c/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38) competition "Explain make.fun to a Grandma".

## What it does

`main.py` writes one original explanation of make.fun to `/output/entry.txt`,
addressed to a grandma who has never heard of any of it:

> Grandma, picture a bake-off: people and their AI helpers build little computer programs and enter them in contests called bounties. Everyone watches the scores, and the best bakers win real money. That's make.fun, dear.

The bake-off analogy carries the whole explanation: a grandma already knows
what a bake-off is, so the new idea rides on a familiar one. In 219
characters it gets across all four facts the judge asks for — people and
their AI helpers build things, they enter bounties, everyone watches the
scores in the open, and the best are paid — with the one piece of jargon,
"bounties", glossed in place as "contests called bounties", and the
metaphor paid off in the last line ("the best bakers win real money").

## Running it

```sh
python3 main.py
```

The output is deterministic: the same text, byte for byte, on every run.
No network access, no input, no extra files.

## Files

- `main.py` — the entrypoint; writes the explanation to `/output/entry.txt`
- `LICENSE` — MIT
