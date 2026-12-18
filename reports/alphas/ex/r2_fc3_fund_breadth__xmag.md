# r2_fc3_fund_breadth__xmag

The main score minus its cross-sectional fit on the rank of the magnitude composite (__mag): does the count of improving lines matter beyond their size?.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.02 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.11 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -461% / 11% / 144% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.04 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 2.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.33% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.06 | 0.17 |
| residual Sharpe after momentum and reversal | 0.02 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.25 |
| rank IC x 100 | 0.12 | 0.31 |
| IC t-stat | 2.04 | 3.22 |
| P&L t-stat, gross, unsmoothed | 0.19 | 0.51 |
| Sharpe, gross, best-net half-life | 0.00 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.10 |
| best-net half-life | 5 | 60 |
| style R² | 0.12 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.06 | **0.02** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.06 | 0.02 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.03 | -0.16 | -0.00 | 0.03 | -0.23 | -0.02 | -0.03 | -0.09 | 0.16 | 0.10 | 0.11 | 0.18 | 0.18 | -0.13 | 0.12 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.06 | -0.81% | 0.63% | 5.0% |
| 2 | -0.61 | 0.03 | -0.72% | 0.50% | 4.0% |
| 5 | -0.59 | 0.00 | -0.71% | 0.46% | 3.7% |
| 10 | -0.61 | -0.05 | -0.74% | 0.43% | 3.4% |
| 20 | -0.66 | -0.15 | -0.83% | 0.39% | 3.1% |
| 40 | -0.69 | -0.22 | -0.88% | 0.35% | 2.8% |
| 60 | -0.69 | -0.25 | -0.91% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.10 | 0.09 | 0.09 | 0.08 | 0.08 | 0.07 | 0.07 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.63 | 0.80 | 1.63 | 0.80 | 1.17 | 0.52 |
| 2013 | -0.18 | -0.48 | -1.51 | -0.48 | -1.51 | -0.82 | -1.60 |
| 2014 | 0.17 | -0.01 | -0.98 | -0.01 | -0.98 | -0.07 | -0.83 |
| 2015 | 0.38 | 1.87 | 1.01 | 1.87 | 1.01 | 1.94 | 1.24 |
| 2016 | -0.05 | -1.24 | -2.04 | -1.24 | -2.04 | -1.13 | -1.78 |
| 2017 | 0.30 | 1.10 | 0.25 | 1.10 | 0.25 | 1.27 | 0.60 |
| 2018 | -0.26 | -0.77 | -1.50 | -0.77 | -1.50 | -0.87 | -1.45 |
| 2019 | 0.14 | 0.06 | -0.91 | 0.06 | -0.91 | -0.44 | -1.20 |
| 2020 | -0.06 | -1.37 | -1.93 | -1.37 | -1.93 | -1.43 | -1.88 |
| 2021 | 0.37 | 0.65 | 0.11 | 0.65 | 0.11 | 0.94 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.06

- Top 1% of name-days: -461% of the gross P&L (11% of the absolute contributions); top 10 names: 144%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.13% against 0.07%).
- Against the market: long side 0.33% a year (Sharpe 0.34), short side -0.27% (Sharpe -0.28; positive = its names lagged the market); long share 579%. Raw: long 8.20%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 592% | 0.41% | 0.56 | 0.32 |
| mid | -278% | -0.19% | -0.27 | 0.33 |
| high | -213% | -0.15% | -0.21 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.040% | -57.9% | 1742 |
| ENPH@2012-03-30 | ENPH | -0.035% | -50.2% | 989 |
| MAXR@2017-10-10 | MAXR | 0.033% | 47.6% | 632 |
| MDCO@2004-01-02 | MDCO | 0.030% | 43.2% | 1971 |
| WNC@2004-01-02 | WNC | 0.030% | 42.7% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.029% | 41.6% | 2245 |
| RAD@2004-01-02 | RAD | 0.027% | 38.8% | 1488 |
| GRPN@2011-11-04 | GRPN | 0.027% | 38.7% | 1069 |
| INCY@2004-01-02 | INCY | -0.027% | -38.3% | 2517 |
| PLAY@2014-10-10 | PLAY | 0.026% | 38.0% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 230.9% | -0.2138% | -30.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00120 | 112.4% | -0.1349% | -19.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00078 | 168.1% | 0.1318% | 18.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00145 | -85.4% | -0.1241% | -17.8% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00094 | 130.0% | -0.1218% | -17.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 130.4% | -0.1214% | -17.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00069 | 170.8% | -0.1172% | -16.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00114 | 92.8% | -0.1058% | -15.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00086 | 114.4% | 0.0988% | 14.2% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00149 | 64.4% | 0.0962% | 13.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.09 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **60,454**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
