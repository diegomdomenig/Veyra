# r2_in25_sell_abnormal_breadth__raw_w21

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); control for the doubt clause: the raw count, -NS, on the same names (those with a baseline); W = 21 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -83% / 16% / -30% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / -0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.78 |
| residual Sharpe after momentum and reversal | 1.23 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.74 |
| rank IC x 100 | 0.26 | 0.05 |
| IC t-stat | 2.24 | 0.56 |
| P&L t-stat, gross, unsmoothed | 2.58 | 2.33 |
| Sharpe, gross, best-net half-life | 0.09 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.15 |
| best-net half-life | 20 | 20 |
| style R² | 0.51 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **1.23** | -0.16 | 0.02 | 0.29 |
| unsmoothed (h0) | 0.88 | 1.23 | -0.16 | 0.02 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.10 | -0.12 | -0.05 | 0.03 | 0.07 | -0.64 | -0.02 | -0.38 | -0.13 | 0.32 | 0.34 | 0.22 | 0.28 | -0.24 | 0.51 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.88 | -0.64% | 1.56% | 12.4% |
| 2 | -0.46 | 0.56 | -0.62% | 1.12% | 8.9% |
| 5 | -0.46 | 0.40 | -0.61% | 0.89% | 7.1% |
| 10 | -0.46 | 0.24 | -0.63% | 0.70% | 5.6% |
| 20 | -0.45 | 0.09 | -0.65% | 0.54% | 4.3% |
| 40 | -0.46 | -0.03 | -0.72% | 0.42% | 3.3% |
| 60 | -0.48 | -0.10 | -0.77% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.15 | 0.14 | 0.12 | 0.14 | 0.10 | 0.05 | 0.08 | 0.09 | 0.05 | 0.04 | 0.04 | 0.03 | 0.06 | 0.09 | 0.05 | 0.06 | 0.06 | 0.06 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.83 | 2.03 | 0.43 | 2.03 | 0.43 | 1.62 | 0.94 |
| 2013 | 0.27 | -0.86 | -3.11 | -0.86 | -3.11 | 0.58 | -0.27 |
| 2014 | 0.38 | 0.03 | -1.90 | 0.03 | -1.90 | -0.43 | -1.25 |
| 2015 | 0.50 | 0.51 | -0.88 | 0.51 | -0.88 | -0.86 | -1.41 |
| 2016 | -0.10 | 2.16 | 0.52 | 2.16 | 0.52 | 1.66 | 1.05 |
| 2017 | -0.09 | 0.71 | -0.99 | 0.71 | -0.99 | -0.29 | -0.95 |
| 2018 | 0.01 | -0.50 | -2.07 | -0.50 | -2.07 | -0.54 | -1.12 |
| 2019 | 0.59 | 2.64 | 1.31 | 2.64 | 1.31 | 1.12 | 0.59 |
| 2020 | 0.28 | 1.01 | 0.21 | 1.01 | 0.21 | -0.85 | -1.19 |
| 2021 | -0.12 | 0.61 | -0.57 | 0.61 | -0.57 | 0.03 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: -83% of the gross P&L (16% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.12% against 1.17%).
- Against the market: long side 0.45% a year (Sharpe 0.46), short side 0.74% (Sharpe 0.44; positive = its names lagged the market); long share 38%. Raw: long 8.31%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.68% | 0.93 | 0.30 |
| mid | 10% | 0.11% | 0.13 | 0.32 |
| high | 32% | 0.37% | 0.46 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPWR@2004-11-19 | MPWR | -0.080% | -6.9% | 2517 |
| GME@2004-01-02 | GME | -0.072% | -6.2% | 2285 |
| SNAP@2017-03-02 | SNAP | -0.063% | -5.4% | 694 |
| EWBC@2004-01-02 | EWBC | -0.048% | -4.1% | 2517 |
| NFX@2004-01-02 |  | 0.047% | 4.0% | 1801 |
| RUN@2015-08-05 | RUN | -0.045% | -3.9% | 1090 |
| AMBA@2012-10-10 | AMBA | 0.045% | 3.9% | 1797 |
| UNH@2004-01-02 | UNH | -0.045% | -3.8% | 2517 |
| AWR@2004-01-02 | AWR | -0.043% | -3.7% | 2517 |
| SMP@2004-01-02 | SMP | -0.041% | -3.5% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00361 | 134.8% | -0.4864% | -4.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00349 | 92.7% | -0.3233% | -2.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00160 | 199.7% | -0.3187% | -2.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00306 | -87.3% | 0.2670% | 2.3% | yes |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00347 | -75.5% | 0.2617% | 2.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00361 | 67.9% | -0.2449% | -2.1% |  |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | -0.00653 | 36.7% | -0.2401% | -2.1% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.00619 | 37.7% | -0.2331% | -2.0% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00387 | -60.0% | 0.2320% | 2.0% |  |
| 2020-02-04 | PBYI@2012-10-19 | PBYI | -0.00635 | 31.6% | -0.2007% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.09 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **53,790**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
