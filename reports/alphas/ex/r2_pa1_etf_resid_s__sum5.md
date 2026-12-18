# r2_pa1_etf_resid_s__sum5

Minus the last 5 in-window ETF residuals over sd x sqrt 5, no OU fit (d).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.54 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.06 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / 0.89% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.78 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.68 | 0.59 |
| residual Sharpe after momentum and reversal | 0.54 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.86 |
| rank IC x 100 | 0.00 | 0.01 |
| IC t-stat | 0.02 | 0.10 |
| P&L t-stat, gross, unsmoothed | 1.59 | 1.40 |
| Sharpe, gross, best-net half-life | 0.88 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.16 |
| best-net half-life | 40 | 60 |
| style R² | 0.42 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.99 | **0.54** | 0.08 | 0.50 | 0.55 |
| unsmoothed (h0) | 0.68 | -0.18 | 0.08 | 0.65 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.31 | 0.08 | -0.09 | 0.05 | 0.24 | 0.05 | -0.58 | 0.11 | -0.19 | -0.02 | 0.15 | 0.06 | 0.10 | 0.08 | 0.42 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.16 | 0.68 | -5.83% | 7.41% | 58.8% |
| 2 | -0.83 | 0.84 | -2.20% | 4.17% | 33.1% |
| 5 | -0.33 | 0.93 | -0.86% | 3.04% | 24.1% |
| 10 | -0.05 | 0.99 | -0.12% | 2.39% | 18.9% |
| 20 | 0.10 | 0.97 | 0.24% | 1.95% | 15.5% |
| 40 | 0.11 | 0.88 | 0.27% | 1.68% | 13.3% |
| 60 | 0.11 | 0.82 | 0.27% | 1.56% | 12.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.07 | 0.11 | 0.10 | 0.09 | 0.07 | 0.10 | 0.11 | 0.14 | 0.12 | 0.12 | 0.12 | 0.11 | 0.06 | 0.09 | 0.16 | 0.05 | -0.04 | -0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 1.19 | -0.77 | 1.22 | -5.47 | 2.28 | 1.19 |
| 2013 | 0.17 | 0.07 | -2.21 | 2.10 | -4.98 | -0.57 | -2.01 |
| 2014 | -0.22 | 0.84 | -0.57 | 0.01 | -4.52 | -0.25 | -1.12 |
| 2015 | 0.12 | 0.69 | -1.03 | 1.22 | -3.97 | -0.62 | -1.68 |
| 2016 | -0.40 | 1.15 | -0.37 | -0.76 | -5.42 | 1.35 | 0.27 |
| 2017 | 0.25 | 1.59 | -0.55 | 1.21 | -5.61 | 2.14 | 0.75 |
| 2018 | 0.09 | 1.11 | -0.73 | 1.04 | -4.13 | 0.29 | -0.94 |
| 2019 | -0.68 | 0.86 | -0.65 | -1.11 | -5.21 | 1.72 | 0.61 |
| 2020 | 0.26 | 1.32 | 0.87 | 1.50 | 0.34 | 1.18 | 0.81 |
| 2021 | 0.39 | 1.85 | 1.02 | 0.97 | -1.62 | 1.65 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.99

- Top 1% of name-days: 53% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.63% against 2.52%).
- Against the market: long side 1.32% a year (Sharpe 1.00), short side 1.20% (Sharpe 0.89; positive = its names lagged the market); long share 52%. Raw: long 9.19%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.35% | 0.34 | 0.33 |
| mid | 43% | 1.09% | 1.02 | 0.33 |
| high | 43% | 1.07% | 0.88 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.033% | -1.3% | 2014 |
| OPK@2007-06-13 | OPK | -0.027% | -1.1% | 1321 |
| WDR@2004-01-02 | WDR | 0.027% | 1.1% | 2279 |
| MAXR@2017-10-10 | MAXR | 0.026% | 1.0% | 756 |
| DSW@2005-06-29 | DBI | 0.025% | 1.0% | 2075 |
| NVTA@2015-02-12 | NVTA | -0.025% | -1.0% | 819 |
| BTE@2006-03-27 | BTE | -0.025% | -1.0% | 984 |
| MXWL@2004-01-02 | MXWL | -0.024% | -1.0% | 901 |
| INGN@2014-02-14 | INGN | -0.024% | -1.0% | 1616 |
| HP@2004-01-02 | HP | 0.024% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00117 | 281.1% | -0.3292% | -1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00153 | 140.1% | 0.2149% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1942% | -0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00223 | 85.8% | -0.1912% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00094 | 171.6% | 0.1620% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00053 | 295.4% | -0.1578% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00137 | 112.4% | -0.1545% | -0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00128 | 112.2% | -0.1439% | -0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00079 | 168.1% | -0.1320% | -0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00155 | -75.9% | 0.1175% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 74% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.83% against 1.82%).
- Against the market: long side 1.02% a year (Sharpe 0.73), short side 0.81% (Sharpe 0.58; positive = its names lagged the market); long share 56%. Raw: long 8.90%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.33% | 0.30 | 0.33 |
| mid | 48% | 0.88% | 0.78 | 0.33 |
| high | 33% | 0.61% | 0.53 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.032% | -1.8% | 2285 |
| CWEI@2004-01-02 |  | -0.032% | -1.8% | 1338 |
| MXWL@2004-01-02 | MXWL | -0.026% | -1.4% | 901 |
| HOLI@2008-08-01 | HOLI | 0.026% | 1.4% | 2390 |
| SLCA@2012-02-01 | SLCA | 0.026% | 1.4% | 1740 |
| CLF@2004-01-02 | CLF | -0.025% | -1.3% | 2223 |
| BAS@2005-12-09 | BAS | 0.024% | 1.3% | 1383 |
| XONE@2013-02-07 |  | -0.024% | -1.3% | 1185 |
| TEX@2004-01-02 | TEX | 0.024% | 1.3% | 2517 |
| DB@2004-01-02 | DB | -0.022% | -1.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1390% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00076 | 170.8% | 0.1306% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00092 | 134.8% | -0.1239% | -0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00040 | 281.1% | -0.1130% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00094 | 119.6% | 0.1129% | 0.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00120 | 92.7% | -0.1108% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00055 | 193.5% | 0.1062% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00109 | 95.1% | -0.1033% | -0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00079 | 130.0% | -0.1027% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00060 | 171.6% | 0.1025% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.02 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **7,716**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
