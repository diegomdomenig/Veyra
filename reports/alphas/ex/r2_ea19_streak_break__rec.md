# r2_ea19_streak_break__rec

EA19 as a record, not an unbroken run: a miss scores -max(B, 0), a beat +max(-B, 0), where B = (beats - misses) / n over the previous 8 releases (at least 4); held 42 sessions, against 0 for the rest of the universe.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.17 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -136% / 25% / 78% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 2.99 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.94 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.18% / 0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.42 |
| residual Sharpe after momentum and reversal | 0.25 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.27 |
| rank IC x 100 | 0.37 | 0.33 |
| IC t-stat | 2.99 | 2.80 |
| P&L t-stat, gross, unsmoothed | 0.94 | 1.21 |
| Sharpe, gross, best-net half-life | 0.01 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.27 |
| best-net half-life | 40 | 40 |
| style R² | 0.27 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.25** | 0.12 | -0.02 | 0.10 |
| unsmoothed (h0) | 0.32 | 0.25 | 0.12 | -0.02 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.15 | -0.06 | -0.01 | 0.01 | 0.44 | 0.04 | 0.01 | 0.14 | -0.18 | -0.14 | -0.20 | -0.06 | 0.17 | 0.27 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.32 | -1.07% | 1.44% | 11.4% |
| 2 | -0.53 | 0.14 | -0.92% | 0.96% | 7.6% |
| 5 | -0.54 | 0.01 | -0.88% | 0.69% | 5.4% |
| 10 | -0.50 | -0.03 | -0.78% | 0.51% | 4.1% |
| 20 | -0.40 | -0.00 | -0.62% | 0.41% | 3.2% |
| 40 | -0.36 | 0.01 | -0.54% | 0.34% | 2.7% |
| 60 | -0.39 | -0.04 | -0.59% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.37 | 0.28 | 0.25 | 0.21 | 0.18 | 0.12 | 0.15 | 0.15 | 0.18 | 0.21 | 0.17 | 0.10 | 0.12 | 0.11 | 0.09 | 0.08 | 0.01 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.18 | 1.12 | 0.28 | 1.12 | 0.28 | -0.19 | -0.53 |
| 2014 | 0.81 | -0.98 | -2.57 | -0.98 | -2.57 | -0.14 | -0.68 |
| 2015 | 0.81 | 0.33 | -0.85 | 0.33 | -0.85 | -1.05 | -1.55 |
| 2016 | 0.00 | 0.41 | -0.69 | 0.41 | -0.69 | -0.45 | -0.92 |
| 2017 | 0.71 | 0.74 | -0.44 | 0.74 | -0.44 | -0.10 | -0.57 |
| 2018 | 0.23 | -0.71 | -1.88 | -0.71 | -1.88 | -1.02 | -1.48 |
| 2019 | 0.06 | -1.25 | -2.40 | -1.25 | -2.40 | -2.00 | -2.42 |
| 2020 | 0.12 | 0.15 | -0.54 | 0.15 | -0.54 | 1.36 | 1.10 |
| 2021 | 0.32 | 2.19 | 1.45 | 2.19 | 1.45 | 1.63 | 1.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: -136% of the gross P&L (25% of the absolute contributions); top 10 names: 78%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.29% against 0.58%).
- Against the market: long side 0.77% a year (Sharpe 0.51), short side -0.20% (Sharpe -0.11; positive = its names lagged the market); long share 135%. Raw: long 7.01%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.08% | -0.07 | 0.30 |
| mid | -3% | -0.02% | -0.02 | 0.29 |
| high | 117% | 0.68% | 0.61 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.418% | 72.1% | 1926 |
| BBBY@2004-01-02 | BBBY | -0.098% | -16.9% | 2137 |
| THO@2004-01-02 | THO | 0.079% | 13.6% | 2158 |
| SHFL@2004-01-02 |  | 0.069% | 11.9% | 123 |
| GPAC@2015-10-29 | PRPL | -0.065% | -11.3% | 442 |
| ZGNX@2010-11-23 | ZGNX | -0.063% | -10.8% | 1574 |
| MOV@2004-01-02 | MOV | 0.057% | 9.8% | 2158 |
| RAD@2004-01-02 | RAD | 0.053% | 9.1% | 1488 |
| MSTR@2004-01-02 | MSTR | 0.052% | 9.0% | 2158 |
| CSIQ@2006-11-09 | CSIQ | -0.052% | -8.9% | 2142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.01174 | 134.8% | 1.5834% | 27.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.01391 | 92.7% | 1.2895% | 22.3% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.01183 | 57.4% | 0.6792% | 11.7% |  |
| 2021-01-22 | GME@2004-01-02 | GME | 0.01223 | 51.1% | 0.6249% | 10.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00882 | 67.9% | 0.5985% | 10.3% |  |
| 2013-07-16 | SHFL@2004-01-02 | SHFL | 0.02346 | 22.0% | 0.5157% | 8.9% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.01186 | 43.4% | -0.5151% | -8.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00293 | 172.2% | -0.5047% | -8.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00833 | -60.0% | -0.5000% | -8.6% |  |
| 2021-01-28 | GME@2004-01-02 | GME | 0.01097 | -44.3% | -0.4858% | -8.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.30 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **49,506**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
