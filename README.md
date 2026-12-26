[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/AIPRATE/perfect-grilled-cheese-one-line/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/AIPRATE/perfect-grilled-cheese-one-line/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)

# Perfect Grilled Cheese, One Line

Running the entry prints exactly one sentence (199 characters) — the whole recipe:

> Mayo thick sourdough outside, pile 1/2 cup grated sharp cheddar and Gruyère edge-to-edge over Dijon, griddle low 3-4 minutes per side, and let stray cheese fry into a lacy frico skirt; rest 1 minute.

```sh
python3 main.py
```

It covers every required element in one line: the bread (thick sourdough), the cheese blend (grated sharp cheddar + Gruyère, with an amount), the outside coating (mayo, not butter), the low-and-slow timing (low, 3–4 minutes per side), and the memorable trick (cheese piled edge-to-edge so the stray bits fry into a lacy frico skirt, plus a Dijon swipe and a 1-minute rest).

## How it was chosen (two rounds of polishing)

Round 1 — eight candidates, self-scored on specificity / cookability / memorability (each /5) and the ≤200-character limit:

| # | Candidate (shortened) | Chars | Spec. | Cook. | Memor. | Verdict |
|---|---|---|---|---|---|---|
| 1 | Butter sourdough, cheddar+Gruyère, Dijon, low 3 min/side, rest 60s | 202 | 4 | 5 | 3 | Over limit; rest trick is common |
| 2 | Mayo white bread, American+cheddar, low 4 min/side, warm-lid press | 192 | 4 | 5 | 3 | Cookable, but white bread/American reads plain |
| 3 | Mayo sourdough, grated cheddar+Gruyère edge-to-edge, Dijon, frico skirt, rest | 224 | 5 | 5 | 5 | Best idea, far over limit — polish this |
| 4 | Buttered brioche, fontina+cheddar, cast iron, parmesan crust | 186 | 4 | 4 | 4 | Crunchy, but brioche sweetness divides judges |
| 5 | Butter sourdough, cheddar+mozzarella, low and slow, serve at once | 156 | 2 | 3 | 1 | Generic slogan, no timing — the kind that loses |
| 6 | Mayo country bread, Gruyère+cheddar to edges, covered then uncovered, lacy skirt | 201 | 5 | 4 | 5 | Great trick, 1 char over, covered step fiddly |
| 7 | Butter potato bread, American+cheddar, jalapeño, rest on a rack | 198 | 4 | 5 | 3 | Rack trick is smart; heat may not read as "perfect" |
| 8 | Mayo sourdough, cheddar+Gruyère, Dijon, flip once, rest 60s | 186 | 4 | 5 | 3 | Solid but no single unforgettable image |

Round 2 — merged the winners (#3/#6's frico skirt, #1/#8's Dijon and rest, #2's mayo) and trimmed to fit: "mayo" as a verb, dropped filler, then spent the saved characters on a concrete amount ("1/2 cup") and "griddle … per side" for clarity. Final check: one sentence, one line, 199 ≤ 200 characters, every required element present.

Entry program: main.py writes the one-line recipe to /output/entry.txt.
