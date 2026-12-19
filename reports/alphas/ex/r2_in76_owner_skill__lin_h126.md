# r2_in76_owner_skill__lin_h126

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 126; x = sign x clip(SZ, -3, 3) x size; score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.60 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.63 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 19% / 55% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.89 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.42 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.46 | 0.32 |
| residual Sharpe after momentum and reversal | 0.60 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.43 |
| rank IC x 100 | -0.20 | 0.00 |
| IC t-stat | -1.89 | 0.02 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.06 |
| Sharpe, gross, best-net half-life | 0.63 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.37 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.63 | **0.60** | 0.15 | -0.03 | 0.20 |
| unsmoothed (h0) | 0.46 | 0.40 | 0.15 | -0.03 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.12 | 0.10 | -0.05 | -0.06 | 0.42 | 0.10 | 0.47 | 0.01 | -0.28 | -0.33 | -0.25 | -0.26 | 0.24 | 0.37 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.46 | -0.26% | 0.73% | 5.8% |
| 2 | -0.09 | 0.43 | -0.14% | 0.56% | 4.4% |
| 5 | -0.03 | 0.44 | -0.04% | 0.49% | 3.9% |
| 10 | 0.06 | 0.50 | 0.10% | 0.43% | 3.4% |
| 20 | 0.18 | 0.58 | 0.28% | 0.37% | 3.0% |
| 40 | 0.26 | 0.63 | 0.40% | 0.32% | 2.5% |
| 60 | 0.26 | 0.62 | 0.39% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.21 | -0.21 | -0.20 | -0.19 | -0.19 | -0.20 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 | -0.24 | -0.25 | -0.26 | -0.23 | -0.24 | -0.26 | -0.23 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.75 | 0.07 | -0.34 | -0.76 | -1.42 | 0.07 | -0.34 |
| 2013 | -0.43 | 0.28 | -0.25 | 0.83 | -0.05 | 0.28 | -0.25 |
| 2014 | -0.35 | -1.09 | -1.61 | -1.22 | -2.15 | -1.09 | -1.61 |
| 2015 | 0.51 | 1.37 | 0.94 | 1.05 | 0.43 | 1.37 | 0.94 |
| 2016 | 0.32 | -0.83 | -1.18 | 0.51 | -0.12 | -0.83 | -1.18 |
| 2017 | -0.54 | 1.90 | 1.49 | 1.16 | 0.47 | 1.90 | 1.49 |
| 2018 | -0.03 | 0.56 | 0.18 | 0.46 | -0.18 | 0.56 | 0.18 |
| 2019 | -0.86 | 0.92 | 0.52 | 0.26 | -0.49 | 0.92 | 0.52 |
| 2020 | -0.17 | 2.14 | 1.86 | 1.66 | 1.20 | 2.14 | 1.86 |
| 2021 | 0.34 | 0.19 | -0.11 | -0.13 | -0.65 | 0.19 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.63

- Top 1% of name-days: 54% of the gross P&L (19% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.94% against 0.97%).
- Against the market: long side 0.79% a year (Sharpe 0.63), short side 0.17% (Sharpe 0.17; positive = its names lagged the market); long share 83%. Raw: long 8.67%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.25% | 0.33 | 0.28 |
| mid | 69% | 0.66% | 0.77 | 0.32 |
| high | 6% | 0.06% | 0.06 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPWR@2004-11-19 | MPWR | 0.113% | 11.7% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.082% | 8.5% | 2517 |
| LL@2007-11-09 | LL | -0.069% | -7.1% | 2075 |
| FIVN@2014-04-04 | FIVN | 0.067% | 6.9% | 1300 |
| BRKS@2004-01-02 | AZTA | 0.065% | 6.8% | 2517 |
| MNK@2013-07-01 | MNK | 0.058% | 6.0% | 1302 |
| ITCI@2014-01-31 | ITCI | 0.057% | 5.9% | 1595 |
| LPSN@2004-01-02 | LPSN | 0.056% | 5.8% | 2517 |
| ADBE@2004-01-02 | ADBE | 0.050% | 5.2% | 2517 |
| TWLO@2016-06-23 | TWLO | 0.050% | 5.2% | 1133 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00262 | 193.5% | 0.5076% | 5.3% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00218 | 81.1% | -0.1765% | -1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00144 | 112.2% | 0.1612% | 1.7% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00288 | -54.9% | 0.1579% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1553% | 1.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00178 | -84.5% | 0.1508% | 1.6% | yes |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00264 | -50.5% | -0.1331% | -1.4% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.00288 | -43.6% | -0.1255% | -1.3% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.00305 | 39.6% | 0.1206% | 1.3% |  |
| 2012-04-27 | MXWL@2004-01-02 | MXWL | 0.00305 | -39.2% | -0.1198% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: 9% of the gross P&L (21% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.77% against 0.72%).
- Against the market: long side 0.60% a year (Sharpe 0.47), short side 0.10% (Sharpe 0.09; positive = its names lagged the market); long share 85%. Raw: long 8.48%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.42% | 0.53 | 0.28 |
| mid | 33% | 0.24% | 0.24 | 0.32 |
| high | 9% | 0.06% | 0.06 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPWR@2004-11-19 | MPWR | 0.094% | 13.1% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.080% | 11.1% | 2517 |
| LPSN@2004-01-02 | LPSN | 0.061% | 8.5% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.061% | 8.4% | 1300 |
| ABG@2004-01-02 | ABG | 0.060% | 8.3% | 2517 |
| KOD@2018-10-04 | KOD | 0.051% | 7.1% | 504 |
| LL@2007-11-09 | LL | -0.050% | -6.9% | 2075 |
| ADBE@2004-01-02 | ADBE | 0.050% | 6.9% | 2517 |
| GBX@2004-01-02 | GBX | -0.049% | -6.8% | 2517 |
| SHAK@2015-01-30 | SHAK | -0.048% | -6.7% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00265 | -64.1% | -0.1697% | -2.4% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00237 | 66.2% | -0.1571% | -2.2% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00232 | -67.2% | 0.1562% | 2.2% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00297 | -52.5% | 0.1562% | 2.2% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00238 | -61.9% | -0.1475% | -2.0% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00236 | 59.3% | 0.1398% | 1.9% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00222 | -61.3% | -0.1363% | -1.9% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00303 | -44.4% | 0.1344% | 1.9% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00245 | -54.9% | 0.1344% | 1.9% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.00287 | 46.6% | -0.1339% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.12 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **87,761**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
