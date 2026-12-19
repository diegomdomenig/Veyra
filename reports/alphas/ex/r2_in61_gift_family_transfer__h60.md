# r2_in61_gift_family_transfer__h60

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 60 (variant a).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.61 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.67 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 428% / 27% / 133% |
| rank IC (1 session ahead), mean | -0.0071 |
| IC information ratio, annualised | -1.21 |
| IC t-stat (Newey-West, 10 lags) | -3.89 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / -0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.23 | 0.22 |
| residual Sharpe after momentum and reversal | 0.61 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.61 |
| rank IC x 100 | -0.71 | -0.20 |
| IC t-stat | -3.89 | -1.47 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.72 |
| Sharpe, gross, best-net half-life | 0.66 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.61** | 0.06 | -0.00 | 0.03 |
| unsmoothed (h0) | 0.23 | 0.17 | 0.05 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.08 | -0.04 | 0.03 | -0.03 | 0.15 | 0.02 | 0.11 | 0.04 | -0.09 | -0.09 | -0.09 | -0.11 | 0.10 | 0.04 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.23 | -0.66% | 0.91% | 7.2% |
| 2 | -0.18 | 0.22 | -0.38% | 0.60% | 4.8% |
| 5 | -0.17 | 0.20 | -0.36% | 0.51% | 4.1% |
| 10 | -0.12 | 0.23 | -0.23% | 0.43% | 3.5% |
| 20 | 0.00 | 0.34 | 0.00% | 0.36% | 2.9% |
| 40 | 0.23 | 0.56 | 0.37% | 0.30% | 2.4% |
| 60 | 0.32 | 0.66 | 0.50% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.71 | -0.70 | -0.72 | -0.77 | -0.76 | -0.80 | -0.79 | -0.76 | -0.75 | -0.72 | -0.76 | -0.76 | -0.74 | -0.76 | -0.82 | -0.78 | -0.78 | -0.76 | -0.79 | -0.81 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.22 | -0.58 | -0.08 | -0.58 | -0.22 | -0.58 |
| 2013 | -0.50 | 0.49 | 0.11 | -0.08 | -0.58 | 0.49 | 0.11 |
| 2014 | -1.49 | 0.24 | -0.15 | 0.73 | 0.17 | 0.24 | -0.15 |
| 2015 | -0.51 | 0.56 | 0.22 | -0.47 | -1.22 | 0.56 | 0.22 |
| 2016 | 0.02 | 0.30 | -0.07 | 0.04 | -0.44 | 0.30 | -0.07 |
| 2017 | -1.06 | 1.07 | 0.70 | 1.88 | 0.96 | 1.07 | 0.70 |
| 2018 | -0.46 | -0.20 | -0.52 | -0.18 | -0.69 | -0.20 | -0.52 |
| 2019 | -1.01 | 0.57 | 0.23 | -1.41 | -2.04 | 0.57 | 0.23 |
| 2020 | -1.13 | 2.75 | 2.46 | 2.01 | 1.58 | 2.75 | 2.46 |
| 2021 | -0.72 | 0.18 | -0.14 | -0.21 | -0.67 | 0.18 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: 428% of the gross P&L (27% of the absolute contributions); top 10 names: 133%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.04% against 1.03%).
- Against the market: long side 1.41% a year (Sharpe 0.70), short side -0.37% (Sharpe -0.29; positive = its names lagged the market); long share 136%. Raw: long 9.27%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.50% | 0.46 | 0.20 |
| mid | -38% | -0.40% | -0.31 | 0.28 |
| high | 90% | 0.93% | 0.73 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | 0.214% | 20.7% | 1133 |
| ACAD@2004-05-27 | ACAD | 0.205% | 19.8% | 2245 |
| FB@2012-05-18 | FB | 0.190% | 18.4% | 2162 |
| ENPH@2012-03-30 | ENPH | 0.178% | 17.3% | 989 |
| NVDA@2004-01-02 | NVDA | 0.177% | 17.1% | 2517 |
| ORLY@2004-01-02 | ORLY | 0.157% | 15.2% | 2517 |
| MNK@2013-07-01 | MNK | -0.137% | -13.2% | 1302 |
| W@2014-10-02 | W | 0.137% | 13.2% | 1558 |
| WHR@2004-01-02 | WHR | 0.130% | 12.6% | 2517 |
| GRMN@2004-01-02 | GRMN | 0.118% | 11.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00938 | 61.9% | 0.5808% | 5.6% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00681 | 53.6% | 0.3653% | 3.5% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00566 | 64.4% | 0.3645% | 3.5% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.00917 | 39.6% | 0.3633% | 3.5% |  |
| 2012-10-01 | SNTA@2007-02-06 | SNTA | 0.01339 | 23.5% | 0.3145% | 3.0% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.00899 | -34.0% | -0.3056% | -3.0% |  |
| 2018-03-06 | GLYC@2014-01-10 | GLYC | 0.01639 | -17.8% | -0.2923% | -2.8% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00361 | 79.9% | 0.2889% | 2.8% |  |
| 2015-03-12 | ACAD@2004-05-27 | ACAD | 0.01295 | -22.2% | -0.2876% | -2.8% |  |
| 2020-11-09 | PTON@2019-09-26 | PTON | 0.01415 | -20.3% | -0.2870% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 1095% of the gross P&L (37% of the absolute contributions); top 10 names: 143%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.61% against 0.49%).
- Against the market: long side 0.56% a year (Sharpe 0.22), short side -0.06% (Sharpe -0.04; positive = its names lagged the market); long share 112%. Raw: long 7.44%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.10% | 0.09 | 0.19 |
| mid | -26% | -0.13% | -0.09 | 0.25 |
| high | 105% | 0.51% | 0.30 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | 0.248% | 50.8% | 1069 |
| ACAD@2004-05-27 | ACAD | 0.246% | 50.6% | 2138 |
| MNK@2013-07-01 | MNK | -0.241% | -49.6% | 1212 |
| FB@2012-05-18 | FB | 0.175% | 35.9% | 2055 |
| ANET@2014-06-06 | ANET | 0.149% | 30.7% | 1553 |
| BTU@2004-01-02 | BTU | 0.143% | 29.4% | 868 |
| IPGP@2006-12-13 | IPGP | -0.138% | -28.4% | 2410 |
| ARIA@2004-01-02 |  | -0.137% | -28.1% | 1214 |
| GRMN@2004-01-02 | GRMN | 0.129% | 26.4% | 2410 |
| NVDA@2004-01-02 | NVDA | 0.124% | 25.4% | 2410 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.01191 | -66.0% | -0.7859% | -16.2% |  |
| 2016-11-03 | FIT@2015-06-18 | FIT | 0.01919 | -33.6% | -0.6440% | -13.2% |  |
| 2017-10-23 | AIMT@2015-08-06 | AIMT | 0.02128 | 28.4% | 0.6038% | 12.4% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.01329 | -44.4% | -0.5906% | -12.1% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.01578 | -34.0% | -0.5361% | -11.0% |  |
| 2019-10-30 | ENPH@2012-03-30 | ENPH | 0.02096 | -25.5% | -0.5349% | -11.0% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | 0.01124 | 43.1% | 0.4851% | 10.0% |  |
| 2012-07-26 | TEX@2004-01-02 | TEX | 0.01642 | 29.2% | 0.4793% | 9.9% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | 0.01144 | -40.7% | -0.4652% | -9.6% |  |
| 2018-11-08 | ZAYO@2014-10-17 | ZAYO | 0.01785 | -25.7% | -0.4596% | -9.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.68 | -0.65 | -0.53 |

## Trials

Trials in this window, every evaluation counted: **84,744**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
