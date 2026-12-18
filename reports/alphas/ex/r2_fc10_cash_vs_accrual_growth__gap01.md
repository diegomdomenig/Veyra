# r2_fc10_cash_vs_accrual_growth__gap01

The main score where the 10-Q came within a business day of the release (or with it), names outside at 0.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.03 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 14% / -1% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.44 |
| IC t-stat (Newey-West, 10 lags) | 4.36 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 4.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / 0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.78 |
| residual Sharpe after momentum and reversal | 0.85 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.92 |
| rank IC x 100 | 0.21 | 0.22 |
| IC t-stat | 4.36 | 4.29 |
| P&L t-stat, gross, unsmoothed | 2.76 | 2.43 |
| Sharpe, gross, best-net half-life | 0.49 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.85** | 0.06 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.88 | 0.85 | 0.06 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | 0.04 | -0.06 | 0.00 | -0.08 | 0.19 | 0.01 | 0.01 | 0.02 | -0.04 | -0.08 | -0.04 | -0.06 | 0.10 | 0.06 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.88 | 0.14% | 1.14% | 9.1% |
| 2 | -0.12 | 0.49 | -0.19% | 0.78% | 6.2% |
| 5 | -0.16 | 0.36 | -0.26% | 0.61% | 4.9% |
| 10 | -0.10 | 0.36 | -0.17% | 0.52% | 4.1% |
| 20 | -0.00 | 0.42 | -0.01% | 0.46% | 3.6% |
| 40 | 0.11 | 0.49 | 0.18% | 0.40% | 3.2% |
| 60 | 0.12 | 0.49 | 0.21% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.17 | 0.17 | 0.16 | 0.15 | 0.16 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 | 0.18 | 0.18 | 0.19 | 0.18 | 0.17 | 0.18 | 0.17 | 0.16 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.06 | 0.37 | 1.06 | 0.37 | 0.87 | 0.58 |
| 2013 | 0.24 | 1.79 | 0.80 | 1.79 | 0.80 | 2.34 | 1.93 |
| 2014 | 0.38 | 2.48 | 1.55 | 2.48 | 1.55 | 0.44 | 0.00 |
| 2015 | 0.12 | -0.20 | -1.17 | -0.20 | -1.17 | -0.39 | -0.81 |
| 2016 | 0.31 | 1.24 | 0.42 | 1.24 | 0.42 | 0.50 | 0.07 |
| 2017 | 0.20 | 1.05 | 0.15 | 1.05 | 0.15 | 1.40 | 1.05 |
| 2018 | 0.34 | 2.72 | 1.84 | 2.72 | 1.84 | 2.17 | 1.76 |
| 2019 | 0.02 | 0.27 | -0.68 | 0.27 | -0.68 | -0.30 | -0.73 |
| 2020 | -0.02 | -1.40 | -1.99 | -1.40 | -1.99 | -2.40 | -2.71 |
| 2021 | 0.49 | 1.22 | 0.49 | 1.22 | 0.49 | 1.74 | 1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 16% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.72% against 1.53%).
- Against the market: long side 0.68% a year (Sharpe 0.43), short side 0.85% (Sharpe 0.57; positive = its names lagged the market); long share 44%. Raw: long 8.54%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.80% | 0.80 | 0.31 |
| mid | 22% | 0.34% | 0.30 | 0.33 |
| high | 25% | 0.39% | 0.34 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.135% | -8.8% | 398 |
| NVAX@2004-01-02 | NVAX | 0.105% | 6.9% | 853 |
| MDR@2004-01-02 | MDR | 0.090% | 5.9% | 1426 |
| GVA@2004-01-02 | GVA | -0.074% | -4.8% | 1670 |
| TSRO@2012-06-28 |  | -0.072% | -4.7% | 932 |
| GMCR@2004-01-02 |  | 0.070% | 4.6% | 778 |
| HAR@2004-01-02 |  | 0.065% | 4.3% | 997 |
| NIHD@2004-01-02 | NIHD | -0.064% | -4.2% | 235 |
| SWN@2004-01-02 | SWN | 0.060% | 3.9% | 1495 |
| PRTA@2012-12-21 | PRTA | -0.058% | -3.8% | 1238 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00574 | 103.9% | -0.5970% | -3.9% |  |
| 2012-02-22 | CHS@2004-01-02 | CHS | 0.03159 | 16.6% | 0.5252% | 3.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00298 | 151.2% | 0.4503% | 2.9% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | -0.00988 | 37.2% | -0.3679% | -2.4% |  |
| 2012-02-02 | ANN@2004-01-02 | ANN | 0.05041 | -6.7% | -0.3386% | -2.2% |  |
| 2012-02-28 | APOL@2004-01-02 | APOL | 0.02011 | -16.3% | -0.3271% | -2.1% |  |
| 2012-05-11 | MDR@2004-01-02 | MDR | -0.02138 | 15.0% | -0.3200% | -2.1% |  |
| 2012-01-03 | WMB@2004-01-02 | WMB | -0.01675 | -18.8% | 0.3144% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00155 | 193.5% | -0.3005% | -2.0% |  |
| 2012-06-12 | FSLR@2006-11-17 | FSLR | 0.01375 | 21.2% | 0.2922% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.14 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **47,938**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
