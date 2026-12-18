# r2_pa5_two_level_resid__1530_c4_exj

__1530_c4 with no position for 5 sessions after a JUMP day ([exJ]).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.71** |
| Sharpe, gross, unsmoothed | 1.67 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.71 / 1.52 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.72 / 1.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 18% / -0% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 3.40 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.13% |
| daily turnover | 7.2% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 1.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.71 | 1.44 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | 1.67 | 1.44 |
| residual Sharpe after momentum and reversal | 1.71 | 1.34 |
| Sharpe, gross, returns clipped at ±30% | 1.72 | 1.49 |
| rank IC x 100 | 0.21 | 0.22 |
| IC t-stat | 3.40 | 3.34 |
| P&L t-stat, gross, unsmoothed | 4.22 | 3.76 |
| Sharpe, gross, best-net half-life | 1.37 | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.67 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.71 | **1.71** | -0.09 | 0.29 | 0.38 |
| unsmoothed (h0) | 1.67 | 1.52 | 0.01 | 0.37 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.25 | -0.01 | -0.09 | 0.06 | 0.16 | -0.53 | -0.31 | -0.20 | -0.22 | 0.22 | 0.30 | 0.18 | 0.22 | -0.09 | 0.45 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.23 | 1.67 | -4.75% | 8.06% | 64.0% |
| 2 | -0.63 | 1.59 | -1.30% | 4.35% | 34.5% |
| 5 | 0.04 | 1.69 | 0.08% | 3.04% | 24.1% |
| 10 | 0.42 | 1.71 | 0.80% | 2.21% | 17.6% |
| 20 | 0.61 | 1.62 | 1.09% | 1.57% | 12.4% |
| 40 | 0.66 | 1.46 | 1.13% | 1.10% | 8.8% |
| 60 | 0.68 | 1.37 | 1.13% | 0.90% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.05 | 0.03 | 0.03 | 0.00 | 0.01 | 0.06 | 0.07 | 0.04 | 0.05 | 0.04 | 0.05 | 0.07 | 0.05 | 0.06 | -0.01 | 0.03 | -0.05 | -0.11 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 2.40 | 0.67 | 3.58 | -3.07 | 2.19 | 1.44 |
| 2013 | 0.32 | 2.23 | 0.09 | 2.79 | -5.06 | 1.65 | 0.75 |
| 2014 | 0.25 | 0.19 | -1.68 | 0.54 | -5.31 | 0.27 | -0.67 |
| 2015 | 0.43 | -0.08 | -1.70 | 2.78 | -3.07 | -0.75 | -1.40 |
| 2016 | -0.06 | 2.12 | 0.57 | 0.94 | -4.41 | 2.66 | 1.95 |
| 2017 | 0.35 | 1.79 | -0.15 | 2.73 | -4.39 | 0.75 | -0.16 |
| 2018 | -0.26 | 0.88 | -0.98 | 0.41 | -5.50 | 1.47 | 0.66 |
| 2019 | 0.13 | 2.78 | 1.12 | 1.71 | -4.05 | 2.18 | 1.45 |
| 2020 | 0.39 | 2.71 | 2.10 | 2.37 | 0.73 | 2.44 | 2.00 |
| 2021 | 0.04 | 2.42 | 1.01 | 1.80 | -2.51 | 0.46 | -0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.71

- Top 1% of name-days: 77% of the gross P&L (18% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.72 (return a year 3.20% against 3.26%).
- Against the market: long side 1.81% a year (Sharpe 0.98), short side 1.46% (Sharpe 0.92; positive = its names lagged the market); long share 55%. Raw: long 9.67%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.64% | 0.75 | 0.22 |
| mid | 40% | 1.31% | 1.38 | 0.33 |
| high | 40% | 1.31% | 1.25 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UAUA@2006-02-02 | UAL | 0.071% | 2.2% | 2517 |
| WLT@2004-01-02 | WLT | -0.060% | -1.8% | 627 |
| SPR@2006-11-21 | SPR | -0.058% | -1.8% | 2517 |
| PBF@2012-12-13 | PBF | 0.048% | 1.5% | 1765 |
| CMA@2004-01-02 | CMA | -0.048% | -1.5% | 2517 |
| CRSP@2016-10-19 | CRSP | -0.048% | -1.5% | 861 |
| BTE@2006-03-27 | BTE | -0.046% | -1.4% | 943 |
| SPWRA@2008-09-30 | SPWR | 0.044% | 1.4% | 2120 |
| GLNG@2004-01-02 | GLNG | 0.044% | 1.3% | 2184 |
| CLR@2007-05-15 | CLR | 0.042% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00545 | 53.0% | 0.2888% | 0.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00239 | 83.0% | 0.1982% | 0.6% |  |
| 2021-10-29 | DNJR@2018-03-20 | BTBT | 0.00398 | 41.8% | 0.1662% | 0.5% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00238 | 69.1% | 0.1643% | 0.5% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00321 | 50.4% | 0.1619% | 0.5% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00244 | 64.9% | 0.1585% | 0.5% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00240 | 60.5% | 0.1449% | 0.4% |  |
| 2021-03-15 | SJR@2004-01-02 | SJR | -0.00350 | 41.4% | -0.1449% | -0.4% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.00240 | 59.3% | -0.1423% | -0.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00163 | -85.4% | -0.1388% | -0.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 1.67

- Top 1% of name-days: 52% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.72 (return a year 3.54% against 3.56%).
- Against the market: long side 1.78% a year (Sharpe 0.92), short side 1.79% (Sharpe 1.03; positive = its names lagged the market); long share 50%. Raw: long 9.66%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.24% | 1.37 | 0.22 |
| mid | 30% | 1.05% | 1.00 | 0.33 |
| high | 36% | 1.27% | 1.10 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAVE@2011-05-26 | SAVE | -0.052% | -1.5% | 2062 |
| LRN@2007-12-13 | LRN | -0.052% | -1.5% | 957 |
| WYNw@2006-07-19 | TNL | 0.050% | 1.4% | 2203 |
| SCTY@2012-12-13 |  | -0.049% | -1.4% | 576 |
| WLT@2004-01-02 | WLT | -0.048% | -1.3% | 622 |
| DB@2004-01-02 | DB | -0.043% | -1.2% | 1604 |
| GGC@2004-01-02 | AXLL | -0.042% | -1.2% | 407 |
| PAAS@2004-01-02 | PAAS | 0.042% | 1.2% | 2396 |
| TEN@2004-01-02 | TEN | 0.040% | 1.1% | 1890 |
| CRSP@2016-10-19 | CRSP | -0.040% | -1.1% | 744 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00326 | -62.8% | -0.2050% | -0.6% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00307 | 53.0% | 0.1629% | 0.5% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.00317 | 51.2% | 0.1624% | 0.5% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00219 | 71.5% | 0.1566% | 0.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00174 | 83.0% | -0.1443% | -0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00130 | 108.0% | 0.1408% | 0.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00150 | 92.8% | 0.1391% | 0.4% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00200 | 69.1% | 0.1381% | 0.4% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | -0.00233 | 59.1% | -0.1377% | -0.4% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00224 | -58.4% | -0.1307% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.17 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **13,918**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
