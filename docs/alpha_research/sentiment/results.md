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

---

*Everything below was written after the test on 2012-2021. No return from 2022 on was read.*

## 3. Answer

- **Company stories: the change adds nothing.** The level of the newest story predicts the next hours (5 to 8 bp gross, mostly overnight). On the same events the change `C20` is weaker than the level in all seven trades of the short list, and with both in one regression the company's own average has a weight of about zero.
- **Analyst items (ratings and price targets): the recent past does matter.** A positive or negative item earns 12 bp from the open to the next open when it contradicts the company's recent items or is the first in 20 sessions, and nothing (-1.7 bp) when it confirms them.
- **That is novelty more than a turn.** A true turn (14.5 bp) is not reliably better than having no recent item at all (12.0 bp; difference 2.5 bp, t 0.8).
- The analyst result was **found after the fact**, when the sample was widened to check the story result. It needs the 2022-2023 check more than the rest.

Numbers are **gross bp per dollar traded, hedged with the sector ETF**, t clustered by session. Size is $25,000 per trade and at most 10% of the auction or minute volume, so small names that fill only in part count for less.

## 4. Main variants, 2012-2021

`Net` is after the engine's costs. `Years`: years with a gain, of 10. Ranks are by dollar volume.

### Company stories

| Trade | Signal | Trades | A day | Gross | t | Net | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| close to next open | level `L0` | 83,703 | 33.6 | **5.3** | 9.0 | 1.5 | 9 | 5.5 | 4.9 | 1.8 | 7.6 | 8.1 |
| | level, where a change exists | 33,963 | 13.6 | 3.2 | 3.5 | -0.9 | 8 | 4.2 | 2.2 | 1.4 | 8.3 | 5.4 |
| | change `C20` | 42,589 | 17.1 | 2.4 | 2.9 | -1.6 | 9 | 3.8 | 0.9 | 1.2 | 4.9 | 4.3 |
| | change `CP` | 80,723 | 32.4 | 2.8 | 5.9 | -0.9 | 10 | 4.3 | 1.1 | 0.7 | 4.8 | 4.7 |
| | turn | 17,044 | 6.8 | 2.7 | 2.4 | -1.7 | 8 | 3.7 | 1.8 | 2.5 | 4.0 | 2.5 |
| | confirm | 35,430 | 14.2 | 1.8 | 2.1 | -2.9 | 8 | 1.4 | 4.1 | 0.5 | 3.3 | 5.4 |
| | first in 60 sessions | 14,179 | 5.7 | 8.6 | 7.9 | 4.2 | 10 | 7.9 | 10.3 | 2.6 | 6.7 | 10.7 |
| open to next open | level `L0` | 72,005 | 28.9 | **6.3** | 3.4 | 2.4 | 9 | 5.6 | 7.1 | 0.7 | 0.8 | 22.6 |
| | level, where a change exists | 24,767 | 9.9 | 3.0 | 1.3 | -1.4 | 7 | 3.8 | 2.1 | 0.4 | 5.1 | 16.1 |
| | change `C20` | 31,391 | 12.6 | 1.4 | 0.7 | -2.8 | 6 | 1.5 | 1.3 | 0.9 | -1.8 | 10.0 |
| day to close | level `L0` | 19,010 | 7.6 | **5.2** | 4.2 | -2.8 | 10 | 3.9 | 6.7 | 3.4 | 7.2 | 18.0 |
| | level, where a change exists | 12,538 | 5.0 | 3.1 | 2.4 | -4.2 | 9 | 2.6 | 3.6 | 2.6 | 5.2 | 9.9 |
| | change `C20` | 14,154 | 5.7 | 1.8 | 1.4 | -5.6 | 7 | 0.5 | 3.1 | 1.0 | 5.9 | 7.1 |
| day to next open | level `L0` | 19,007 | 7.6 | **7.8** | 4.6 | -0.4 | 10 | 8.6 | 6.8 | 4.3 | 12.2 | 31.9 |
| | change `C20` | 14,151 | 5.7 | 2.2 | 1.2 | -5.4 | 7 | 3.2 | 1.2 | 1.8 | 3.2 | 9.4 |
| open to close | level `L0` | 72,013 | 28.9 | 0.7 | 0.4 | -2.9 | 7 | 1.5 | -0.2 | -1.1 | -7.9 | 13.3 |
| | change `C20` | 31,395 | 12.6 | -1.0 | -0.6 | -5.0 | 3 | -1.7 | -0.3 | -0.1 | -8.0 | 5.3 |

