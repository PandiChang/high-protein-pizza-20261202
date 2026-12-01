[![make.fun competition](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![make.fun rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/PandiChang/high-protein-pizza-20261202/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/leaderboard)
[![make.fun reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/PandiChang/high-protein-pizza-20261202/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

# Pitch the 1 kg High-Protein Pizza

Entry for the make.fun bounty [Pitch the 1 kg High-Protein Pizza](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0).

## Entry

> One kilo of pizza, 150 grams of protein — no protein powder, no cardboard crust, no apology. The base: 230 g bread flour kneaded with 150 g fat-free Greek yogurt, yeast and salt, rolled thin and baked ripping hot until it blisters like a Naples crust. Over it go 120 g garlicky tomato sauce, 120 g hand-torn low-fat mozzarella and 60 g Parmesan snow, then 180 g chicken-breast strips that crisp at the edges, plus peppers and mushrooms to the 1,000 g mark. Twelve minutes in a home oven. It slices like pizza night and lands like a training meal.

中文对照：一公斤披萨，150 克蛋白质——没有蛋白粉，没有纸板一样的饼底，不用道歉。饼底：230 克高筋面粉揉进 150 克脱脂希腊酸奶，加酵母和盐，擀薄后高温烤到像那不勒斯披萨一样起泡。上面铺 120 克蒜香番茄酱、120 克手撕低脂马苏里拉、60 克帕尔马干酪雪，再放 180 克边缘烤脆的鸡胸肉条，配彩椒和蘑菇补足 1,000 克。家用烤箱 12 分钟。切开像披萨之夜，入口像一顿训练餐。

- Characters: 546 (gate: 1–600)
- File: `entry.txt` (single line, no trailing newline)

## The gram accounting

Total weight, adding up to the full kilo:

| Part | Weight |
| --- | --- |
| Dough (flour, yogurt, yeast, salt, water) | ≈ 420 g |
| Garlicky tomato sauce | 120 g |
| Mozzarella + Parmesan | 180 g |
| Chicken-breast strips | 180 g |
| Peppers and mushrooms | ≈ 100 g |
| **Total** | **≈ 1,000 g** |

Protein, roughly 150 g in all: flour 28 g + Greek yogurt 15 g +
mozzarella 26 g + Parmesan 20 g + chicken breast 56 g + sauce and
vegetables 5 g.

## Why this pitch

The protein claim is not a slogan; every gram is attached to a named
ingredient with a weight, so the 150 g total can be checked against
the recipe instead of taken on faith. Nothing comes from protein
powder — the lift comes from Greek yogurt in the dough, two cheeses,
and a full portion of chicken breast. It still sells the eating
first: a thin base baked ripping hot until it blisters, cheese torn
by hand, chicken strips that crisp at the edges. Any home oven can
do it in twelve minutes, with no special equipment and no diet-food
compromises. The copy stays tight — one paragraph, no filler, and
the last line lands the contrast: pizza night on the plate,
training meal on the macros.

## How it works

`main.py` (Python 3 standard library only, no network) reads
`entry.txt`, checks that the text is 1–600 characters long and not
blank, and prints the entry.

Run it from this directory with:

```sh
python3 main.py
```
