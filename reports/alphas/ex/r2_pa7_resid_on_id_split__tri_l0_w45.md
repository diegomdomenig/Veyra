# r2_pa7_resid_on_id_split__tri_l0_w45

__tri_l0 with a 45-session kernel (plateau check).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.31** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.02 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.36 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.19 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.80 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 8.9% |
| cost-model cost a year | 2.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 1.33% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 0.95 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | 1.19 | 0.81 |
| residual Sharpe after momentum and reversal | 1.02 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.36 | 0.99 |
| rank IC x 100 | 0.20 | 0.18 |
| IC t-stat | 2.19 | 1.81 |
| P&L t-stat, gross, unsmoothed | 2.80 | 2.15 |
| Sharpe, gross, best-net half-life | 1.23 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.45 |
| best-net half-life | 40 | 60 |
| style R² | 0.30 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.31 | **1.02** | 0.03 | 0.26 | 0.28 |
| unsmoothed (h0) | 1.19 | 0.84 | 0.08 | 0.46 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.29 | 0.04 | -0.12 | 0.06 | 0.22 | 0.04 | -0.45 | 0.05 | -0.14 | 0.00 | 0.14 | 0.09 | 0.11 | 0.05 | 0.30 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 1.19 | -1.64% | 4.16% | 33.0% |
| 2 | 0.09 | 1.21 | 0.19% | 2.02% | 16.0% |
| 5 | 0.32 | 1.27 | 0.61% | 1.54% | 12.2% |
| 10 | 0.46 | 1.31 | 0.85% | 1.34% | 10.6% |
| 20 | 0.51 | 1.28 | 0.97% | 1.21% | 9.6% |
| 40 | 0.55 | 1.23 | 1.11% | 1.12% | 8.9% |
| 60 | 0.54 | 1.17 | 1.15% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.19 | 0.19 | 0.18 | 0.15 | 0.15 | 0.10 | 0.10 | 0.12 | 0.14 | 0.13 | 0.10 | 0.10 | 0.09 | 0.10 | 0.12 | 0.09 | 0.11 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 1.22 | -0.15 | 0.96 | -3.45 | 2.44 | 1.46 |
| 2013 | -0.07 | 0.93 | -0.61 | 0.61 | -3.91 | 1.22 | 0.07 |
| 2014 | 0.38 | 0.23 | -0.97 | 1.62 | -1.38 | -0.91 | -1.75 |
| 2015 | 0.22 | 1.31 | 0.07 | 1.69 | -1.92 | 0.61 | -0.30 |
| 2016 | 0.00 | 1.74 | 0.70 | 1.09 | -2.07 | 1.99 | 1.19 |
| 2017 | 0.40 | 0.92 | -0.53 | 1.57 | -2.41 | 1.64 | 0.55 |
| 2018 | 0.29 | 1.94 | 0.67 | 1.77 | -1.69 | 1.20 | 0.24 |
| 2019 | 0.02 | 0.74 | -0.45 | 0.86 | -2.58 | 0.96 | 0.03 |
| 2020 | 0.47 | 1.82 | 1.43 | 1.63 | 0.85 | 1.50 | 1.17 |
| 2021 | 0.43 | 2.65 | 1.83 | 2.18 | 0.34 | 2.39 | 1.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.31

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.36 (return a year 2.46% against 2.44%).
- Against the market: long side 1.16% a year (Sharpe 1.19), short side 1.27% (Sharpe 1.25; positive = its names lagged the market); long share 48%. Raw: long 9.04%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.76% | 0.87 | 0.33 |
| mid | 32% | 0.77% | 0.89 | 0.33 |
| high | 37% | 0.91% | 1.05 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.046% | 1.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.040% | 1.6% | 1998 |
| MXWL@2004-01-02 | MXWL | -0.035% | -1.4% | 901 |
| GBX@2004-01-02 | GBX | 0.031% | 1.3% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.031% | 1.3% | 2517 |
| LPSN@2004-01-02 | LPSN | -0.031% | -1.3% | 2517 |
| X@2004-01-02 | X | -0.030% | -1.2% | 2517 |
| GME@2004-01-02 | GME | 0.028% | 1.2% | 2207 |
| TK@2004-01-02 | TK | -0.027% | -1.1% | 1742 |
| ENPH@2012-03-30 | ENPH | 0.026% | 1.1% | 867 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00113 | 170.8% | 0.1935% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00065 | 295.4% | -0.1915% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00124 | 124.5% | 0.1540% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00140 | 103.9% | 0.1460% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1231% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00085 | 145.0% | -0.1227% | -0.5% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00184 | 65.2% | -0.1201% | -0.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00124 | 95.9% | 0.1186% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1162% | 0.5% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00191 | 60.8% | -0.1161% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.19

- Top 1% of name-days: 52% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.73% against 2.78%).
- Against the market: long side 1.35% a year (Sharpe 1.14), short side 1.43% (Sharpe 1.14; positive = its names lagged the market); long share 49%. Raw: long 9.23%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.62% | 0.65 | 0.33 |
| mid | 42% | 1.16% | 1.10 | 0.33 |
| high | 36% | 1.00% | 1.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.034% | 1.2% | 1993 |
| GBX@2004-01-02 | GBX | 0.032% | 1.1% | 2517 |
| X@2004-01-02 | X | -0.031% | -1.1% | 2517 |
| HRTX@2014-01-23 | HRTX | 0.030% | 1.1% | 1578 |
| MXWL@2004-01-02 | MXWL | -0.030% | -1.1% | 901 |
| DSW@2005-06-29 | DBI | 0.029% | 1.0% | 2075 |
| BAS@2005-12-09 | BAS | 0.027% | 1.0% | 1345 |
| KMRT@2004-01-02 | SHLD | -0.027% | -1.0% | 1490 |
| CVNA@2017-04-28 | CVNA | 0.026% | 0.9% | 864 |
| GCO@2004-01-02 | GCO | 0.026% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00084 | 170.8% | 0.1438% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00050 | 230.9% | -0.1165% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1136% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00117 | 95.1% | -0.1113% | -0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00102 | 103.9% | 0.1064% | 0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00128 | 81.1% | -0.1040% | -0.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00107 | 92.5% | 0.0993% | 0.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00115 | -85.4% | 0.0978% | 0.4% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00085 | 114.4% | 0.0970% | 0.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00106 | 91.1% | -0.0963% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.25 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **22,192**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
