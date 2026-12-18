# r2_fq2_cbop_true__z

The main score, winsorised z-score instead of rank (weights the tails).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -59% / 17% / -0% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.10 |
| IC t-stat (Newey-West, 10 lags) | 6.66 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 6.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.22 |
| residual Sharpe after momentum and reversal | 0.70 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.39 |
| rank IC x 100 | 0.57 | 0.85 |
| IC t-stat | 6.66 | 5.31 |
| P&L t-stat, gross, unsmoothed | 1.96 | 0.62 |
| Sharpe, gross, best-net half-life | 0.68 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.09 |
| best-net half-life | 0 | 0 |
| style R² | 0.33 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.70** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.68 | 0.70 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.13 | -0.35 | 0.10 | 0.04 | -0.24 | -0.01 | 0.03 | -0.03 | 0.17 | 0.06 | 0.02 | 0.47 | 0.07 | -0.05 | 0.33 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.43 | 0.68 | 1.11% | 0.39% | 3.1% |
| 2 | 0.38 | 0.61 | 0.98% | 0.34% | 2.7% |
| 5 | 0.34 | 0.56 | 0.86% | 0.32% | 2.5% |
| 10 | 0.29 | 0.52 | 0.75% | 0.31% | 2.5% |
| 20 | 0.28 | 0.50 | 0.70% | 0.30% | 2.4% |
| 40 | 0.33 | 0.55 | 0.81% | 0.30% | 2.4% |
| 60 | 0.38 | 0.60 | 0.91% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.56 | 0.54 | 0.53 | 0.52 | 0.52 | 0.52 | 0.52 | 0.51 | 0.50 | 0.50 | 0.49 | 0.49 | 0.48 | 0.49 | 0.49 | 0.49 | 0.49 | 0.49 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.21 | -0.10 | 0.21 | -0.10 | 0.21 | -0.10 |
| 2013 | -0.04 | 0.28 | -0.04 | 0.28 | -0.04 | 0.28 | -0.04 |
| 2014 | 0.75 | 0.27 | -0.01 | 0.27 | -0.01 | 0.27 | -0.01 |
| 2015 | 0.41 | 1.19 | 0.89 | 1.19 | 0.89 | 1.19 | 0.89 |
| 2016 | 0.53 | 0.49 | 0.20 | 0.49 | 0.20 | 0.49 | 0.20 |
| 2017 | 0.78 | -0.34 | -0.61 | -0.34 | -0.61 | -0.34 | -0.61 |
| 2018 | 1.13 | 1.88 | 1.63 | 1.88 | 1.63 | 1.88 | 1.63 |
| 2019 | 0.06 | -0.45 | -0.76 | -0.45 | -0.76 | -0.45 | -0.76 |
| 2020 | 0.22 | -0.12 | -0.34 | -0.12 | -0.34 | -0.12 | -0.34 |
| 2021 | 1.57 | 2.34 | 2.16 | 2.34 | 2.16 | 2.34 | 2.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: -59% of the gross P&L (17% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.23% against 1.76%).
- Against the market: long side 1.18% a year (Sharpe 0.51), short side 0.55% (Sharpe 0.17; positive = its names lagged the market); long share 68%. Raw: long 9.05%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.87% | 0.60 | 0.31 |
| mid | 23% | 0.40% | 0.28 | 0.34 |
| high | 27% | 0.48% | 0.36 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.109% | -6.2% | 565 |
| UBNT@2011-10-14 | UI | 0.107% | 6.1% | 2300 |
| CVNA@2017-04-28 | CVNA | -0.102% | -5.8% | 903 |
| MANH@2004-01-02 | MANH | 0.100% | 5.7% | 2480 |
| EXAS@2004-01-02 | EXAS | -0.095% | -5.4% | 2469 |
| USNA@2004-01-02 | USNA | 0.093% | 5.3% | 2466 |
| DPZ@2004-07-13 | DPZ | 0.090% | 5.1% | 2477 |
| ALNY@2004-05-28 | ALNY | -0.088% | -5.0% | 2517 |
| MED@2004-01-02 | MED | 0.081% | 4.6% | 2465 |
| ACAD@2004-05-27 | ACAD | -0.080% | -4.6% | 2245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00356 | 168.1% | -0.5985% | -3.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00445 | 130.4% | 0.5801% | 3.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00274 | 171.6% | -0.4696% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00258 | 170.8% | -0.4413% | -2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00271 | 151.2% | -0.4103% | -2.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00405 | 99.8% | 0.4040% | 2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00199 | 199.7% | 0.3972% | 2.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00264 | 145.0% | -0.3827% | -2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00258 | 130.0% | -0.3359% | -1.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00300 | 108.0% | -0.3241% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.51 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **54,854**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
