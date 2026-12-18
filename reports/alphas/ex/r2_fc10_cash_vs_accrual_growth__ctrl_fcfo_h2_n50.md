# r2_fc10_cash_vs_accrual_growth__ctrl_fcfo_h2_n50

Control on the __fcf_h2_n50 book: the free-cash part alone, SUR((cfo_q - capex_q) / assets[1]).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.99** |
| Sharpe, gross, unsmoothed | 1.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.99 / 1.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.02 / 2.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 13% / 13% |
| rank IC (1 session ahead), mean | 0.0333 |
| IC information ratio, annualised | 6.24 |
| IC t-stat (Newey-West, 10 lags) | 7.75 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0333 / 7.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.29 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.99 | 2.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.99 | 2.00 |
| residual Sharpe after momentum and reversal | 1.99 | 2.01 |
| Sharpe, gross, returns clipped at ±30% | 2.02 | 2.03 |
| rank IC x 100 | 3.33 | 3.34 |
| IC t-stat | 7.75 | 7.87 |
| P&L t-stat, gross, unsmoothed | 5.29 | 5.28 |
| Sharpe, gross, best-net half-life | 0.92 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.47 |
| best-net half-life | 40 | 40 |
| style R² | 0.16 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.99 | **1.99** | 0.04 | -0.01 | 0.01 |
| unsmoothed (h0) | 1.99 | 1.99 | 0.04 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.09 | -0.00 | -0.01 | 0.03 | 0.36 | 0.01 | 0.16 | 0.04 | -0.15 | -0.13 | -0.07 | -0.13 | 0.22 | 0.16 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 1.99 | -0.03% | 3.52% | 27.9% |
| 2 | 0.15 | 1.80 | 0.21% | 2.31% | 18.4% |
| 5 | 0.26 | 1.78 | 0.39% | 2.21% | 17.6% |
| 10 | -0.44 | 1.13 | -0.67% | 2.24% | 17.8% |
| 20 | -0.10 | 1.29 | -0.17% | 2.10% | 16.7% |
| 40 | 0.52 | 0.92 | 0.95% | 0.50% | 4.0% |
| 60 | 0.48 | 0.88 | 0.87% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 3.33 | 2.00 | 0.86 | 1.01 | 1.08 | 0.70 | 0.87 | 0.65 | 0.53 | 1.32 | 1.09 | 0.02 | 0.19 | 0.08 | 0.01 | 0.55 | 0.49 | 0.27 | -0.17 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.32 | 0.25 | -2.29 | 0.25 | -2.29 | 2.58 | 2.11 |
| 2013 | 4.03 | 2.71 | 0.11 | 2.71 | 0.11 | 0.57 | 0.04 |
| 2014 | 2.71 | 1.70 | -0.16 | 1.70 | -0.16 | 0.63 | 0.12 |
| 2015 | 4.80 | 3.64 | 1.51 | 3.64 | 1.51 | 3.30 | 2.81 |
| 2016 | 5.58 | 2.86 | 1.26 | 2.86 | 1.26 | -0.72 | -1.15 |
| 2017 | 7.64 | 4.84 | 3.20 | 4.84 | 3.20 | 0.91 | 0.49 |
| 2018 | 4.10 | 2.38 | -0.03 | 2.38 | -0.03 | 1.88 | 1.44 |
| 2019 | 0.78 | 1.39 | -1.13 | 1.39 | -1.13 | 0.59 | 0.26 |
| 2020 | 0.83 | 0.44 | -1.18 | 0.44 | -1.18 | -1.05 | -1.39 |
| 2021 | 1.00 | -0.01 | -1.78 | -0.01 | -1.78 | 1.67 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.99

- Top 1% of name-days: 6% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 2.02 (return a year 3.49% against 3.54%).
- Against the market: long side 2.02% a year (Sharpe 1.47), short side 1.52% (Sharpe 1.11; positive = its names lagged the market); long share 57%. Raw: long 2.40%, short 1.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 1.85% | 1.61 | 0.06 |
| mid | 17% | 0.59% | 0.59 | 0.07 |
| high | 31% | 1.10% | 1.20 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OLG@2004-01-02 | BRS | 0.116% | 3.3% | 26 |
| CLSK@2020-01-24 | CLSK | -0.091% | -2.6% | 4 |
| ENTA@2013-03-21 | ENTA | 0.090% | 2.5% | 38 |
| BIIB@2004-01-02 | BIIB | 0.076% | 2.1% | 42 |
| VNDA@2006-04-12 | VNDA | -0.069% | -2.0% | 56 |
| MXL@2010-03-24 | MXL | 0.069% | 1.9% | 47 |
| GTIV@2004-01-02 | GTIV | 0.069% | 1.9% | 8 |
| ONE@2010-06-17 | ONE | 0.066% | 1.9% | 6 |
| FOE@2004-01-02 | FOE | 0.064% | 1.8% | 65 |
| UIS@2004-01-02 | UIS | 0.054% | 1.5% | 72 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.03157 | 25.9% | -0.8166% | -2.3% |  |
| 2016-02-10 | OLG@2004-01-02 | BRS | -0.04680 | -14.2% | 0.6632% | 1.9% |  |
| 2014-05-15 | ONE@2010-06-17 | ONE | -0.02422 | -24.9% | 0.6018% | 1.7% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | 0.00966 | 61.9% | 0.5982% | 1.7% |  |
| 2016-02-16 | CRAY@2004-01-02 | CRAY | -0.02763 | 19.7% | -0.5431% | -1.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00503 | 95.9% | -0.4826% | -1.4% |  |
| 2016-02-16 | VSAT@2004-01-02 | VSAT | -0.03897 | 11.8% | -0.4593% | -1.3% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00636 | 69.6% | 0.4429% | 1.3% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00577 | -75.5% | 0.4354% | 1.2% |  |
| 2020-04-30 | OMC@2004-01-02 | OMC | -0.05936 | -7.1% | 0.4189% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 6.40 | 2.65 | 2.95 |

## Trials

Trials in this window, every evaluation counted: **51,186**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
