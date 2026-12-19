# r2_an35_pt_breadth__dir_xown

As xown on the names with a live directional item only (R + C > 0).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 16% / 17% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 4.09 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 4.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.64% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.59 |
| residual Sharpe after momentum and reversal | 0.49 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.61 |
| rank IC x 100 | 0.34 | 0.42 |
| IC t-stat | 4.09 | 4.13 |
| P&L t-stat, gross, unsmoothed | 2.61 | 1.90 |
| Sharpe, gross, best-net half-life | 0.63 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.49** | 0.37 | 0.17 | 0.31 |
| unsmoothed (h0) | 0.76 | 0.49 | 0.37 | 0.17 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.06 | 0.19 | 0.02 | -0.02 | -0.01 | 0.71 | -0.12 | 0.37 | 0.10 | -0.39 | -0.28 | -0.28 | -0.22 | 0.28 | 0.59 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.76 | 0.14% | 2.03% | 16.1% |
| 2 | 0.15 | 0.61 | 0.46% | 1.18% | 9.3% |
| 5 | 0.18 | 0.55 | 0.54% | 0.90% | 7.2% |
| 10 | 0.21 | 0.54 | 0.61% | 0.72% | 5.7% |
| 20 | 0.24 | 0.54 | 0.66% | 0.56% | 4.4% |
| 40 | 0.33 | 0.59 | 0.86% | 0.44% | 3.5% |
| 60 | 0.39 | 0.63 | 1.03% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.31 | 0.31 | 0.32 | 0.32 | 0.35 | 0.36 | 0.34 | 0.33 | 0.32 | 0.36 | 0.32 | 0.32 | 0.33 | 0.33 | 0.31 | 0.32 | 0.33 | 0.32 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.85 | -0.41 | 0.85 | -0.41 | 0.32 | 0.01 |
| 2013 | 0.82 | 2.39 | 1.19 | 2.39 | 1.19 | 1.48 | 1.10 |
| 2014 | 0.05 | -0.90 | -1.89 | -0.90 | -1.89 | 0.72 | 0.32 |
| 2015 | 0.25 | 1.46 | 0.68 | 1.46 | 0.68 | 1.09 | 0.77 |
| 2016 | -0.16 | -1.40 | -2.15 | -1.40 | -2.15 | -0.80 | -1.09 |
| 2017 | 0.09 | 1.22 | 0.75 | 1.22 | 0.75 | 0.89 | 0.64 |
| 2018 | 0.39 | 1.79 | 0.91 | 1.79 | 0.91 | 1.07 | 0.82 |
| 2019 | 0.33 | -0.23 | -1.08 | -0.23 | -1.08 | -0.37 | -0.60 |
| 2020 | 0.62 | 1.36 | 0.76 | 1.36 | 0.76 | 0.71 | 0.54 |
| 2021 | 0.72 | 1.09 | 0.45 | 1.09 | 0.45 | 1.51 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 39% of the gross P&L (16% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.34% against 2.42%).
- Against the market: long side 1.75% a year (Sharpe 0.69), short side 0.65% (Sharpe 0.28; positive = its names lagged the market); long share 73%. Raw: long 9.63%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.57% | 0.45 | 0.13 |
| mid | 38% | 0.93% | 0.59 | 0.28 |
| high | 38% | 0.92% | 0.37 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KITE@2014-06-20 | KITE | -0.292% | -12.1% | 210 |
| AXON@2015-06-11 | AXON | -0.192% | -7.9% | 57 |
| ZYNE@2015-08-05 | ZYNE | 0.179% | 7.4% | 84 |
| NVDA@2004-01-02 | NVDA | 0.174% | 7.2% | 2027 |
| FSLR@2006-11-17 | FSLR | 0.158% | 6.5% | 1538 |
| MNK@2013-07-01 | MNK | 0.154% | 6.4% | 315 |
| CARA@2014-01-31 | CARA | 0.130% | 5.4% | 271 |
| PBYI@2012-10-19 | PBYI | -0.119% | -4.9% | 641 |
| SEDG@2015-03-26 | SEDG | 0.115% | 4.8% | 823 |
| CENX@2004-01-02 | CENX | 0.113% | 4.7% | 578 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.04239 | 52.5% | 2.2258% | 9.2% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | -0.06809 | 28.0% | -1.9065% | -7.9% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.03912 | -35.5% | 1.3890% | 5.8% |  |
| 2017-07-18 | PBYI@2012-10-19 | PBYI | -0.11620 | 8.5% | -0.9920% | -4.1% |  |
| 2017-10-27 | FSLR@2006-11-17 | FSLR | 0.04455 | 20.3% | 0.9064% | 3.8% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | 0.04129 | 21.2% | 0.8758% | 3.6% |  |
| 2017-07-14 | AAOI@2013-09-26 | AAOI | 0.10530 | 7.9% | 0.8312% | 3.4% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.03078 | 22.9% | -0.7036% | -2.9% |  |
| 2017-09-27 | AXON@2015-06-11 | AXON | -0.06610 | 10.4% | -0.6892% | -2.9% |  |
| 2017-09-08 | CMG@2006-01-26 | CMG | -0.12694 | -5.4% | 0.6890% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.25 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **92,731**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
