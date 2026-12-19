# r2_in61_gift_family_transfer__wide_h60

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account of any nature but a charity's (the stock stays in the insider's reported holdings) dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 60 (shorter hold).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.75 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.87 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 251% / 21% / 90% |
| rank IC (1 session ahead), mean | -0.0065 |
| IC information ratio, annualised | -1.20 |
| IC t-stat (Newey-West, 10 lags) | -3.84 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / -0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.60 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.70 | 0.50 |
| residual Sharpe after momentum and reversal | 0.75 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.68 |
| rank IC x 100 | -0.65 | -0.29 |
| IC t-stat | -3.84 | -2.57 |
| P&L t-stat, gross, unsmoothed | 2.28 | 1.61 |
| Sharpe, gross, best-net half-life | 0.83 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.83 | **0.75** | 0.07 | 0.01 | 0.05 |
| unsmoothed (h0) | 0.70 | 0.59 | 0.07 | 0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.04 | -0.04 | 0.07 | -0.03 | 0.20 | -0.03 | 0.15 | 0.03 | -0.14 | -0.12 | -0.13 | -0.10 | 0.14 | 0.07 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.70 | 0.20% | 0.72% | 5.7% |
| 2 | 0.25 | 0.73 | 0.42% | 0.53% | 4.2% |
| 5 | 0.24 | 0.68 | 0.38% | 0.46% | 3.6% |
| 10 | 0.21 | 0.63 | 0.32% | 0.41% | 3.2% |
| 20 | 0.26 | 0.67 | 0.38% | 0.35% | 2.8% |
| 40 | 0.39 | 0.80 | 0.54% | 0.30% | 2.4% |
| 60 | 0.44 | 0.83 | 0.58% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.65 | -0.64 | -0.70 | -0.70 | -0.72 | -0.74 | -0.72 | -0.72 | -0.75 | -0.73 | -0.74 | -0.73 | -0.73 | -0.75 | -0.78 | -0.78 | -0.81 | -0.81 | -0.81 | -0.81 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.48 | -0.04 | -0.46 | 0.15 | -0.52 | -0.04 | -0.46 |
| 2013 | -0.27 | -0.45 | -0.89 | -0.14 | -0.79 | -0.45 | -0.89 |
| 2014 | -1.23 | 1.62 | 1.19 | 2.04 | 1.40 | 1.62 | 1.19 |
| 2015 | -0.88 | 0.38 | -0.04 | -1.40 | -1.96 | 0.38 | -0.04 |
| 2016 | 0.01 | -0.19 | -0.56 | 0.35 | -0.20 | -0.19 | -0.56 |
| 2017 | -0.76 | 1.49 | 1.01 | 2.47 | 1.80 | 1.49 | 1.01 |
| 2018 | -0.47 | 0.60 | 0.23 | 0.48 | -0.08 | 0.60 | 0.23 |
| 2019 | -0.71 | 1.13 | 0.74 | 0.26 | -0.35 | 1.13 | 0.74 |
| 2020 | -0.92 | 2.30 | 1.94 | 1.82 | 1.36 | 2.30 | 1.94 |
| 2021 | -0.80 | 1.09 | 0.72 | 0.97 | 0.38 | 1.09 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.83

- Top 1% of name-days: 251% of the gross P&L (21% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.12% against 1.11%).
- Against the market: long side 1.29% a year (Sharpe 0.76), short side -0.18% (Sharpe -0.16; positive = its names lagged the market); long share 116%. Raw: long 9.15%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.49% | 0.57 | 0.21 |
| mid | -15% | -0.16% | -0.19 | 0.29 |
| high | 71% | 0.78% | 0.78 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | 0.144% | 13.0% | 1574 |
| ACAD@2004-05-27 | ACAD | 0.123% | 11.1% | 2245 |
| TWLO@2016-06-23 | TWLO | 0.119% | 10.7% | 1133 |
| FB@2012-05-18 | FB | 0.109% | 9.8% | 2162 |
| NVDA@2004-01-02 | NVDA | 0.094% | 8.5% | 2517 |
| SCSS@2004-01-02 | SNBR | 0.093% | 8.3% | 2517 |
| POOL@2004-01-02 | POOL | 0.082% | 7.4% | 2517 |
| CNC@2004-01-02 | CNC | 0.081% | 7.3% | 2517 |
| ORLY@2004-01-02 | ORLY | 0.080% | 7.2% | 2517 |
| WHR@2004-01-02 | WHR | 0.077% | 7.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00402 | 79.9% | 0.3217% | 2.9% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00476 | 61.9% | 0.2944% | 2.7% |  |
| 2020-03-24 | W@2014-10-02 | W | 0.00680 | 42.8% | 0.2914% | 2.6% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00362 | 75.0% | 0.2713% | 2.4% |  |
| 2020-04-06 | W@2014-10-02 | W | 0.00629 | 41.2% | 0.2595% | 2.3% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.00575 | -43.6% | -0.2511% | -2.3% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00410 | 60.5% | 0.2479% | 2.2% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.00517 | 46.6% | 0.2411% | 2.2% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.00601 | 39.6% | 0.2381% | 2.1% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00364 | 64.4% | 0.2344% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: 324% of the gross P&L (28% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.27% against 1.16%).
- Against the market: long side 1.07% a year (Sharpe 0.50), short side 0.11% (Sharpe 0.08; positive = its names lagged the market); long share 91%. Raw: long 8.92%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.17% | 0.18 | 0.20 |
| mid | 23% | 0.27% | 0.24 | 0.28 |
| high | 62% | 0.72% | 0.61 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCSS@2004-01-02 | SNBR | 0.153% | 13.2% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.130% | 11.2% | 2245 |
| TWLO@2016-06-23 | TWLO | 0.125% | 10.7% | 1133 |
| RETA@2016-05-26 | RETA | 0.119% | 10.2% | 838 |
| MW@2004-01-02 | TLRD | -0.119% | -10.2% | 1948 |
| FB@2012-05-18 | FB | 0.113% | 9.7% | 2162 |
| MNK@2013-07-01 | MNK | -0.090% | -7.7% | 1302 |
| NEWR@2014-12-12 | NEWR | 0.090% | 7.7% | 1532 |
| TNET@2014-03-27 | TNET | 0.085% | 7.3% | 1701 |
| NVDA@2004-01-02 | NVDA | 0.081% | 7.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00981 | 57.0% | 0.5590% | 4.8% |  |
| 2018-11-12 | APTI@2016-09-23 | APTI | 0.00991 | 51.5% | 0.5107% | 4.4% |  |
| 2015-11-06 | MW@2004-01-02 | MW | 0.01020 | -43.4% | -0.4427% | -3.8% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00653 | -66.0% | -0.4312% | -3.7% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.00974 | -38.1% | -0.3708% | -3.2% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.00624 | -57.2% | -0.3566% | -3.1% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.00768 | -44.4% | -0.3412% | -2.9% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | 0.00750 | 43.1% | 0.3234% | 2.8% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.00667 | 46.6% | 0.3112% | 2.7% |  |
| 2017-10-23 | AIMT@2015-08-06 | AIMT | 0.01066 | 28.4% | 0.3024% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.72 | -0.59 | -0.51 |

## Trials

Trials in this window, every evaluation counted: **85,892**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