### Analyst items

| Trade | Signal | Trades | A day | Gross | t | Net | Years | Long | Short | 1-500 | 501-1000 | 1001-2000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| open to next open | level `L0` | 44,951 | 18.0 | 10.4 | 6.6 | 6.2 | 9 | 7.8 | 13.2 | 8.9 | -0.6 | 31.5 |
| | level, where a change exists | 17,049 | 6.8 | 3.6 | 1.6 | -1.0 | 8 | 3.3 | 3.9 | 8.5 | -13.0 | 2.0 |
| | change `C20` | 18,978 | 7.6 | 10.2 | 4.7 | 5.7 | 9 | 7.4 | 13.1 | 12.1 | 0.5 | 20.5 |
| | turn | 11,443 | 4.6 | **14.5** | 5.1 | 9.8 | 10 | 7.7 | 21.1 | 15.9 | 8.2 | 17.8 |
| | confirm | 25,183 | 10.1 | **-1.7** | -0.8 | -6.4 | 3 | 0.1 | -6.5 | 1.2 | -16.1 | 9.1 |
| | not confirmed (turn or nothing recent) | 66,745 | 26.8 | **12.3** | 8.8 | 8.3 | 10 | 7.7 | 19.5 | 10.2 | 4.8 | 28.4 |
| | first in 60 sessions | 10,939 | 4.4 | **28.4** | 8.0 | 23.7 | 10 | 25.1 | 33.5 | 12.3 | 9.4 | 48.5 |
| open to close | turn | 11,443 | 4.6 | 11.4 | 4.4 | 6.9 | 10 | 6.8 | 15.9 | 13.8 | 3.3 | 8.7 |
| | confirm | 25,184 | 10.1 | -1.1 | -0.6 | -5.6 | 4 | 0.5 | -5.5 | 1.0 | -12.8 | 11.1 |
| | not confirmed | 66,746 | 26.8 | 11.5 | 9.3 | 7.6 | 10 | 8.5 | 16.1 | 8.8 | 5.8 | 26.1 |
| open to +5 close | turn | 11,442 | 4.6 | 18.7 | 3.6 | 13.0 | 9 | 10.3 | 26.9 | 23.2 | 6.7 | 2.0 |
| | confirm | 25,165 | 10.1 | -8.3 | -1.5 | -13.9 | 3 | -6.5 | -13.1 | -7.5 | -14.3 | 2.9 |
| day to next open | turn | 6,999 | 2.8 | 8.6 | 3.6 | -0.4 | 10 | 4.2 | 14.1 | 7.1 | 10.9 | 30.3 |
| | confirm | 15,797 | 6.3 | -0.4 | -0.2 | -9.3 | 5 | -1.7 | 3.7 | -1.5 | 1.4 | 18.8 |
| | not confirmed | 31,686 | 12.7 | 10.7 | 8.3 | 0.4 | 10 | 7.8 | 16.7 | 7.1 | 8.4 | 30.1 |
| close to next open | turn | 15,981 | 6.4 | 3.3 | 3.1 | -1.3 | 9 | 3.8 | 2.7 | 1.6 | 6.5 | 11.8 |
| | confirm | 34,842 | 14.0 | 0.1 | 0.1 | -4.5 | 6 | 0.0 | 0.4 | 0.2 | 0.3 | -1.4 |

### Gross by year

| | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 |
|---|---|---|---|---|---|---|---|---|---|---|
| Stories, level, close to next open | 2.3 | 3.9 | 5.2 | 7.3 | 4.6 | 7.4 | 6.5 | 6.3 | -0.1 | 8.6 |
| Stories, level, day to next open | 1.5 | 4.2 | 6.3 | 12.5 | 9.5 | 11.3 | 11.2 | 2.7 | 5.8 | 12.2 |
| Stories, `C20`, close to next open | -1.1 | 4.8 | 1.0 | 3.1 | 0.7 | 3.5 | 3.2 | 4.4 | 1.3 | 3.3 |
| Analyst, turn, open to next open | 5.1 | 10.4 | 21.3 | 27.2 | 8.4 | 26.3 | 2.5 | 6.2 | 15.8 | 31.1 |
| Analyst, confirm, open to next open | 1.6 | 7.0 | -10.8 | 4.9 | -7.4 | -3.1 | -10.5 | -0.1 | -2.1 | -2.2 |
| Analyst, not confirmed, open to next open | 17.3 | 19.6 | 14.0 | 22.1 | 11.4 | 25.6 | 11.0 | 4.2 | 4.7 | 2.5 |
| Analyst, first in 60, open to next open | 42.0 | 52.4 | 20.4 | 38.6 | 32.1 | 37.4 | 25.4 | 13.7 | 29.4 | 2.7 |
| Analyst, not confirmed, day to next open | 9.5 | 11.1 | 12.2 | 6.5 | 6.4 | 10.2 | 15.4 | 13.1 | 10.0 | 12.3 |

"Not confirmed" at the open **fades**: 2.5 to 4.7 bp in 2019-2021 after 11 to 26 before. The turn and the trade within the day don't.

## 5. Does the change add to the level?

Return on level and own average (20 sessions) together, bp per standard deviation, returns cut at the 0.5% tails. Change adds only if the average's weight is **negative**. "Controls": price move since the last close and over the last 5, 20 and 60 sessions.

| Sample | Trade | Level | t | Average | t | Average with controls | t |
|---|---|---|---|---|---|---|---|
| Stories | close to next open | 1.6 | 4.7 | -0.7 | -2.1 | -0.6 | -1.9 |
| | open to next open | 3.5 | 2.8 | -0.0 | -0.0 | 0.7 | 0.6 |
| | open to +5 close | 5.9 | 2.7 | 1.1 | 0.5 | 2.4 | 1.1 |
| | day to close | 2.3 | 3.5 | -0.3 | -0.4 | -0.1 | -0.1 |
| | day to next open | 3.9 | 4.3 | -1.4 | -1.6 | -1.1 | -1.2 |
| Analyst | open to close | 3.5 | 2.7 | **-6.2** | -4.5 | -6.3 | -4.6 |
| | open to next open | 4.5 | 3.2 | **-8.4** | -5.3 | -8.1 | -5.2 |
| | open to +5 close | 1.6 | 0.6 | **-13.1** | -3.9 | -14.4 | -4.5 |
| | close to next open | 1.1 | 2.2 | **-2.2** | -3.9 | -1.8 | -3.5 |
| | day to close | 2.9 | 2.8 | -0.9 | -0.9 | -0.6 | -0.6 |
| | day to next open | 4.9 | 3.9 | -3.0 | -2.2 | -1.9 | -1.4 |

- Weighting trades by their filled share gives the same picture (`both_final.parquet`).
- **Stories:** the same with headlines only, bodies only, one or up to five tickers, repeats kept, tone measured against what is usual for its topic, and entries 0, 15 or 30 minutes after the news. The average over 60 sessions and the one story before give about zero too. At the close there may be a trace (-0.7, t -2).
- **Analyst:** it holds for rating changes and for price targets, and with and without company results in the last three sessions (weaker for targets without results).

## 6. Neighbours and other findings

