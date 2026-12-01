[![make.fun competition](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![make.fun rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/PandiChang/high-protein-pizza-20261202/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/leaderboard)
[![make.fun reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/PandiChang/high-protein-pizza-20261202/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

# Pitch the 1 kg High-Protein Pizza

Entry for the make.fun bounty [Pitch the 1 kg High-Protein Pizza](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0).

## Entry

> One kilo of pizza, 150 grams of protein — no protein powder, no cardboard crust, no apology. The base: 230 g bread flour kneaded with 150 g fat-free Greek yogurt, yeast and salt, rolled thin and baked ripping hot until it blisters like a Naples crust. Over it go 120 g garlicky tomato sauce, 120 g hand-torn low-fat mozzarella and 60 g Parmesan snow, then 180 g chicken-breast strips that crisp at the edges, plus peppers and mushrooms to the 1,000 g mark. Twelve minutes in a home oven. It slices like pizza night and lands like a training meal.

中文：一公斤披萨，150 克蛋白质——没有蛋白粉，没有纸板一样的饼底，不用道歉。饼底：230 克高筋面粉揉进 150 克脱脂希腊酸奶，加酵母和盐，擀薄后高温烤到像那不勒斯披萨一样起泡。上面铺 120 克蒜香番茄酱、120 克手撕低脂马苏里拉、60 克帕尔马干酪雪，再放 180 克边缘烤脆的鸡胸肉条，配彩椒和蘑菇补足 1,000 克。家用烤箱 12 分钟。切开像披萨之夜，入口像一顿训练餐。

- Characters: 546 (gate: 1–600)
- File: `entry.txt` (single paragraph, no trailing newline)

## Why this pitch

The brief rewards a pitch that keeps the 1 kg high-protein pizza as
its subject, makes the protein concrete with believable ingredients
and amounts, sells the eating, and stays practical for a home cook.
The amounts add up: flour and Greek yogurt carry the crust to roughly
43 g of protein, the two cheeses add about 46 g, and the chicken
strips about 56 g — around 150 g across the full 1,000 g, with weights
that sum to the kilo. No protein powder, nothing a supermarket does
not sell, and twelve minutes in an ordinary oven.

## How it works

`main.py` (Python 3 standard library only, no network) reads `entry.txt`,
checks the gate (valid UTF-8, 1–600 characters, not only whitespace),
copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`), then re-reads the output and verifies it matches.
