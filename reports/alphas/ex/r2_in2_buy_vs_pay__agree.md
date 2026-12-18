# r2_in2_buy_vs_pay__agree

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); +1 when the purchase is large against both pay (r >= 0.5) and market cap (>= 1 bp), -1 when small against both, else 0; decayed over 60 sessions.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.76 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.75 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 22% / 18% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 3.03 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.60 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.69 | 0.52 |
| residual Sharpe after momentum and reversal | 0.76 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.51 |
| rank IC x 100 | 0.35 | -0.01 |
| IC t-stat | 3.03 | -0.14 |
| P&L t-stat, gross, unsmoothed | 2.26 | 1.72 |
| Sharpe, gross, best-net half-life | 0.80 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.80 | **0.76** | 0.11 | -0.02 | 0.09 |
| unsmoothed (h0) | 0.69 | 0.73 | 0.08 | -0.06 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.05 | 0.15 | -0.03 | 0.01 | 0.03 | 0.27 | 0.03 | 0.20 | 0.05 | -0.20 | -0.23 | -0.26 | -0.24 | 0.15 | 0.17 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.69 | 0.22% | 0.86% | 6.8% |
| 2 | 0.19 | 0.66 | 0.37% | 0.65% | 5.1% |
| 5 | 0.22 | 0.65 | 0.43% | 0.56% | 4.5% |
| 10 | 0.26 | 0.66 | 0.50% | 0.50% | 4.0% |
| 20 | 0.31 | 0.68 | 0.57% | 0.43% | 3.4% |
| 40 | 0.40 | 0.75 | 0.71% | 0.37% | 2.9% |
| 60 | 0.46 | 0.80 | 0.80% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.36 | 0.36 | 0.39 | 0.38 | 0.36 | 0.33 | 0.31 | 0.27 | 0.26 | 0.25 | 0.26 | 0.30 | 0.28 | 0.27 | 0.28 | 0.27 | 0.27 | 0.30 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 0.62 | 0.26 | 0.79 | 0.12 | 0.62 | 0.26 |
| 2013 | 0.18 | -1.45 | -1.83 | -1.52 | -2.20 | -1.45 | -1.83 |
| 2014 | 0.88 | 1.14 | 0.75 | 1.24 | 0.58 | 1.14 | 0.75 |
| 2015 | 0.69 | 1.28 | 0.95 | 1.28 | 0.70 | 1.28 | 0.95 |
| 2016 | -0.01 | 0.74 | 0.38 | 0.70 | 0.12 | 0.74 | 0.38 |
| 2017 | 0.33 | 0.75 | 0.41 | 1.29 | 0.72 | 0.75 | 0.41 |
| 2018 | -0.20 | 0.53 | 0.19 | 0.11 | -0.49 | 0.53 | 0.19 |
| 2019 | 0.14 | 1.18 | 0.90 | 0.76 | 0.24 | 1.18 | 0.90 |
| 2020 | 0.00 | 2.13 | 1.81 | 1.94 | 1.41 | 2.13 | 1.81 |
| 2021 | 1.13 | 0.33 | 0.01 | -0.11 | -0.62 | 0.33 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.80

- Top 1% of name-days: 86% of the gross P&L (22% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.22% against 1.38%).
- Against the market: long side 0.87% a year (Sharpe 0.54), short side 0.51% (Sharpe 0.25; positive = its names lagged the market); long share 63%. Raw: long 8.75%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.98% | 0.76 | 0.35 |
| mid | -19% | -0.26% | -0.19 | 0.32 |
| high | 48% | 0.67% | 0.75 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.106% | 7.7% | 1302 |
| BLNK@2018-02-14 | BLNK | 0.095% | 6.9% | 336 |
| AVII@2004-01-02 | SRPT | 0.087% | 6.3% | 2328 |
| ITCI@2014-01-31 | ITCI | 0.083% | 6.0% | 1595 |
| EXAS@2004-01-02 | EXAS | -0.066% | -4.8% | 2517 |
| TDG@2006-03-15 | TDG | 0.063% | 4.6% | 2517 |
| PENN@2004-01-02 | PENN | -0.063% | -4.6% | 2517 |
| LC@2014-12-11 | LC | -0.063% | -4.5% | 819 |
| MDCO@2004-01-02 |  | 0.061% | 4.4% | 2034 |
| CCw@2015-06-19 | CC | -0.060% | -4.4% | 1385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00408 | 199.7% | 0.8148% | 5.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00339 | 193.5% | 0.6555% | 4.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00558 | 76.3% | -0.4257% | -3.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00442 | -81.2% | -0.3589% | -2.6% | yes |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00577 | -54.9% | 0.3168% | 2.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00469 | -64.1% | 0.3007% | 2.2% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00616 | 47.8% | -0.2945% | -2.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00253 | 112.2% | 0.2840% | 2.1% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00530 | 51.3% | 0.2719% | 2.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00401 | 66.2% | -0.2652% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 77% of the gross P&L (27% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.24% against 1.33%).
- Against the market: long side 0.96% a year (Sharpe 0.49), short side 0.38% (Sharpe 0.16; positive = its names lagged the market); long share 72%. Raw: long 8.84%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 1.25% | 0.90 | 0.35 |
| mid | -15% | -0.20% | -0.13 | 0.32 |
| high | 21% | 0.28% | 0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MDCA@2004-01-02 | MDCA | 0.110% | 8.3% | 692 |
| ARVN@2018-09-27 | ARVN | 0.099% | 7.5% | 525 |
| MWK@2019-06-12 | ATER | 0.083% | 6.3% | 169 |
| ENPH@2012-03-30 | ENPH | -0.082% | -6.2% | 989 |
| MDCO@2004-01-02 |  | 0.081% | 6.1% | 2034 |
| BLNK@2018-02-14 | BLNK | 0.078% | 5.8% | 336 |
| GTHX@2017-05-17 | GTHX | 0.075% | 5.7% | 861 |
| PENN@2004-01-02 | PENN | -0.073% | -5.5% | 2517 |
| MW@2004-01-02 | TLRD | 0.071% | 5.3% | 1948 |
| LC@2014-12-11 | LC | -0.070% | -5.2% | 819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00398 | 199.7% | 0.7958% | 6.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00558 | 95.1% | 0.5308% | 4.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00537 | 72.5% | -0.3895% | -2.9% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00475 | 76.3% | -0.3624% | -2.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00557 | -62.3% | -0.3469% | -2.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00477 | 70.5% | -0.3367% | -2.5% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00550 | -59.5% | 0.3275% | 2.5% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00591 | -54.9% | 0.3242% | 2.4% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00497 | -64.0% | -0.3182% | -2.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00367 | -81.2% | -0.2982% | -2.2% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.25 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **22,948**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