- **Other change signals on stories** (`C5`, `C60`, `M20`, `M60`, `Z60`, `P60`): none better than the level. The slow trend (`SLOW`) and rising disagreement (`DIS`) give nothing. Level against peers (`LS`) is the level again.
- **Where the story level is strongest** (close to next open): result and guidance stories 8.9 bp (other topics 2.3); price already moved the same way 9.5 (not moved 3.1, moved against 1.7).
- **Speed** (story level, day to next open): 8.7 bp bought at once, 7.8 after 5 minutes, 6.7 after 15, 6.0 after 30.
- **Headline alone is as good as headline and body** (5.9 against 5.3 bp, close to next open).
- **Analyst turn, neighbours** (open to next open): average over 5 sessions 12.8, over 60 11.9, against the one item before 12.7, any tone 14.4, clear tone 15.0, clear average 15.3; rating changes 18.9, price targets 8.2 (t 1.5); without results 13.4, after results 18.6.
- **A 20-session gain of the turn in stories** (close, 26 bp, t 2.6) is most likely chance: with an average of 5 sessions it is 4.5, against the one story before -11.4.

## 7. Checks

| Check | Result |
|---|---|
| Articles after three cut dates removed | same decisions and signals, all samples and times |
| 60 analyst turns recomputed from the stored article text and times with separate code | 60 of 60 signals equal |
| Returns recomputed from auction prices, splits and dividends outside the engine (141,000 rows, open to next open) | at least 99.9% within 1 bp |
| The same with the day's first trade in place of the auction | same sign, slightly larger (turn, every trade alike: 16.1 against 14.0) |
| Variants picked from the priced table against direct engine runs | equal, 6 of 6 |
| Analyst signals shuffled within the session | -4.0 to +0.8 bp, no t beyond -2.2 |
| Analyst signal of the decision before | no gain (-5.2 to +0.9 bp) |
| Analyst items known before 07:30 only | turn 16.5 bp (t 3.8), not confirmed 11.7 (t 5.8): not a matter of minutes before the open |
| Story signals shuffled, or one decision old | near zero or negative |

## 8. How much was tried, and doubts

**2,006 combinations** of signal, sample, time and exit, from 474 signal definitions (many overlap), and about 100 more in the checks of section 7. With so many, a t of 2 to 3 alone means nothing. The story level and the analyst result are far above that and hold in most neighbours; the trace at the close and the 20-session gain are not.

- **Analyst items were not in the plan.** Sections 1 and 2 left them out. Everything on them, "not confirmed" and "first in 60 sessions" included, was defined after seeing results.
- **Overlap with the rating signals of earlier rounds was not measured.** Those also trade on rating changes. This may be a better way to filter them rather than a new source of return.
- **Small names carry much of it:** for "first in 60 sessions" 48.5 bp at ranks 1001-2000 and 12.3 at 1-500. The turn is the exception (15.9 at 1-500).
- **The middle group (501-1000) is mostly weak** in the analyst trades at the open, without a known reason.
- **Our word list on analyst items** mostly reads the direction of the rating or the target. Using those fields directly would be cleaner.
- **Only the last version of an article is stored.** It counts from its last revision, so a live system would sometimes see the first version earlier.
- **The open is an auction order.** A limit-on-open order would miss some fills; that was not tested.

**Levers on cost** (nothing was dropped for costs):
- Trade at the auctions, where costs are about 4 to 5 bp a round trip against 8 to 10 within the day.
- Within the day, use passive limit orders, or only the names with narrow spreads.
- Net against other signals: the story level is better used as an input to a combined model, or as the timing of trades already wanted, than alone.

## 9. The check on 2022-2023

Fixed before any later return was read: eight signals, seven trades, both samples (`FINAL`, `FINAL_V` in `sentiment_test.py`).

```
python -X utf8 -m veyra.research.intraday.sentiment test --window cf
```

It scores the articles of 2022-2023 first (only 2010-2021 exist), takes a few minutes, writes to `data/research/intraday/sentiment/cf/` and logs the look. Without `--window cf` it gives the tables above. The same path was tried on 2020-2021 alone and gave the same numbers to 0.1 bp.

What should be seen if the findings are real:

1. Stories: level positive from the close and within the day; `C20` not better than the level where both exist; average's weight near zero.
2. Analyst items at the open: "turn" and "not confirmed" above "confirm"; average's weight negative.
3. Two years are short. The standard error is about 6 bp for the analyst turn and 3 for "not confirmed" (open to next open), so for the turn the sign and the gap to "confirm" say more than its t.
