# r2_ea2_surp_in_surprise__stab_own63_vs

EA2 control: surprise stability alone (minus the log std of the previous 8 surprises), own history, held 63 sessions, inverse-volatility sizing: is __ez only predictability?.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -18% / 12% / -7% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 2.13 |
| IC t-stat (Newey-West, 10 lags) | 5.86 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0071 / 5.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.50.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.19 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.87 | 0.14 |
| residual Sharpe after momentum and reversal | 0.83 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.25 |
| rank IC x 100 | 0.61 | 0.94 |
| IC t-stat | 5.86 | 4.63 |
| P&L t-stat, gross, unsmoothed | 2.52 | 0.42 |
| Sharpe, gross, best-net half-life | 0.83 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.83** | 0.06 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.87 | 0.83 | 0.06 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | -0.04 | 0.07 | -0.06 | -0.19 | 0.18 | 0.13 | 0.36 | 0.04 | -0.21 | -0.30 | -0.08 | -0.24 | 0.14 | 0.29 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.87 | 0.47% | 0.65% | 5.1% |
| 2 | 0.44 | 0.86 | 0.67% | 0.43% | 3.4% |
| 5 | 0.44 | 0.82 | 0.69% | 0.36% | 2.8% |
| 10 | 0.45 | 0.80 | 0.69% | 0.32% | 2.5% |
| 20 | 0.47 | 0.81 | 0.73% | 0.30% | 2.4% |
| 40 | 0.50 | 0.83 | 0.77% | 0.29% | 2.3% |
| 60 | 0.51 | 0.83 | 0.77% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.62 | 0.61 | 0.60 | 0.60 | 0.60 | 0.61 | 0.60 | 0.60 | 0.59 | 0.59 | 0.58 | 0.57 | 0.58 | 0.58 | 0.57 | 0.56 | 0.56 | 0.58 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.22 | -0.11 | -0.80 | -0.11 | -0.80 | -0.13 | -0.47 |
| 2014 | 0.29 | -0.07 | -0.89 | -0.07 | -0.89 | 0.18 | -0.26 |
| 2015 | 0.59 | 2.24 | 1.37 | 2.24 | 1.37 | 2.66 | 2.14 |
| 2016 | 0.50 | 2.01 | 1.19 | 2.01 | 1.19 | 1.87 | 1.36 |
| 2017 | 0.60 | 0.54 | -0.21 | 0.54 | -0.21 | 0.25 | -0.22 |
| 2018 | 0.91 | 2.33 | 1.67 | 2.33 | 1.67 | 2.54 | 2.16 |
| 2019 | 0.91 | 1.52 | 0.86 | 1.52 | 0.86 | 1.05 | 0.68 |
| 2020 | 0.99 | 1.74 | 1.27 | 1.74 | 1.27 | 1.58 | 1.29 |
| 2021 | 0.36 | -0.54 | -0.91 | -0.54 | -0.91 | -0.50 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: -18% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.41% against 1.33%).
- Against the market: long side 1.13% a year (Sharpe 0.72), short side 0.19% (Sharpe 0.14; positive = its names lagged the market); long share 85%. Raw: long 7.42%, short -6.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.51% | 0.73 | 0.24 |
| mid | 45% | 0.60% | 0.62 | 0.29 |
| high | 16% | 0.22% | 0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.105% | -7.9% | 2125 |
| AVAV@2007-01-23 | AVAV | -0.052% | -3.9% | 1865 |
| SNX@2004-01-02 | SNX | -0.049% | -3.7% | 1989 |
| TTWO@2004-01-02 | TTWO | -0.042% | -3.1% | 2010 |
| WAG@2004-01-02 | WBA | -0.041% | -3.1% | 2020 |
| UNF@2004-01-02 | UNF | 0.040% | 3.0% | 1879 |
| IDXX@2004-01-02 | IDXX | 0.039% | 2.9% | 2096 |
| ALOG@2004-01-02 |  | 0.039% | 2.9% | 1228 |
| GLOB@2014-07-18 | GLOB | 0.038% | 2.8% | 1469 |
| TMK@2004-01-02 | GL | 0.036% | 2.7% | 2049 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-07 | TTWO@2004-01-02 | TTWO | -0.14086 | 5.6% | -0.7884% | -5.9% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | -0.07072 | -8.6% | 0.6058% | 4.6% |  |
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.08069 | -5.1% | -0.4146% | -3.1% |  |
| 2013-07-17 | AVAV@2007-01-23 | AVAV | -0.02732 | 14.1% | -0.3863% | -2.9% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.05949 | 5.7% | 0.3387% | 2.6% |  |
| 2013-06-12 | LULU@2007-07-30 | LULU | 0.05859 | -5.2% | -0.3066% | -2.3% |  |
| 2013-06-10 | TTWO@2004-01-02 | TTWO | -0.10494 | -2.6% | 0.2719% | 2.0% |  |
| 2013-06-13 | ADM@2004-01-02 | ADM | -0.16694 | 1.5% | -0.2538% | -1.9% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | 0.07579 | -3.3% | -0.2504% | -1.9% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.07926 | 3.1% | 0.2425% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.51 | 0.71 |

## Trials

Trials in this window, every evaluation counted: **22,780**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
