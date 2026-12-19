# r2_ma63_subindustry_etf_momentum__oos_w252s21_mkt

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos_w252s21, neutralised to market and style instead of industry.

Family MA, catalogue idea MA63; neutralisation: market+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.30** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.24 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.21 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 10% / 33% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.09 |
| Sharpe, net, traded one session later | 1.07 |
| Sharpe, net of the cost model ($100M) | 0.94 |
| annual return, net of 5 bps | 2.96% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.00% / 0.56% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 81% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.96.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.30 | 1.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.38 | 0.41 |
| residual Sharpe after momentum and reversal | 1.24 | 1.34 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 1.17 |
| rank IC x 100 | 0.10 | 0.22 |
| IC t-stat | 0.40 | 0.79 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.76 |
| Sharpe, gross, best-net half-life | 1.30 | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.09 | 1.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.30 | **1.24** | 0.13 | -0.07 | 0.13 |
| unsmoothed (h0) | 0.38 | 0.31 | 0.07 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.13 | 0.12 | -0.11 | 0.16 | -0.25 | 0.28 | 0.18 | -0.15 | 0.13 | -0.04 | -0.10 | -0.18 | -0.21 | -0.11 | 0.28 | 1.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.38 | -0.51% | 1.28% | 10.1% |
| 2 | 0.11 | 0.45 | 0.28% | 0.67% | 5.3% |
| 5 | 0.30 | 0.59 | 0.81% | 0.52% | 4.1% |
| 10 | 0.52 | 0.78 | 1.38% | 0.44% | 3.5% |
| 20 | 0.78 | 1.01 | 2.04% | 0.38% | 3.0% |
| 40 | 0.99 | 1.21 | 2.63% | 0.33% | 2.7% |
| 60 | 1.09 | 1.30 | 2.96% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.16 | 0.21 | 0.20 | 0.17 | 0.24 | 0.26 | 0.30 | 0.30 | 0.32 | 0.36 | 0.25 | 0.31 | 0.35 | 0.39 | 0.38 | 0.33 | 0.25 | 0.23 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.29 | 2.09 | 1.89 | 0.98 | 0.54 | 2.09 | 1.89 |
| 2023 | -0.09 | 0.35 | 0.12 | -0.41 | -1.18 | 0.35 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.30

- Top 1% of name-days: 29% of the gross P&L (10% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 3.19% against 3.53%).
- Against the market: long side 3.00% a year (Sharpe 1.47), short side 0.56% (Sharpe 0.30; positive = its names lagged the market); long share 84%. Raw: long 3.91%, short -0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 1.00% | 0.70 | 0.32 |
| mid | 35% | 1.23% | 1.12 | 0.31 |
| high | 37% | 1.30% | 0.92 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.181% | 5.1% | 439 |
| IMGN@2004-01-02 | IMGN | 0.155% | 4.4% | 210 |
| PRVB@2018-07-24 |  | 0.136% | 3.8% | 81 |
| BBIO@2019-06-27 | BBIO | 0.134% | 3.8% | 246 |
| AMC@2013-12-18 | AMC | 0.116% | 3.3% | 417 |
| SIVB@2004-01-02 |  | 0.093% | 2.6% | 314 |
| ELF@2016-09-22 | ELF | 0.093% | 2.6% | 501 |
| WTW@2004-01-02 | WW | 0.092% | 2.6% | 335 |
| HMST@2012-02-10 | HMST | 0.086% | 2.4% | 461 |
| SFIX@2017-11-17 | SFIX | 0.082% | 2.3% | 188 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00116 | 259.7% | 0.3015% | 4.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00103 | 198.9% | 0.2053% | 2.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00146 | 135.8% | 0.1982% | 2.8% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00117 | 109.2% | 0.1275% | 1.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00091 | 124.8% | 0.1134% | 1.6% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00134 | -83.1% | -0.1117% | -1.6% | yes |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00124 | 87.5% | 0.1088% | 1.5% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00143 | 75.9% | 0.1082% | 1.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00103 | 82.8% | 0.0854% | 1.2% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00083 | 92.9% | -0.0771% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 63% of the gross P&L (9% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.84% against 1.01%).
- Against the market: long side 1.56% a year (Sharpe 0.86), short side -0.52% (Sharpe -0.25; positive = its names lagged the market); long share 150%. Raw: long 2.47%, short -1.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.00 | 0.32 |
| mid | 49% | 0.49% | 0.45 | 0.31 |
| high | 52% | 0.52% | 0.41 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | 0.136% | 13.4% | 501 |
| RETA@2016-05-26 |  | 0.133% | 13.1% | 439 |
| SFIX@2017-11-17 | SFIX | 0.106% | 10.5% | 188 |
| PRVB@2018-07-24 |  | 0.103% | 10.2% | 81 |
| OSTK@2004-01-02 | BYON | 0.093% | 9.2% | 501 |
| CTRN@2005-05-18 | CTRN | -0.089% | -8.8% | 501 |
| MNDL@2013-06-12 | APPS | -0.086% | -8.4% | 461 |
| BBIO@2019-06-27 | BBIO | 0.084% | 8.3% | 246 |
| AMC@2013-12-18 | AMC | 0.083% | 8.2% | 417 |
| BBBY@2004-01-02 | BBBY | 0.078% | 7.7% | 190 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00087 | 259.7% | 0.2268% | 11.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00071 | 198.9% | 0.1409% | 7.0% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00118 | 87.5% | 0.1035% | 5.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00094 | 109.2% | 0.1025% | 5.1% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00105 | 81.7% | -0.0856% | -4.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00031 | 268.1% | -0.0831% | -4.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00059 | 135.8% | 0.0801% | 4.0% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00080 | 81.8% | -0.0657% | -3.3% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | -0.00141 | 44.9% | -0.0631% | -3.1% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.00124 | 49.2% | -0.0611% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.17 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **6,546**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
