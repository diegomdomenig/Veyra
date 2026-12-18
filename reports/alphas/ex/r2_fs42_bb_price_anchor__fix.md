# r2_fs42_bb_price_anchor__fix

ln(anchor / close of the session before the filing became available) x intensity: the gap the filing revealed, fixed while the quarter is shown (no later price moves).

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 119% / 13% / 73% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.57 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 8.0% |
| cost-model cost a year | 3.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / -0.73% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.18 | 0.21 |
| residual Sharpe after momentum and reversal | 0.44 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.21 |
| rank IC x 100 | -0.08 | -0.09 |
| IC t-stat | -1.57 | -1.65 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.69 |
| Sharpe, gross, best-net half-life | 0.18 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.30 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.18 | **0.44** | -0.37 | 0.02 | 0.30 |
| unsmoothed (h0) | 0.18 | 0.44 | -0.37 | 0.02 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.16 | -0.09 | -0.05 | 0.04 | 0.02 | -0.50 | -0.02 | -0.20 | -0.14 | 0.24 | 0.23 | 0.21 | 0.20 | -0.18 | 0.30 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.18 | -0.69% | 1.01% | 8.0% |
| 2 | -0.24 | 0.07 | -0.72% | 0.69% | 5.5% |
| 5 | -0.23 | 0.04 | -0.70% | 0.57% | 4.5% |
| 10 | -0.24 | 0.01 | -0.70% | 0.50% | 3.9% |
| 20 | -0.25 | -0.01 | -0.72% | 0.43% | 3.4% |
| 40 | -0.29 | -0.07 | -0.81% | 0.37% | 2.9% |
| 60 | -0.34 | -0.13 | -0.95% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.09 | -0.10 | -0.10 | -0.09 | -0.08 | -0.10 | -0.10 | -0.10 | -0.12 | -0.10 | -0.10 | -0.11 | -0.10 | -0.12 | -0.13 | -0.11 | -0.14 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 1.19 | 0.67 | 1.19 | 0.67 | 1.19 | 0.67 |
| 2013 | -0.13 | -0.68 | -1.25 | -0.68 | -1.25 | -0.68 | -1.25 |
| 2014 | 0.09 | -0.92 | -1.43 | -0.92 | -1.43 | -0.92 | -1.43 |
| 2015 | -0.08 | -0.47 | -0.87 | -0.47 | -0.87 | -0.47 | -0.87 |
| 2016 | -0.06 | -0.19 | -0.71 | -0.19 | -0.71 | -0.19 | -0.71 |
| 2017 | -0.12 | 0.68 | 0.21 | 0.68 | 0.21 | 0.68 | 0.21 |
| 2018 | -0.18 | -0.02 | -0.39 | -0.02 | -0.39 | -0.02 | -0.39 |
| 2019 | -0.04 | 0.50 | 0.05 | 0.50 | 0.05 | 0.50 | 0.05 |
| 2020 | -0.06 | 0.64 | 0.36 | 0.64 | 0.36 | 0.64 | 0.36 |
| 2021 | -0.15 | 0.51 | 0.13 | 0.51 | 0.13 | 0.51 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.18

- Top 1% of name-days: 119% of the gross P&L (13% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.58% against 0.56%).
- Against the market: long side 1.30% a year (Sharpe 0.47), short side -0.73% (Sharpe -0.28; positive = its names lagged the market); long share 229%. Raw: long 9.18%, short -8.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.11% | -0.08 | 0.22 |
| mid | 31% | 0.17% | 0.11 | 0.31 |
| high | 89% | 0.50% | 0.24 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRTS@2009-01-02 | VRTS | -0.174% | -30.8% | 1526 |
| QCOM@2004-01-02 | QCOM | 0.169% | 30.0% | 1493 |
| MRC@2012-04-12 | MRC | -0.119% | -21.2% | 408 |
| GCO@2004-01-02 | GCO | 0.117% | 20.7% | 820 |
| STMP@2004-01-02 | STMP | 0.109% | 19.4% | 532 |
| PVH@2004-01-02 | PVH | 0.109% | 19.3% | 720 |
| GPS@2004-01-02 | GPS | -0.106% | -18.8% | 1712 |
| PLAY@2014-10-10 | PLAY | 0.104% | 18.4% | 728 |
| CERN@2004-01-02 | CERN | 0.102% | 18.0% | 1120 |
| ILMN@2004-01-02 | ILMN | 0.101% | 18.0% | 445 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.01452 | 46.9% | -0.6807% | -12.1% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01275 | -51.4% | -0.6549% | -11.6% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.01072 | 59.8% | 0.6410% | 11.4% |  |
| 2020-03-24 | TOL@2004-01-02 | TOL | 0.01534 | 39.1% | 0.5990% | 10.6% |  |
| 2020-03-16 | TOL@2004-01-02 | TOL | 0.01682 | -29.3% | -0.4924% | -8.7% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00836 | 55.7% | 0.4654% | 8.3% |  |
| 2020-08-21 | CTR@2004-01-02 | CATO | 0.02097 | -21.5% | -0.4514% | -8.0% |  |
| 2020-10-12 | DDS@2004-01-02 | DDS | 0.01670 | 27.0% | 0.4512% | 8.0% |  |
| 2015-02-11 | PIR@2004-01-02 | PIR | 0.01811 | -24.3% | -0.4407% | -7.8% |  |
| 2021-02-09 | SYMC@2004-01-02 | NLOK | -0.06054 | 7.2% | -0.4344% | -7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.08 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **56,646**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
