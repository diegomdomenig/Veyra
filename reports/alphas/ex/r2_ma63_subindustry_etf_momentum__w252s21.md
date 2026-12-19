# r2_ma63_subindustry_etf_momentum__w252s21

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: spread sums over rows t-252 .. t-22 (skip the last month).

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.24** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.04 / -0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.24 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -48% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.44 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | -0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.01 | -0.34 |
| residual Sharpe after momentum and reversal | -0.04 | -0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | -0.16 |
| rank IC x 100 | 0.17 | 0.16 |
| IC t-stat | 1.44 | 0.90 |
| P&L t-stat, gross, unsmoothed | -0.02 | -1.06 |
| Sharpe, gross, best-net half-life | 0.24 | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.24 | **-0.04** | 0.37 | -0.01 | 0.55 |
| unsmoothed (h0) | -0.01 | -0.47 | 0.38 | 0.02 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | 0.10 | -0.03 | 0.03 | -0.05 | 0.67 | 0.02 | 0.28 | 0.09 | -0.28 | -0.33 | -0.24 | -0.23 | 0.25 | 0.50 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | -0.01 | -1.68% | 1.42% | 11.3% |
| 2 | -0.41 | -0.00 | -0.94% | 0.69% | 5.5% |
| 5 | -0.32 | 0.00 | -0.74% | 0.50% | 4.0% |
| 10 | -0.26 | 0.03 | -0.58% | 0.40% | 3.2% |
| 20 | -0.17 | 0.09 | -0.38% | 0.33% | 2.6% |
| 40 | -0.07 | 0.17 | -0.16% | 0.29% | 2.3% |
| 60 | 0.01 | 0.24 | 0.01% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.16 | 0.15 | 0.17 | 0.17 | 0.17 | 0.17 | 0.18 | 0.19 | 0.17 | 0.17 | 0.17 | 0.16 | 0.17 | 0.17 | 0.20 | 0.18 | 0.17 | 0.17 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.34 | -0.63 | -0.84 | -1.72 | -0.34 | -0.63 |
| 2013 | -0.20 | 0.84 | 0.39 | -0.36 | -1.76 | 0.84 | 0.39 |
| 2014 | 0.02 | -0.47 | -0.90 | -0.79 | -2.28 | -0.47 | -0.90 |
| 2015 | 1.04 | 2.12 | 1.92 | 1.84 | 1.22 | 2.12 | 1.92 |
| 2016 | -0.30 | -0.85 | -1.04 | -1.64 | -2.32 | -0.85 | -1.04 |
| 2017 | 0.46 | 0.35 | 0.03 | 0.80 | -0.46 | 0.35 | 0.03 |
| 2018 | 0.42 | 0.48 | 0.21 | 0.72 | -0.03 | 0.48 | 0.21 |
| 2019 | -0.01 | -0.39 | -0.59 | -0.68 | -1.34 | -0.39 | -0.59 |
| 2020 | 0.54 | 0.79 | 0.60 | 0.04 | -0.33 | 0.79 | 0.60 |
| 2021 | -0.13 | -0.31 | -0.55 | 0.34 | -0.27 | -0.31 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.24

- Top 1% of name-days: -48% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.55% against 0.54%).
- Against the market: long side 0.64% a year (Sharpe 0.48), short side -0.09% (Sharpe -0.06; positive = its names lagged the market); long share 117%. Raw: long 8.50%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.36% | 0.34 | 0.29 |
| mid | -16% | -0.09% | -0.09 | 0.32 |
| high | 49% | 0.27% | 0.20 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -9.5% | 2285 |
| POOL@2004-01-02 | POOL | 0.035% | 6.5% | 2517 |
| CCXI@2012-02-08 | CCXI | -0.033% | -6.0% | 165 |
| CLR@2007-05-15 | CLR | 0.032% | 5.9% | 2517 |
| BCEI@2011-12-15 |  | -0.030% | -5.6% | 1275 |
| AVII@2004-01-02 | SRPT | 0.030% | 5.6% | 2013 |
| AIR@2004-01-02 | AIR | -0.029% | -5.4% | 2517 |
| IEX@2004-01-02 | IEX | 0.026% | 4.8% | 2517 |
| AMD@2004-01-02 | AMD | 0.026% | 4.8% | 1532 |
| BYD@2004-01-02 | BYD | 0.025% | 4.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00175 | 96.0% | -0.1683% | -3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00086 | 171.6% | -0.1484% | -2.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1462% | 2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00086 | 146.0% | 0.1256% | 2.3% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00153 | -75.5% | 0.1155% | 2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00082 | 134.8% | -0.1108% | -2.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00105 | 103.9% | -0.1096% | -2.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00124 | -84.5% | -0.1046% | -1.9% | yes |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00117 | 88.3% | 0.1032% | 1.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00089 | 108.0% | 0.0964% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 3348% of the gross P&L (12% of the absolute contributions); top 10 names: 1177%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against -0.01%).
- Against the market: long side 0.50% a year (Sharpe 0.37), short side -0.52% (Sharpe -0.31; positive = its names lagged the market); long share -2204%. Raw: long 8.37%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 982% | -0.12% | -0.12 | 0.29 |
| mid | 461% | -0.06% | -0.06 | 0.32 |
| high | -1343% | 0.16% | 0.12 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.040% | 327.7% | 2285 |
| BCEI@2011-12-15 |  | -0.036% | 292.1% | 1275 |
| AIR@2004-01-02 | AIR | -0.034% | 273.7% | 2517 |
| HXL@2004-01-02 | HXL | -0.032% | 264.5% | 2517 |
| CASH@2005-01-12 | CASH | -0.032% | 260.2% | 942 |
| BYD@2004-01-02 | BYD | 0.031% | -250.8% | 2517 |
| ARC@2004-02-12 | HTH | -0.028% | 229.1% | 2517 |
| PENN@2004-01-02 | PENN | 0.027% | -222.7% | 2517 |
| VLO@2004-01-02 | VLO | -0.027% | 222.0% | 2517 |
| CLR@2007-05-15 | CLR | 0.027% | -219.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00090 | 171.6% | -0.1547% | 126.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00130 | 112.2% | 0.1458% | -119.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1256% | -102.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00079 | 146.0% | 0.1153% | -94.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00117 | 95.2% | 0.1113% | -91.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00113 | 98.0% | 0.1108% | -90.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00109 | 96.0% | -0.1050% | 85.8% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00142 | 72.9% | 0.1035% | -84.6% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | -0.00135 | 71.9% | -0.0968% | 79.1% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | -0.00160 | 58.6% | -0.0938% | 76.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.11 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **84,562**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
