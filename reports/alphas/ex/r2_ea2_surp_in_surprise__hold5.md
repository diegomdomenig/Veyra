# r2_ea2_surp_in_surprise__hold5

EA2: consensus EPS surprise over the close before the release less the firm's usual surprise (median of its previous 8, at least 4; else the median of all releases in the trailing 252 sessions), over EA1's scale (std of the previous 8 surprises), clipped at +-6, from the release's known session; held 5 sessions (the drift is in the first days).

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.30 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -111% / 27% / -39% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.04 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0082 / 2.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.04 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.83% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.01 |
| residual Sharpe after momentum and reversal | 0.26 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.04 |
| rank IC x 100 | 0.18 | 0.22 |
| IC t-stat | 3.04 | 3.65 |
| P&L t-stat, gross, unsmoothed | 0.73 | 0.03 |
| Sharpe, gross, best-net half-life | -0.22 | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.26** | 0.04 | -0.08 | 0.00 |
| unsmoothed (h0) | 0.23 | 0.26 | 0.04 | -0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.11 | -0.06 | -0.03 | 0.01 | -0.07 | 0.13 | 0.10 | -0.13 | 0.12 | -0.04 | -0.04 | -0.01 | 0.04 | 0.00 | 0.08 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | 0.23 | -5.50% | 6.55% | 52.0% |
| 2 | -1.10 | -0.06 | -3.77% | 3.37% | 26.8% |
| 5 | -1.25 | -0.24 | -2.63% | 1.89% | 15.0% |
| 10 | -1.05 | -0.14 | -1.62% | 1.17% | 9.3% |
| 20 | -1.00 | -0.32 | -1.42% | 0.73% | 5.8% |
| 40 | -0.78 | -0.25 | -1.16% | 0.55% | 4.4% |
| 60 | -0.70 | -0.22 | -1.08% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.10 | 0.06 | 0.06 | -0.02 | 0.05 | 0.09 | 0.10 | 0.11 | 0.05 | 0.02 | 0.03 | 0.08 | 0.05 | 0.05 | 0.04 | -0.04 | -0.05 | -0.07 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.67 | -1.74 | -0.67 | -1.74 | -0.53 | -0.80 |
| 2013 | 0.29 | 1.49 | -0.05 | 1.49 | -0.05 | 0.68 | 0.04 |
| 2014 | 0.22 | 0.28 | -1.35 | 0.28 | -1.35 | -0.37 | -1.05 |
| 2015 | 0.19 | -0.17 | -1.72 | -0.17 | -1.72 | 0.25 | -0.40 |
| 2016 | 0.33 | 0.61 | -0.96 | 0.61 | -0.96 | -1.04 | -1.64 |
| 2017 | 0.33 | 1.44 | -0.15 | 1.44 | -0.15 | 0.83 | 0.22 |
| 2018 | 0.11 | 0.21 | -1.41 | 0.21 | -1.41 | -1.60 | -2.17 |
| 2019 | -0.06 | -1.42 | -2.66 | -1.42 | -2.66 | -1.58 | -2.14 |
| 2020 | -0.09 | 0.23 | -0.60 | 0.23 | -0.60 | -0.30 | -0.74 |
| 2021 | 0.42 | 0.53 | -0.56 | 0.53 | -0.56 | 1.27 | 0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: -111% of the gross P&L (27% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.49% against 1.22%).
- Against the market: long side 4.81% a year (Sharpe 1.09), short side -3.59% (Sharpe -0.75; positive = its names lagged the market); long share 394%. Raw: long 11.53%, short -10.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.29% | 0.08 | 0.21 |
| mid | 39% | 0.48% | 0.14 | 0.22 |
| high | 37% | 0.45% | 0.15 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DSW@2005-06-29 | DBI | -0.805% | -66.0% | 145 |
| PLCE@2004-01-02 | PLCE | 0.445% | 36.5% | 179 |
| KMRT@2004-01-02 | SHLD | -0.354% | -29.0% | 101 |
| BLNK@2018-02-14 | BLNK | -0.314% | -25.8% | 25 |
| HQY@2014-07-31 | HQY | 0.298% | 24.5% | 127 |
| NEOG@2004-01-02 | NEOG | -0.283% | -23.2% | 86 |
| CMTL@2004-01-02 | CMTL | 0.276% | 22.6% | 114 |
| GME@2004-01-02 | GME | -0.258% | -21.1% | 126 |
| UNFI@2004-01-02 | UNFI | 0.258% | 21.1% | 21 |
| WOR@2004-01-02 | WOR | 0.258% | 21.1% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | DSW@2005-06-29 | DBI | -0.14551 | 33.5% | -4.8787% | -40.1% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.07602 | 52.7% | -4.0055% | -32.9% |  |
| 2020-03-24 | PLCE@2004-01-02 | PLCE | 0.13802 | 21.0% | 2.9048% | 23.8% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.02648 | 85.2% | -2.2550% | -18.5% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.04602 | 46.8% | 2.1551% | 17.7% |  |
| 2020-03-26 | AIR@2004-01-02 | AIR | 0.09911 | 21.4% | 2.1160% | 17.4% |  |
| 2013-03-20 | OMPI@2006-12-14 | OMPI | 0.07119 | 28.2% | 2.0076% | 16.5% |  |
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.11328 | 17.6% | -1.9968% | -16.4% |  |
| 2016-05-20 | IOC@2004-09-08 | IOC | 0.04892 | 37.7% | 1.8426% | 15.1% |  |
| 2020-03-30 | NEOG@2004-01-02 | NEOG | -0.11761 | 13.6% | -1.5958% | -13.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.10 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **22,080**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
