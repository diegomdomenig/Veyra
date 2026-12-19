# r2_fq88_qmj_legs__prof_vs

Control: PROF leg sized by inverse volatility.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.09 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.17 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.68 |
| IC t-stat (Newey-West, 10 lags) | 7.54 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0080 / 7.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.91 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.67 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 1.13% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.66% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.27 |
| residual Sharpe after momentum and reversal | 1.09 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.37 |
| rank IC x 100 | 0.80 | 1.07 |
| IC t-stat | 7.54 | 5.74 |
| P&L t-stat, gross, unsmoothed | 2.91 | 0.79 |
| Sharpe, gross, best-net half-life | 1.05 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.10 |
| best-net half-life | 0 | 0 |
| style R² | 0.32 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **1.09** | 0.06 | -0.04 | 0.03 |
| unsmoothed (h0) | 1.05 | 1.09 | 0.06 | -0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.18 | -0.32 | 0.10 | 0.01 | -0.20 | 0.09 | 0.12 | 0.01 | 0.19 | -0.00 | -0.16 | 0.37 | -0.06 | -0.04 | 0.32 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.67 | 1.05 | 1.13% | 0.40% | 3.2% |
| 2 | 0.59 | 0.95 | 1.00% | 0.35% | 2.8% |
| 5 | 0.54 | 0.89 | 0.92% | 0.34% | 2.7% |
| 10 | 0.51 | 0.86 | 0.86% | 0.33% | 2.6% |
| 20 | 0.51 | 0.85 | 0.84% | 0.32% | 2.5% |
| 40 | 0.53 | 0.87 | 0.86% | 0.31% | 2.5% |
| 60 | 0.55 | 0.90 | 0.90% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.76 | 0.74 | 0.73 | 0.72 | 0.72 | 0.71 | 0.70 | 0.69 | 0.68 | 0.68 | 0.67 | 0.67 | 0.66 | 0.66 | 0.66 | 0.66 | 0.66 | 0.65 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | -0.77 | -1.24 | -0.77 | -1.24 | -0.77 | -1.24 |
| 2013 | 0.31 | -0.41 | -0.99 | -0.41 | -0.99 | -0.41 | -0.99 |
| 2014 | 1.07 | 1.03 | 0.53 | 1.03 | 0.53 | 1.03 | 0.53 |
| 2015 | 0.89 | 1.49 | 1.04 | 1.49 | 1.04 | 1.49 | 1.04 |
| 2016 | 0.75 | 2.59 | 2.16 | 2.59 | 2.16 | 2.59 | 2.16 |
| 2017 | 1.21 | 1.49 | 0.99 | 1.49 | 0.99 | 1.49 | 0.99 |
| 2018 | 1.41 | 2.71 | 2.35 | 2.71 | 2.35 | 2.71 | 2.35 |
| 2019 | -0.06 | -1.72 | -2.16 | -1.72 | -2.16 | -1.72 | -2.16 |
| 2020 | 0.03 | -0.29 | -0.59 | -0.29 | -0.59 | -0.29 | -0.59 |
| 2021 | 1.89 | 3.39 | 3.13 | 3.39 | 3.13 | 3.39 | 3.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: -30% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 1.95% against 1.78%).
- Against the market: long side 1.11% a year (Sharpe 0.65), short side 0.66% (Sharpe 0.45; positive = its names lagged the market); long share 63%. Raw: long 8.97%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.76% | 0.95 | 0.28 |
| mid | 32% | 0.56% | 0.68 | 0.33 |
| high | 25% | 0.45% | 0.51 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | 0.069% | 3.9% | 2477 |
| MED@2004-01-02 | MED | 0.066% | 3.7% | 2465 |
| SRV@2004-01-02 | SCI | -0.058% | -3.3% | 2517 |
| CEY@2004-01-02 | FIS | -0.055% | -3.1% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.055% | 3.1% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.049% | -2.8% | 2517 |
| ALGN@2004-01-02 | ALGN | 0.047% | 2.7% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.045% | -2.6% | 2478 |
| CBIZ@2004-01-02 | CBZ | -0.045% | -2.5% | 2465 |
| SAM@2004-01-02 | SAM | 0.044% | 2.5% | 2481 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00091 | 171.6% | -0.1558% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00050 | 281.1% | -0.1396% | -0.8% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00177 | 58.5% | 0.1035% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00070 | 146.0% | 0.1029% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00043 | 230.9% | -0.0992% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00033 | 295.4% | -0.0988% | -0.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00110 | -89.9% | 0.0985% | 0.6% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00049 | 193.5% | -0.0949% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00055 | 168.1% | -0.0927% | -0.5% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00144 | 57.4% | 0.0825% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.90 | 0.69 | 0.79 |

## Trials

Trials in this window, every evaluation counted: **86,935**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
