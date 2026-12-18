# r2_in25_sell_abnormal_breadth__offseas

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 126, 378 and 630 sessions before that the issuer's Form 4 history covers (at least two) (control for the season: off-season windows); score -(NS - b) / sqrt(b + 1); W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.17 / 1.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.75 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 108% / 11% / -9% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 28% |
| event IC (scored names only), mean / t-stat | -0.0008 / -1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / -0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.73 |
| residual Sharpe after momentum and reversal | 1.17 | 1.10 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.77 |
| rank IC x 100 | -0.06 | -0.07 |
| IC t-stat | -1.11 | -1.02 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.42 |
| Sharpe, gross, best-net half-life | 0.54 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.09 |
| best-net half-life | 5 | 5 |
| style R² | 0.43 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **1.17** | -0.17 | 0.02 | 0.42 |
| unsmoothed (h0) | 0.70 | 1.17 | -0.17 | 0.02 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.07 | -0.21 | 0.03 | 0.03 | 0.01 | -0.62 | -0.04 | -0.20 | -0.14 | 0.24 | 0.25 | 0.26 | 0.21 | -0.21 | 0.43 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.70 | -0.24% | 0.85% | 6.7% |
| 2 | -0.10 | 0.59 | -0.12% | 0.61% | 4.9% |
| 5 | -0.06 | 0.54 | -0.08% | 0.52% | 4.2% |
| 10 | -0.08 | 0.46 | -0.10% | 0.47% | 3.7% |
| 20 | -0.14 | 0.33 | -0.20% | 0.42% | 3.3% |
| 40 | -0.20 | 0.20 | -0.31% | 0.38% | 3.0% |
| 60 | -0.23 | 0.14 | -0.37% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.09 | -0.10 | -0.10 | -0.08 | -0.09 | -0.08 | -0.09 | -0.09 | -0.09 | -0.08 | -0.08 | -0.09 | -0.09 | -0.10 | -0.09 | -0.10 | -0.10 | -0.11 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.61 | -0.45 | 0.61 | -0.45 | 0.65 | -0.06 |
| 2013 | -0.23 | -0.84 | -2.12 | -0.84 | -2.12 | -0.68 | -1.51 |
| 2014 | -0.01 | 1.05 | -0.13 | 1.05 | -0.13 | 0.84 | 0.05 |
| 2015 | -0.19 | 0.72 | -0.24 | 0.72 | -0.24 | 0.18 | -0.47 |
| 2016 | 0.19 | 2.50 | 1.51 | 2.50 | 1.51 | 2.62 | 1.95 |
| 2017 | -0.03 | 1.33 | 0.28 | 1.33 | 0.28 | 0.95 | 0.24 |
| 2018 | -0.17 | 1.35 | 0.25 | 1.35 | 0.25 | 1.17 | 0.44 |
| 2019 | 0.18 | 1.38 | 0.47 | 1.38 | 0.47 | 1.22 | 0.61 |
| 2020 | -0.29 | -0.18 | -0.72 | -0.18 | -0.72 | -0.47 | -0.85 |
| 2021 | -0.09 | 0.15 | -0.72 | 0.15 | -0.72 | 0.14 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: 108% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 0.90% against 0.86%).
- Against the market: long side 0.70% a year (Sharpe 0.89), short side 0.17% (Sharpe 0.20; positive = its names lagged the market); long share 81%. Raw: long 8.56%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.55% | 0.89 | 0.32 |
| mid | 36% | 0.31% | 0.45 | 0.33 |
| high | 0% | 0.00% | 0.00 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.047% | -5.4% | 2285 |
| NVTA@2015-02-12 | NVTA | -0.028% | -3.2% | 819 |
| RH@2012-11-02 | RH | 0.027% | 3.1% | 1866 |
| NVDA@2004-01-02 | NVDA | -0.027% | -3.1% | 2517 |
| OIS@2004-01-02 | OIS | 0.026% | 3.0% | 2075 |
| FLGT@2016-09-29 | FLGT | -0.026% | -3.0% | 442 |
| IMAX@2004-01-02 | IMAX | 0.025% | 2.9% | 2517 |
| APA@2004-01-02 | APA | -0.024% | -2.8% | 2496 |
| RUN@2015-08-05 | RUN | -0.024% | -2.8% | 1174 |
| VECO@2004-01-02 | VECO | 0.023% | 2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00148 | 134.8% | -0.1995% | -2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00098 | 199.7% | -0.1947% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00097 | 170.8% | 0.1655% | 1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00133 | 103.9% | -0.1386% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00082 | 168.1% | -0.1375% | -1.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00147 | 92.7% | -0.1363% | -1.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00119 | 92.6% | -0.1101% | -1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00088 | 114.4% | 0.1005% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00069 | 145.0% | 0.1003% | 1.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00145 | 67.9% | -0.0981% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.12 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **51,732**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
