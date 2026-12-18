# r2_pm7_tug_resid_z__on

Overnight leg alone: -rk(Zo), 12-1 (catalogue d).

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.70 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 254% / 12% / -17% |
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -2.70 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0029 / -2.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 0.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.03 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.05 | -0.19 |
| residual Sharpe after momentum and reversal | 0.70 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.07 |
| rank IC x 100 | -0.29 | -0.20 |
| IC t-stat | -2.70 | -1.41 |
| P&L t-stat, gross, unsmoothed | -0.16 | -0.62 |
| Sharpe, gross, best-net half-life | 0.15 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **0.70** | -0.35 | -0.04 | 0.54 |
| unsmoothed (h0) | -0.05 | 0.49 | -0.40 | -0.03 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.11 | -0.29 | -0.00 | 0.01 | -0.17 | -0.70 | 0.09 | -0.45 | 0.00 | 0.33 | 0.34 | 0.32 | 0.30 | -0.37 | 0.62 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | -0.05 | -1.10% | 0.74% | 5.9% |
| 2 | -0.34 | -0.03 | -0.76% | 0.44% | 3.5% |
| 5 | -0.28 | -0.00 | -0.62% | 0.36% | 2.9% |
| 10 | -0.23 | 0.03 | -0.50% | 0.32% | 2.5% |
| 20 | -0.17 | 0.08 | -0.37% | 0.29% | 2.3% |
| 40 | -0.11 | 0.13 | -0.24% | 0.28% | 2.2% |
| 60 | -0.09 | 0.15 | -0.19% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.28 | -0.26 | -0.26 | -0.26 | -0.25 | -0.24 | -0.23 | -0.23 | -0.21 | -0.21 | -0.21 | -0.20 | -0.19 | -0.18 | -0.18 | -0.17 | -0.17 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 1.54 | 1.17 | 0.98 | 0.32 | 1.54 | 1.17 |
| 2013 | -0.15 | 0.99 | 0.59 | 0.36 | -0.33 | 0.99 | 0.59 |
| 2014 | -0.25 | 0.52 | 0.16 | -0.09 | -0.73 | 0.52 | 0.16 |
| 2015 | -1.31 | -1.36 | -1.53 | -1.24 | -1.54 | -1.36 | -1.53 |
| 2016 | 0.19 | 2.41 | 2.21 | 2.23 | 1.82 | 2.41 | 2.21 |
| 2017 | -0.69 | -0.43 | -0.73 | -0.35 | -0.89 | -0.43 | -0.73 |
| 2018 | 0.42 | 1.77 | 1.47 | 1.48 | 0.89 | 1.77 | 1.47 |
| 2019 | 0.25 | 0.12 | -0.19 | 0.97 | 0.48 | 0.12 | -0.19 |
| 2020 | -0.55 | -0.71 | -0.90 | -0.92 | -1.25 | -0.71 | -0.90 |
| 2021 | -0.86 | -1.40 | -1.65 | -1.95 | -2.42 | -1.40 | -1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: 254% of the gross P&L (12% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.29% against 0.33%).
- Against the market: long side 0.07% a year (Sharpe 0.06), short side 0.25% (Sharpe 0.21; positive = its names lagged the market); long share 22%. Raw: long 7.94%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 234% | 0.76% | 0.85 | 0.35 |
| mid | -59% | -0.19% | -0.19 | 0.33 |
| high | -75% | -0.24% | -0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | -0.040% | -12.2% | 1590 |
| GME@2004-01-02 | GME | 0.038% | 11.6% | 2285 |
| TGH@2007-10-10 | TGH | 0.034% | 10.5% | 2517 |
| W@2014-10-02 | W | 0.033% | 10.2% | 1574 |
| AVII@2004-01-02 | SRPT | -0.032% | -9.8% | 2328 |
| MRNA@2018-12-07 | MRNA | -0.031% | -9.4% | 525 |
| NVDA@2004-01-02 | NVDA | -0.029% | -8.8% | 2517 |
| AMD@2004-01-02 | AMD | -0.029% | -8.7% | 1532 |
| MU@2004-01-02 | MU | -0.028% | -8.7% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.028% | 8.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00127 | 171.6% | -0.2176% | -6.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00131 | 146.0% | -0.1908% | -5.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00185 | 87.3% | -0.1614% | -5.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00076 | 199.7% | -0.1522% | -4.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00122 | 103.9% | -0.1263% | -3.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00116 | 96.0% | 0.1116% | 3.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00080 | 134.8% | 0.1084% | 3.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00095 | 110.5% | 0.1046% | 3.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00115 | 87.7% | 0.1005% | 3.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00071 | 140.1% | -0.0995% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: -868% of the gross P&L (11% of the absolute contributions); top 10 names: 136%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.12% against -0.12%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side -0.15% (Sharpe -0.12; positive = its names lagged the market); long share -7%. Raw: long 7.89%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -526% | 0.61% | 0.67 | 0.34 |
| mid | 193% | -0.22% | -0.20 | 0.33 |
| high | 433% | -0.50% | -0.46 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.034% | -29.7% | 2517 |
| BCEI@2011-12-15 |  | -0.033% | 28.2% | 1590 |
| NVDA@2004-01-02 | NVDA | -0.030% | 25.8% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.028% | 23.9% | 985 |
| W@2014-10-02 | W | 0.027% | -23.1% | 1574 |
| RUBI@2014-04-02 | MGNI | -0.026% | 22.8% | 944 |
| MU@2004-01-02 | MU | -0.025% | 22.1% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.025% | 22.0% | 2517 |
| AMD@2004-01-02 | AMD | -0.025% | 21.8% | 1532 |
| PENN@2004-01-02 | PENN | -0.025% | 21.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00110 | 171.6% | -0.1895% | 16.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00076 | 230.9% | 0.1759% | -15.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00119 | 146.0% | -0.1733% | 15.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00076 | 199.7% | -0.1511% | 13.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00047 | 295.4% | 0.1383% | -12.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00103 | 130.0% | 0.1346% | -11.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00146 | 87.3% | -0.1275% | 11.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00107 | 112.4% | 0.1206% | -10.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00188 | -61.9% | -0.1166% | 10.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00106 | 103.9% | -0.1100% | 9.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.34 | -0.55 |

## Trials

Trials in this window, every evaluation counted: **17,572**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
