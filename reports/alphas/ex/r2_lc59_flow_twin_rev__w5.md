# r2_lc59_flow_twin_rev__w5

Minus own 5-session residual move vs its non-SIC2 correlation twins, bars to t-1.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.78 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.05 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 13% / 3% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.23 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 13.4% |
| cost-model cost a year | 4.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 1.03% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.87 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.88 | 0.81 |
| residual Sharpe after momentum and reversal | 0.78 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.91 |
| rank IC x 100 | -0.03 | -0.00 |
| IC t-stat | -0.23 | -0.00 |
| P&L t-stat, gross, unsmoothed | 2.00 | 1.82 |
| Sharpe, gross, best-net half-life | 0.76 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.18 |
| best-net half-life | 20 | 20 |
| style R² | 0.54 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.99 | **0.78** | -0.11 | 0.52 | 0.55 |
| unsmoothed (h0) | 0.88 | 0.46 | -0.00 | 0.60 | 0.73 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | -0.03 | -0.09 | 0.06 | 0.22 | -0.45 | -0.43 | -0.08 | -0.32 | 0.19 | 0.27 | 0.19 | 0.10 | -0.08 | 0.54 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.06 | 0.88 | -5.41% | 7.47% | 59.3% |
| 2 | -0.69 | 0.97 | -1.83% | 4.17% | 33.1% |
| 5 | -0.20 | 0.99 | -0.55% | 3.00% | 23.8% |
| 10 | 0.04 | 0.95 | 0.12% | 2.27% | 18.0% |
| 20 | 0.09 | 0.76 | 0.26% | 1.69% | 13.4% |
| 40 | -0.00 | 0.49 | -0.00% | 1.28% | 10.2% |
| 60 | -0.06 | 0.36 | -0.19% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.01 | 0.04 | -0.01 | 0.06 | 0.01 | 0.06 | 0.05 | 0.06 | 0.01 | 0.07 | 0.02 | 0.02 | -0.02 | -0.04 | -0.04 | -0.16 | -0.24 | -0.19 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 2.04 | -0.08 | 2.45 | -3.41 | 2.76 | 1.81 |
| 2013 | 0.18 | 0.80 | -1.75 | 1.80 | -4.86 | 0.38 | -0.81 |
| 2014 | -0.35 | 1.05 | -0.86 | -0.09 | -4.95 | 0.37 | -0.67 |
| 2015 | -0.08 | -0.31 | -2.32 | 0.31 | -5.20 | -1.17 | -2.08 |
| 2016 | -0.29 | 1.49 | -0.36 | 0.42 | -4.34 | 1.37 | 0.45 |
| 2017 | 0.32 | 0.27 | -1.96 | 1.00 | -5.02 | -0.02 | -1.07 |
| 2018 | 0.16 | 0.96 | -1.02 | 1.55 | -3.75 | -0.18 | -0.99 |
| 2019 | -0.60 | 0.41 | -1.38 | -1.41 | -6.56 | 0.90 | 0.05 |
| 2020 | 0.07 | 1.31 | 0.81 | 1.52 | 0.35 | 1.22 | 0.91 |
| 2021 | 0.11 | 2.68 | 1.50 | 1.93 | -1.00 | 1.69 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.99

- Top 1% of name-days: 73% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.78% against 2.70%).
- Against the market: long side 1.38% a year (Sharpe 0.88), short side 1.32% (Sharpe 0.93; positive = its names lagged the market); long share 51%. Raw: long 9.22%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.31% | 0.28 | 0.34 |
| mid | 52% | 1.40% | 1.34 | 0.33 |
| high | 36% | 0.98% | 0.80 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.035% | 1.3% | 2517 |
| DSW@2005-06-29 | DBI | 0.033% | 1.2% | 2075 |
| OMER@2009-10-08 | OMER | 0.030% | 1.1% | 1503 |
| MXWL@2004-01-02 | MXWL | -0.029% | -1.1% | 901 |
| MTW@2004-01-02 | MTW | 0.028% | 1.0% | 2378 |
| SIGY@2004-01-02 | SIG | 0.028% | 1.0% | 2517 |
| INSP@2004-01-02 | BCOR | -0.027% | -1.0% | 2517 |
| FARO@2004-01-02 | FARO | 0.027% | 1.0% | 2517 |
| EROS@2013-11-13 | EROS | -0.026% | -1.0% | 946 |
| INGN@2014-02-14 | INGN | -0.026% | -1.0% | 1599 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00158 | 193.5% | -0.3048% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00178 | 112.4% | -0.1999% | -0.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00078 | 229.0% | -0.1785% | -0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00157 | 109.7% | 0.1727% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00130 | 130.4% | 0.1700% | 0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00219 | 74.6% | 0.1637% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1502% | 0.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00167 | 87.0% | 0.1449% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00086 | 168.1% | -0.1441% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00150 | 95.1% | -0.1428% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.88

- Top 1% of name-days: 71% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.33% against 2.31%).
- Against the market: long side 1.26% a year (Sharpe 0.84), short side 1.06% (Sharpe 0.77; positive = its names lagged the market); long share 54%. Raw: long 9.11%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.52% | 0.50 | 0.34 |
| mid | 47% | 1.09% | 0.97 | 0.33 |
| high | 30% | 0.70% | 0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.034% | -1.5% | 2249 |
| MXWL@2004-01-02 | MXWL | -0.029% | -1.2% | 901 |
| CWEI@2004-01-02 |  | -0.028% | -1.2% | 1108 |
| SLCA@2012-02-01 | SLCA | 0.028% | 1.2% | 1643 |
| VECO@2004-01-02 | VECO | 0.027% | 1.2% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.027% | 1.2% | 1158 |
| NAHC@2005-04-21 | HOLI | 0.027% | 1.2% | 2390 |
| GCO@2004-01-02 | GCO | 0.026% | 1.1% | 2517 |
| CARA@2014-01-31 | CARA | -0.026% | -1.1% | 1074 |
| UNFI@2004-01-02 | UNFI | -0.026% | -1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 230.9% | 0.2020% | 0.9% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00097 | 188.8% | -0.1825% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1406% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00118 | 112.4% | -0.1332% | -0.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00145 | -87.3% | -0.1267% | -0.5% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00141 | 87.0% | 0.1222% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1204% | 0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00148 | 81.1% | -0.1201% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00108 | 109.7% | 0.1180% | 0.5% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00139 | 82.0% | 0.1138% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.02 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **506**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
