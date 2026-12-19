# r2_in76_owner_skill__lin

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; x = sign x clip(SZ, -3, 3) x size (owners with a bad record traded against); score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.74 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.77 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 18% / 47% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.77 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.77 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.43 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.51 | 0.28 |
| residual Sharpe after momentum and reversal | 0.74 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.49 |
| rank IC x 100 | -0.08 | 0.04 |
| IC t-stat | -0.77 | 0.49 |
| P&L t-stat, gross, unsmoothed | 1.77 | 0.94 |
| Sharpe, gross, best-net half-life | 0.74 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.37 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.74 | **0.74** | 0.16 | -0.04 | 0.25 |
| unsmoothed (h0) | 0.51 | 0.48 | 0.16 | -0.04 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | 0.15 | 0.06 | -0.04 | -0.08 | 0.47 | 0.10 | 0.43 | -0.01 | -0.26 | -0.33 | -0.21 | -0.25 | 0.24 | 0.37 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.51 | -0.22% | 0.74% | 5.9% |
| 2 | -0.07 | 0.47 | -0.10% | 0.57% | 4.5% |
| 5 | 0.01 | 0.50 | 0.02% | 0.49% | 3.9% |
| 10 | 0.12 | 0.58 | 0.19% | 0.44% | 3.5% |
| 20 | 0.28 | 0.70 | 0.42% | 0.38% | 3.0% |
| 40 | 0.35 | 0.74 | 0.53% | 0.32% | 2.5% |
| 60 | 0.33 | 0.69 | 0.48% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.08 | -0.10 | -0.07 | -0.07 | -0.08 | -0.06 | -0.06 | -0.10 | -0.10 | -0.09 | -0.09 | -0.10 | -0.12 | -0.12 | -0.10 | -0.11 | -0.12 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.45 | -0.58 | -1.02 | -0.85 | -1.55 | -0.58 | -1.02 |
| 2013 | -0.25 | 0.60 | 0.02 | 0.58 | -0.35 | 0.60 | 0.02 |
| 2014 | 0.05 | -0.17 | -0.69 | 0.27 | -0.65 | -0.17 | -0.69 |
| 2015 | 0.73 | 1.11 | 0.67 | 0.60 | -0.10 | 1.11 | 0.67 |
| 2016 | 0.14 | -0.35 | -0.73 | -0.29 | -0.98 | -0.35 | -0.73 |
| 2017 | -0.21 | 3.02 | 2.53 | 1.88 | 1.07 | 3.02 | 2.53 |
| 2018 | -0.01 | 1.01 | 0.59 | 0.50 | -0.18 | 1.01 | 0.59 |
| 2019 | -0.41 | -0.38 | -0.81 | 0.59 | -0.11 | -0.38 | -0.81 |
| 2020 | -0.27 | 1.95 | 1.68 | 1.60 | 1.16 | 1.95 | 1.68 |
| 2021 | -0.11 | 0.72 | 0.42 | -0.02 | -0.57 | 0.72 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.74

- Top 1% of name-days: 32% of the gross P&L (18% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.13% against 1.10%).
- Against the market: long side 0.84% a year (Sharpe 0.67), short side 0.25% (Sharpe 0.27; positive = its names lagged the market); long share 77%. Raw: long 8.72%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.32% | 0.46 | 0.28 |
| mid | 59% | 0.65% | 0.76 | 0.32 |
| high | 12% | 0.13% | 0.14 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPWR@2004-11-19 | MPWR | 0.106% | 9.7% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.082% | 7.5% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.069% | 6.3% | 1300 |
| LL@2007-11-09 | LL | -0.062% | -5.6% | 2075 |
| MTDR@2012-02-02 | MTDR | 0.061% | 5.6% | 1992 |
| TWLO@2016-06-23 | TWLO | 0.056% | 5.1% | 1133 |
| AMBA@2012-10-10 | AMBA | 0.053% | 4.8% | 2078 |
| LPSN@2004-01-02 | LPSN | 0.050% | 4.6% | 2517 |
| FFIN@2004-01-02 | FFIN | 0.049% | 4.4% | 2517 |
| FMI@2013-09-25 |  | 0.048% | 4.4% | 862 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00111 | 193.5% | -0.2138% | -1.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00239 | 81.1% | -0.1934% | -1.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00293 | -64.1% | 0.1878% | 1.7% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00310 | -54.9% | -0.1703% | -1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00138 | 112.2% | 0.1552% | 1.4% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00292 | 52.1% | 0.1521% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1488% | 1.4% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | -0.00296 | 46.3% | -0.1369% | -1.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00155 | -84.5% | 0.1308% | 1.2% | yes |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.00281 | -43.6% | -0.1224% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 33% of the gross P&L (20% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.79% against 0.78%).
- Against the market: long side 0.52% a year (Sharpe 0.41), short side 0.25% (Sharpe 0.24; positive = its names lagged the market); long share 67%. Raw: long 8.40%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.27% | 0.36 | 0.28 |
| mid | 36% | 0.28% | 0.29 | 0.32 |
| high | 28% | 0.22% | 0.23 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPWR@2004-11-19 | MPWR | 0.086% | 11.1% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.085% | 10.9% | 2517 |
| MTDR@2012-02-02 | MTDR | 0.074% | 9.5% | 1992 |
| ABG@2004-01-02 | ABG | 0.061% | 7.8% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.060% | 7.7% | 1300 |
| Z@2011-07-20 | Z | -0.057% | -7.3% | 2391 |
| ENPH@2012-03-30 | ENPH | 0.056% | 7.2% | 989 |
| LQDT@2006-02-23 | LQDT | 0.054% | 6.9% | 1046 |
| LPSN@2004-01-02 | LPSN | 0.054% | 6.9% | 2517 |
| AMBA@2012-10-10 | AMBA | 0.049% | 6.3% | 2078 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00225 | -87.3% | 0.1965% | 2.5% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00264 | -64.1% | 0.1692% | 2.2% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00259 | -61.3% | 0.1588% | 2.0% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00282 | -52.5% | 0.1480% | 1.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00217 | 66.2% | -0.1435% | -1.8% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00260 | -54.9% | -0.1425% | -1.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00228 | -61.9% | -0.1413% | -1.8% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00237 | 59.3% | 0.1406% | 1.8% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00268 | -49.4% | 0.1324% | 1.7% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00253 | 52.1% | 0.1319% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.04 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **87,285**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
