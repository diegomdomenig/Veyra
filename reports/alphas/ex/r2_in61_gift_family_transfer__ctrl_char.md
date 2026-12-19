# r2_in61_gift_family_transfer__ctrl_char

IN61 doubt-test control (IN62's gift set): code G disposals by officers and directors (people) with no GRAT nature and no matching family acquisition known by their K; per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = +1 per owner (the same sign as the family transfers), score DEC(x, H), H = 120; only gifts with a matching G acquisition of the same owner naming a foundation or charity (IN62 variant b).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **n/a** |
| Sharpe, gross, unsmoothed | n/a |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | n/a / n/a |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | n/a / n/a |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | n/a / n/a / n/a |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | n/a |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | n/a |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | n/a |
| Sharpe, net of 5 bps/side, best-net half-life | n/a |
| Sharpe, net of 5 bps/side, best-gross half-life | n/a |
| Sharpe, net, traded one session later | n/a |
| Sharpe, net of the cost model ($100M) | n/a |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 0.0% |
| cost-model cost a year | 0.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.00% / 0.00% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 0% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: n/a.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | n/a | n/a |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | n/a | n/a |
| residual Sharpe after momentum and reversal | n/a | n/a |
| Sharpe, gross, returns clipped at ±30% | n/a | n/a |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | n/a | n/a |
| Sharpe, gross, best-net half-life | n/a | n/a |
| Sharpe, net of 5 bps/side, best-net half-life | n/a | n/a |
| best-net half-life | 0 | 0 |
| style R² | 0.00 | 0.00 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | n/a | **n/a** | n/a | n/a | n/a |
| unsmoothed (h0) | n/a | n/a | n/a | n/a | n/a |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 0.00 | n/a |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | n/a | n/a | 0.00% | 0.00% | 0.0% |
| 2 | n/a | n/a | 0.00% | 0.00% | 0.0% |
| 5 | n/a | n/a | 0.00% | 0.00% | 0.0% |
| 10 | n/a | n/a | 0.00% | 0.00% | 0.0% |
| 20 | n/a | n/a | 0.00% | 0.00% | 0.0% |
| 40 | n/a | n/a | 0.00% | 0.00% | 0.0% |
| 60 | n/a | n/a | 0.00% | 0.00% | 0.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe n/a

- Top 1% of name-days: n/a of the gross P&L (n/a of the absolute contributions); top 10 names: n/a.
- Returns clipped at ±30%: gross Sharpe n/a (return a year 0.00% against 0.00%).
- Against the market: long side 0.00% a year (Sharpe n/a), short side 0.00% (Sharpe n/a; positive = its names lagged the market); long share n/a. Raw: long 0.00%, short 0.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | n/a | 0.00% | n/a | 0.00 |
| mid | n/a | 0.00% | n/a | 0.00 |
| high | n/a | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **85,360**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
