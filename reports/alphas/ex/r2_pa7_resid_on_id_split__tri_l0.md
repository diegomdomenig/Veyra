# r2_pa7_resid_on_id_split__tri_l0

Minus the centred linear 60-session kernel of the intraday PCA residual through t-1 (PA3's best form, intraday leg only).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.40** |
| Sharpe, gross, unsmoothed | 1.33 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.12 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.44 / 1.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.52 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.15 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 10.1% |
| cost-model cost a year | 2.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 1.26% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.40 | 0.88 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.33 | 0.88 |
| residual Sharpe after momentum and reversal | 1.12 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 1.44 | 0.92 |
| rank IC x 100 | 0.24 | 0.23 |
| IC t-stat | 2.52 | 2.22 |
| P&L t-stat, gross, unsmoothed | 3.15 | 2.41 |
| Sharpe, gross, best-net half-life | 1.38 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.32 |
| best-net half-life | 5 | 60 |
| style R² | 0.37 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.40 | **1.12** | 0.05 | 0.35 | 0.41 |
| unsmoothed (h0) | 1.33 | 1.05 | 0.06 | 0.46 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.28 | 0.04 | -0.11 | 0.08 | 0.22 | 0.09 | -0.53 | 0.12 | -0.13 | -0.03 | 0.11 | 0.04 | 0.08 | 0.08 | 0.37 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 1.33 | -0.71% | 3.60% | 28.6% |
| 2 | 0.45 | 1.40 | 0.93% | 1.70% | 13.5% |
| 5 | 0.58 | 1.38 | 1.11% | 1.27% | 10.1% |
| 10 | 0.54 | 1.26 | 1.00% | 1.09% | 8.6% |
| 20 | 0.47 | 1.12 | 0.88% | 0.97% | 7.7% |
| 40 | 0.40 | 0.97 | 0.79% | 0.90% | 7.1% |
| 60 | 0.38 | 0.92 | 0.78% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.24 | 0.27 | 0.26 | 0.25 | 0.25 | 0.22 | 0.20 | 0.21 | 0.22 | 0.25 | 0.20 | 0.21 | 0.18 | 0.18 | 0.18 | 0.15 | 0.10 | 0.08 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 1.38 | -0.34 | 1.36 | -2.04 | 1.89 | 0.58 |
| 2013 | 0.16 | 1.69 | -0.22 | 1.87 | -1.85 | 1.54 | 0.04 |
| 2014 | 0.35 | 0.67 | -0.78 | 0.80 | -1.95 | -0.07 | -1.22 |
| 2015 | 0.26 | 1.50 | -0.11 | 1.87 | -1.34 | 0.95 | -0.24 |
| 2016 | 0.22 | 1.43 | 0.17 | 1.09 | -1.42 | 1.39 | 0.42 |
| 2017 | 0.38 | 1.14 | -0.63 | 1.48 | -1.95 | 1.26 | -0.13 |
| 2018 | 0.48 | 2.30 | 0.76 | 2.92 | -0.07 | 1.96 | 0.76 |
| 2019 | -0.29 | 0.12 | -1.33 | -0.49 | -3.30 | 0.50 | -0.65 |
| 2020 | 0.53 | 2.08 | 1.67 | 2.11 | 1.44 | 2.09 | 1.73 |
| 2021 | 0.33 | 2.81 | 1.85 | 2.28 | 0.59 | 2.83 | 2.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.40

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.44 (return a year 2.89% against 2.89%).
- Against the market: long side 1.52% a year (Sharpe 1.46), short side 1.36% (Sharpe 1.21; positive = its names lagged the market); long share 53%. Raw: long 9.40%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.78% | 0.86 | 0.33 |
| mid | 38% | 1.09% | 1.17 | 0.33 |
| high | 35% | 1.02% | 1.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.046% | 1.6% | 2517 |
| INSM@2004-01-02 | INSM | 0.044% | 1.5% | 1985 |
| GME@2004-01-02 | GME | 0.038% | 1.3% | 2183 |
| GLNG@2004-01-02 | GLNG | 0.035% | 1.2% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.029% | 1.0% | 1775 |
| TK@2004-01-02 | TK | -0.028% | -1.0% | 1742 |
| SPWRA@2008-09-30 | SPWR | 0.027% | 0.9% | 2229 |
| GKOS@2015-06-25 | GKOS | 0.027% | 0.9% | 1293 |
| SEDG@2015-03-26 | SEDG | 0.026% | 0.9% | 1398 |
| MXWL@2004-01-02 | MXWL | -0.025% | -0.9% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00113 | 170.8% | 0.1926% | 0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00151 | 103.9% | 0.1574% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00087 | 151.2% | -0.1321% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00115 | 108.0% | -0.1238% | -0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00109 | 112.2% | -0.1220% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00040 | 295.4% | -0.1190% | -0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00089 | 130.0% | 0.1163% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1141% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00062 | 171.6% | 0.1057% | 0.4% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00130 | -74.4% | -0.0967% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.33

- Top 1% of name-days: 54% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.37 (return a year 3.12% against 3.14%).
- Against the market: long side 1.69% a year (Sharpe 1.40), short side 1.45% (Sharpe 1.16; positive = its names lagged the market); long share 54%. Raw: long 9.57%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.83% | 0.88 | 0.33 |
| mid | 38% | 1.21% | 1.13 | 0.33 |
| high | 35% | 1.10% | 1.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.050% | 1.6% | 1981 |
| TGI@2004-01-02 | TGI | 0.040% | 1.3% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.038% | 1.2% | 2517 |
| TK@2004-01-02 | TK | -0.029% | -0.9% | 1742 |
| PCR@2004-01-02 | TPC | 0.026% | 0.8% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.026% | -0.8% | 901 |
| GKOS@2015-06-25 | GKOS | 0.026% | 0.8% | 1293 |
| CSTM@2013-05-23 | CSTM | 0.026% | 0.8% | 1551 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 0.8% | 2229 |
| KMRT@2004-01-02 | SHLD | -0.026% | -0.8% | 1490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00109 | 170.8% | 0.1855% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00147 | 103.9% | 0.1523% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1203% | 0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00104 | 112.2% | -0.1170% | -0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00076 | 151.2% | -0.1147% | -0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00104 | 108.0% | -0.1119% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00064 | 171.6% | 0.1105% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00113 | 95.1% | -0.1076% | -0.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00055 | 193.5% | 0.1067% | 0.3% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00177 | 52.8% | -0.0934% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.24 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **21,002**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
