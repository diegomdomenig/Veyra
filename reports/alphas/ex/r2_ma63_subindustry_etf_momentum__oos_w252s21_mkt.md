# r2_ma63_subindustry_etf_momentum__oos_w252s21_mkt

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos_w252s21, neutralised to market and style instead of industry.

Family MA, catalogue idea MA63; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.39 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.45 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 12% / 15% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.88.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.17 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.39 | 0.09 |
| residual Sharpe after momentum and reversal | 0.39 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.15 |
| rank IC x 100 | 0.22 | 0.20 |
| IC t-stat | 1.65 | 1.22 |
| P&L t-stat, gross, unsmoothed | 1.27 | 0.30 |
| Sharpe, gross, best-net half-life | 0.44 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | -0.01 |
| best-net half-life | 40 | 60 |
| style R² | 0.14 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.46 | **0.39** | 0.13 | -0.04 | 0.11 |
| unsmoothed (h0) | 0.39 | 0.34 | 0.10 | -0.04 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.08 | 0.09 | 0.06 | 0.00 | 0.01 | 0.25 | 0.11 | 0.09 | 0.08 | -0.15 | -0.17 | -0.24 | -0.19 | 0.13 | 0.14 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.39 | -0.63% | 1.28% | 10.2% |
| 2 | -0.01 | 0.39 | -0.03% | 0.69% | 5.4% |
| 5 | 0.06 | 0.39 | 0.14% | 0.52% | 4.1% |
| 10 | 0.14 | 0.42 | 0.32% | 0.43% | 3.4% |
| 20 | 0.20 | 0.46 | 0.48% | 0.35% | 2.8% |
| 40 | 0.21 | 0.44 | 0.52% | 0.31% | 2.4% |
| 60 | 0.19 | 0.41 | 0.47% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.23 | 0.23 | 0.18 | 0.21 | 0.21 | 0.19 | 0.21 | 0.23 | 0.22 | 0.23 | 0.24 | 0.24 | 0.20 | 0.19 | 0.22 | 0.20 | 0.23 | 0.23 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.32 | -0.07 | 0.42 | -0.55 | 0.36 | 0.02 |
| 2013 | 0.60 | 1.73 | 1.40 | 1.52 | 0.62 | 1.85 | 1.55 |
| 2014 | 0.16 | 1.49 | 1.20 | 1.03 | 0.11 | 1.71 | 1.48 |
| 2015 | 0.60 | 0.73 | 0.46 | 1.15 | 0.43 | 0.51 | 0.27 |
| 2016 | 0.00 | -0.31 | -0.63 | -0.48 | -1.30 | -0.15 | -0.43 |
| 2017 | 0.88 | 0.77 | 0.56 | 1.24 | 0.56 | 0.48 | 0.29 |
| 2018 | 0.51 | 1.24 | 0.96 | 0.76 | 0.03 | 1.32 | 1.06 |
| 2019 | -0.30 | -0.75 | -0.96 | -0.89 | -1.38 | -0.95 | -1.13 |
| 2020 | -0.06 | 0.15 | -0.05 | -0.10 | -0.58 | 0.11 | -0.09 |
| 2021 | -0.22 | 0.22 | -0.04 | 0.34 | -0.27 | 0.28 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.46

- Top 1% of name-days: 6% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.04% against 1.09%).
- Against the market: long side 0.65% a year (Sharpe 0.43), short side 0.43% (Sharpe 0.26; positive = its names lagged the market); long share 60%. Raw: long 8.52%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.55% | 0.56 | 0.30 |
| mid | -1% | -0.01% | -0.01 | 0.32 |
| high | 50% | 0.54% | 0.48 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.101% | 9.3% | 2285 |
| AMC@2013-12-18 | AMC | 0.048% | 4.4% | 942 |
| CLF@2004-01-02 | CLF | 0.036% | 3.3% | 2223 |
| FCX@2004-01-02 | FCX | 0.034% | 3.1% | 2497 |
| AVM@2004-01-02 |  | 0.030% | 2.8% | 2244 |
| ALNY@2004-05-28 | ALNY | 0.030% | 2.7% | 2517 |
| WLL@2004-01-02 | WLL | -0.029% | -2.7% | 2077 |
| LCC@2005-09-27 | AAL | -0.029% | -2.7% | 2516 |
| ESI@2004-01-02 | ESI | -0.028% | -2.6% | 691 |
| BCEI@2011-12-15 |  | -0.028% | -2.6% | 1044 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00107 | 193.5% | 0.2073% | 1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00136 | 134.8% | 0.1830% | 1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00073 | 230.9% | 0.1678% | 1.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00137 | 92.7% | 0.1271% | 1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00122 | 103.9% | 0.1268% | 1.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00124 | 92.6% | -0.1147% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00101 | 112.4% | 0.1138% | 1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00119 | 95.2% | 0.1137% | 1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00085 | 124.5% | -0.1063% | -1.0% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00170 | 62.1% | 0.1056% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: 15% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.87% against 0.90%).
- Against the market: long side 0.73% a year (Sharpe 0.48), short side 0.16% (Sharpe 0.10; positive = its names lagged the market); long share 82%. Raw: long 8.60%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.39% | 0.41 | 0.30 |
| mid | -8% | -0.07% | -0.07 | 0.32 |
| high | 64% | 0.57% | 0.53 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.080% | 8.9% | 2285 |
| WTW@2004-01-02 | WW | -0.040% | -4.4% | 2411 |
| LCC@2005-09-27 | AAL | -0.037% | -4.1% | 2516 |
| VRA@2010-10-21 | VRA | -0.034% | -3.8% | 1571 |
| AVM@2004-01-02 |  | 0.033% | 3.7% | 2244 |
| COH@2004-01-02 | TPR | -0.033% | -3.7% | 2517 |
| AMC@2013-12-18 | AMC | 0.032% | 3.6% | 942 |
| KORS@2011-12-15 | CPRI | -0.030% | -3.3% | 1635 |
| CONN@2004-01-02 | CONN | 0.028% | 3.2% | 1970 |
| DXPE@2004-01-02 | DXPE | 0.028% | 3.2% | 2161 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00094 | 193.5% | 0.1827% | 2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00099 | 134.8% | 0.1337% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1258% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00069 | 170.8% | -0.1177% | -1.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00117 | 92.6% | -0.1080% | -1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00104 | 103.9% | 0.1080% | 1.2% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00132 | 81.4% | 0.1074% | 1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00092 | 114.4% | -0.1058% | -1.2% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00126 | 76.6% | -0.0967% | -1.1% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00179 | 52.7% | 0.0945% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.04 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **85,920**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
