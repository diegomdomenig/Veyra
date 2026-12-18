# r2_pm33_hi52_recency__near

rk(recency) + rk(nearness to the 252-session closing high), as of t-6.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.12 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 13% / 25% |
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 3.78 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0075 / 3.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / 0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | 0.01 |
| residual Sharpe after momentum and reversal | 0.12 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.19 |
| rank IC x 100 | 0.75 | 1.09 |
| IC t-stat | 3.78 | 3.87 |
| P&L t-stat, gross, unsmoothed | 0.63 | 0.03 |
| Sharpe, gross, best-net half-life | 0.38 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.89 | 0.90 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.38 | **0.12** | 0.85 | -0.02 | 0.94 |
| unsmoothed (h0) | 0.20 | -0.14 | 0.76 | -0.12 | 0.84 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.17 | 0.11 | 0.02 | -0.04 | -0.06 | 0.90 | -0.00 | 0.39 | 0.23 | -0.36 | -0.37 | -0.26 | -0.27 | 0.27 | 0.89 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.20 | -0.92% | 1.42% | 11.3% |
| 2 | -0.02 | 0.22 | -0.09% | 0.69% | 5.5% |
| 5 | 0.06 | 0.26 | 0.24% | 0.51% | 4.1% |
| 10 | 0.13 | 0.30 | 0.50% | 0.42% | 3.4% |
| 20 | 0.17 | 0.33 | 0.67% | 0.37% | 2.9% |
| 40 | 0.20 | 0.35 | 0.81% | 0.33% | 2.7% |
| 60 | 0.24 | 0.38 | 0.95% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.76 | 0.75 | 0.78 | 0.77 | 0.78 | 0.81 | 0.83 | 0.83 | 0.82 | 0.82 | 0.84 | 0.85 | 0.86 | 0.86 | 0.88 | 0.87 | 0.87 | 0.88 | 0.88 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 0.36 | 0.17 | -0.19 | -0.68 | 0.36 | 0.17 |
| 2013 | 0.75 | 0.45 | 0.23 | 0.96 | -0.15 | 0.45 | 0.23 |
| 2014 | 0.51 | 0.22 | -0.02 | 0.71 | -0.10 | 0.22 | -0.02 |
| 2015 | 2.04 | 1.62 | 1.48 | 1.56 | 1.18 | 1.62 | 1.48 |
| 2016 | -0.19 | -1.31 | -1.47 | -1.21 | -1.70 | -1.31 | -1.47 |
| 2017 | 0.54 | 1.08 | 0.90 | 0.24 | -0.40 | 1.08 | 0.90 |
| 2018 | 1.06 | 0.84 | 0.68 | 1.05 | 0.55 | 0.84 | 0.68 |
| 2019 | 0.26 | -0.17 | -0.30 | -0.34 | -0.70 | -0.17 | -0.30 |
| 2020 | 0.81 | 0.26 | 0.16 | -0.19 | -0.41 | 0.26 | 0.16 |
| 2021 | 1.15 | 0.77 | 0.63 | 0.37 | -0.16 | 0.77 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.38

- Top 1% of name-days: -72% of the gross P&L (13% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.49% against 1.52%).
- Against the market: long side 1.12% a year (Sharpe 0.50), short side 0.41% (Sharpe 0.22; positive = its names lagged the market); long share 73%. Raw: long 8.98%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.03 | 0.34 |
| mid | 73% | 1.11% | 0.63 | 0.35 |
| high | 25% | 0.38% | 0.21 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.057% | 3.7% | 695 |
| IMMU@2004-01-02 |  | 0.040% | 2.6% | 926 |
| AEGR@2010-10-22 | AEGR | 0.040% | 2.6% | 817 |
| NVAX@2004-01-02 | NVAX | 0.036% | 2.4% | 985 |
| BLUE@2013-06-19 | BLUE | 0.036% | 2.4% | 1868 |
| FATE@2013-10-01 | FATE | 0.034% | 2.3% | 775 |
| OMI@2004-01-02 | OMI | 0.034% | 2.2% | 2367 |
| CCw@2015-06-19 | CC | 0.034% | 2.2% | 1385 |
| ENPH@2012-03-30 | ENPH | 0.033% | 2.2% | 989 |
| TWST@2018-10-31 | TWST | 0.032% | 2.1% | 464 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00154 | 199.7% | 0.3084% | 2.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00158 | 140.1% | 0.2217% | 1.5% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00242 | 70.5% | 0.1704% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1647% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00068 | 193.5% | -0.1309% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1298% | 0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00131 | 98.0% | 0.1282% | 0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00072 | 172.2% | 0.1239% | 0.8% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00195 | 61.9% | 0.1206% | 0.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00146 | -81.2% | -0.1185% | -0.8% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -130% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.73% against 0.74%).
- Against the market: long side 0.74% a year (Sharpe 0.34), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 98%. Raw: long 8.61%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.06% | 0.05 | 0.34 |
| mid | 76% | 0.56% | 0.37 | 0.34 |
| high | 16% | 0.12% | 0.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.036% | 4.8% | 695 |
| IMMU@2004-01-02 |  | 0.033% | 4.4% | 926 |
| BLUE@2013-06-19 | BLUE | 0.032% | 4.3% | 1868 |
| AEGR@2010-10-22 | AEGR | 0.029% | 3.9% | 817 |
| CCw@2015-06-19 | CC | 0.029% | 3.9% | 1385 |
| ITCI@2014-01-31 | ITCI | -0.029% | -3.9% | 1595 |
| TUP@2004-01-02 | TUP | 0.026% | 3.5% | 2368 |
| CARA@2014-01-31 | CARA | -0.026% | -3.5% | 1382 |
| MGNX@2013-10-10 | MGNX | -0.026% | -3.5% | 1742 |
| SDRL@2010-04-15 | SDRL | 0.026% | 3.4% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00115 | 199.7% | 0.2300% | 3.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00115 | 140.1% | 0.1610% | 2.2% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00186 | -82.8% | -0.1540% | -2.1% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00115 | 130.0% | -0.1497% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1454% | -2.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00173 | 74.1% | 0.1280% | 1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00073 | 172.2% | 0.1257% | 1.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00158 | -75.9% | -0.1199% | -1.6% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00190 | 61.9% | 0.1175% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00068 | 171.6% | -0.1172% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.67 | 1.03 |

## Trials

Trials in this window, every evaluation counted: **26,826**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
