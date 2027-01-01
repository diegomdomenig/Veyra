# News sentiment: does the change add to the level?

*Started 2027-01-01. Sections 1 and 2 were written and committed before any return was looked at. 2012-2021 only; 2022-2023 is for one later check by the main session.*

## 1. How tone is measured

- **Word list:** our own, in `src/veyra/research/intraday/sentiment_text.py`, with negation, phrases and "what goes up or down" rules. No learning, no model, no downloaded dictionary. Frozen with this commit.
- **Headline and body** are scored apart, each as positive less negative words over length. The tone of an article is the average of both, each over its 2010-2011 standard deviation and cut at ±3. 2010-2011 is before the test period.
- **Stories only** in the main sample: at most two tickers, not an analyst item, not a movers list, not about the share price itself ("why it is moving", halts, options), not an automatic template, not a repeat of a headline of the five days before.
- **Revised articles:** the stored version is used from the time of its last revision. One revised more than 30 minutes after publication never triggers a trade.
- Result headlines that only give two numbers ("EPS x vs y est") count as positive or negative by the comparison in the headline.

## 2. Signals and expected signs (fixed before the test)

All are written so that **high = buy**.

| Signal | Definition | Why |
|---|---|---|
| `L0` | tone of the newest story | the level: slow reaction to news |
| `Lm` | average tone of all stories since the last close | the same, less noise |
| `C5`, `C20`, `C60` | `L0` less the company's own average over the stories of the 5 / 20 / 60 sessions before (at least 1 / 2 / 3) | the owner's idea: what is new is the tone against what the company usually gets |
| `CP` | `L0` less the one story before it | the simplest change |
| `M20`, `M60` | `Lm` less the own average | change, less noise |
| `Z60` | `C60` over the company's own standard deviation of tone (at least 5 stories) | a change that is unusual for this company |
| `LS` | `L0` less the average tone of its sector in the 5 sessions before | level against peers |
| `P60` | `C60` less the same change of its sector | change against peers |
| `SLOW` | average of the last 5 sessions less that of the 55 before | slow trend in tone |
| `DIS` | standard deviation of tone over the 55 sessions before, less that of the last 5 | rising disagreement is bad: sceptics can't all short |
| turn | newest story positive after a negative average (buy), or negative after a positive one (short) | a turning point surprises most; against it: tone that confirms |
| volume | `C20` when there are many stories for this company, and when there are few | a change backed by much news is real; or, the other way, one that few notice is priced later |

**Long** above the 80% quantile of the signal in the calendar year before, **short** below its 20% quantile, equal weights, sector ETF as hedge.

**When.** Open: stories from 16:00 to 09:24, opening auction. Day: the first story from 09:40 to 15:00, 5 minutes after it is known. Close: stories up to 15:40, closing auction. Exits from 30 minutes to 5 sessions.

**The test of "adds".** Change is level minus average, so a change signal can work only because it contains the level. In a regression of the return on level and own average together, change adds something only if the **average** has a negative weight.
