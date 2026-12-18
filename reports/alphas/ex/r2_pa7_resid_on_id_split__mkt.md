# r2_pa7_resid_on_id_split__mkt

Control: PA7 on market-demeaned overnight and intraday returns instead of PCA residuals.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.49 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.95 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / 5% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.07 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 16.5% |
| cost-model cost a year | 5.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 1.07% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.66 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.84 | 0.51 |
| residual Sharpe after momentum and reversal | 0.49 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.65 |
| rank IC x 100 | -0.00 | -0.03 |
| IC t-stat | -0.02 | -0.21 |
| P&L t-stat, gross, unsmoothed | 2.07 | 1.42 |
| Sharpe, gross, best-net half-life | 0.83 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.02 |
| best-net half-life | 10 | 20 |
| style R² | 0.45 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.95 | **0.49** | 0.05 | 0.55 | 0.67 |
| unsmoothed (h0) | 0.84 | 0.25 | 0.05 | 0.59 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.30 | 0.06 | -0.13 | 0.08 | 0.28 | -0.03 | -0.59 | 0.00 | -0.17 | 0.05 | 0.16 | 0.11 | 0.13 | 0.06 | 0.45 | -1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.11 | 0.84 | -5.42% | 7.32% | 58.1% |
| 2 | -0.74 | 0.95 | -1.85% | 4.00% | 31.7% |
| 5 | -0.28 | 0.94 | -0.70% | 2.81% | 22.3% |
| 10 | -0.10 | 0.83 | -0.25% | 2.08% | 16.5% |
| 20 | -0.11 | 0.60 | -0.28% | 1.52% | 12.1% |
| 40 | -0.25 | 0.30 | -0.62% | 1.12% | 8.9% |
| 60 | -0.34 | 0.15 | -0.84% | 0.95% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.13 | 0.14 | 0.10 | 0.00 | -0.01 | -0.01 | 0.02 | 0.04 | 0.20 | 0.19 | 0.15 | 0.12 | 0.10 | -0.00 | -0.00 | -0.15 | -0.18 | -0.14 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.25 | -2.75 | 1.48 | -4.16 | 1.21 | -0.23 |
| 2013 | 0.24 | 2.38 | -1.37 | 2.88 | -3.98 | 1.08 | -0.85 |
| 2014 | -0.17 | 0.61 | -1.66 | -0.35 | -4.59 | -0.28 | -1.41 |
| 2015 | 0.14 | 1.06 | -1.33 | 1.23 | -3.20 | 0.50 | -0.83 |
| 2016 | -0.39 | -0.10 | -2.34 | -0.15 | -4.37 | 0.25 | -0.88 |
| 2017 | 0.38 | 2.31 | -0.53 | 2.32 | -2.69 | 1.48 | -0.08 |
| 2018 | -0.17 | -0.76 | -3.43 | -0.17 | -4.72 | -1.42 | -2.72 |
| 2019 | -0.41 | 0.00 | -2.35 | -1.34 | -5.69 | 1.43 | 0.20 |
| 2020 | 0.07 | 1.60 | 0.83 | 1.66 | 0.35 | 1.22 | 0.76 |
| 2021 | 0.31 | 2.17 | 0.79 | 1.41 | -1.11 | 2.62 | 1.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.95

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 2.33% against 2.40%).
- Against the market: long side 1.25% a year (Sharpe 0.94), short side 1.15% (Sharpe 0.88; positive = its names lagged the market); long share 52%. Raw: long 9.13%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.58% | 0.54 | 0.34 |
| mid | 45% | 1.08% | 1.00 | 0.33 |
| high | 31% | 0.74% | 0.65 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.032% | 1.4% | 1467 |
| MOH@2004-01-02 | MOH | 0.032% | 1.3% | 2517 |
| TGI@2004-01-02 | TGI | 0.032% | 1.3% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.031% | -1.3% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.029% | 1.2% | 2517 |
| INSM@2004-01-02 | INSM | 0.027% | 1.1% | 2014 |
| ITCI@2014-01-31 | ITCI | 0.026% | 1.1% | 1555 |
| X@2004-01-02 | X | -0.025% | -1.1% | 2517 |
| CWEI@2004-01-02 |  | -0.025% | -1.0% | 1340 |
| WATT@2014-03-28 | WATT | 0.025% | 1.0% | 629 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00137 | 170.8% | 0.2337% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 230.9% | 0.2055% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00097 | 193.5% | 0.1882% | 0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00135 | 120.1% | -0.1619% | -0.7% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00196 | 78.6% | -0.1543% | -0.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00175 | 81.1% | -0.1415% | -0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00107 | 130.0% | 0.1396% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00125 | 109.7% | 0.1371% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00112 | 119.6% | 0.1344% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00140 | 95.1% | -0.1329% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 61% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.12% against 2.14%).
- Against the market: long side 1.12% a year (Sharpe 0.83), short side 1.03% (Sharpe 0.77; positive = its names lagged the market); long share 52%. Raw: long 8.99%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.60% | 0.54 | 0.34 |
| mid | 44% | 0.94% | 0.86 | 0.33 |
| high | 28% | 0.60% | 0.56 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.029% | -1.4% | 1338 |
| UNFI@2004-01-02 | UNFI | -0.028% | -1.3% | 2517 |
| TGI@2004-01-02 | TGI | 0.028% | 1.3% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.027% | 1.3% | 2517 |
| CLNE@2007-05-25 | CLNE | 0.027% | 1.2% | 1056 |
| ESPR@2013-06-26 | ESPR | -0.025% | -1.2% | 1697 |
| CHRS@2014-11-06 | CHRS | 0.025% | 1.2% | 1451 |
| MOH@2004-01-02 | MOH | 0.024% | 1.1% | 2517 |
| NPO@2004-01-02 | NPO | 0.023% | 1.1% | 2517 |
| LPX@2004-01-02 | LPX | -0.023% | -1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00082 | 230.9% | 0.1888% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00089 | 193.5% | 0.1723% | 0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00154 | 109.7% | 0.1688% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00129 | 119.6% | 0.1541% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00121 | 120.1% | -0.1456% | -0.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00170 | -85.4% | 0.1455% | 0.7% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00073 | 170.8% | 0.1242% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00126 | 95.1% | -0.1201% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00078 | 145.0% | 0.1124% | 0.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00124 | 88.3% | 0.1092% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.09 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **19,812**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
