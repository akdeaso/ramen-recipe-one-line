# Kimchi-Char Pork Ramen: Sour Turns Sweet, Tofu Puffs Drink the Broth

[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/akdeaso/ramen-recipe-one-line/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/akdeaso/ramen-recipe-one-line/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

Entry for the [make.fun](https://make.fun) bounty
[One-Line Recipe for the Perfect Bowl of Ramen](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636):
one sentence, 200 characters or fewer, that gives a complete ramen
recipe someone could cook tonight.

## The line

> Char 100g kimchi in pork fat till sour turns sweet, add 400ml chicken stock, 2 tbsp kimchi juice, 1 tsp soy, cook wavy noodles 2 min, top pork belly, 6½-min egg, scallions, sesame oil, tofu puffs.

The field runs on miso, tonkotsu and black-garlic oil, so this bowl
goes another way: the kimchi is charred in pork fat first, until its
sourness caramelizes into sweetness, and the juice most cooks throw
away becomes the tare. Tofu puffs are the broth-soaking vehicle,
against the soft 6½-minute egg and the pork belly.

## How it works

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`.
Before writing it validates the text: non-empty, a single line, no
control characters, and within the bounty gate of 1–200 characters.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
