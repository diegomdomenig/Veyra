# r2_in61_gift_family_transfer__z

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; winsorised z transform (the sparse book sized by the decayed sum).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 442% / 25% / 164% |
| rank IC (1 session ahead), mean | -0.0078 |
| IC information ratio, annualised | -1.43 |
| IC t-stat (Newey-West, 10 lags) | -4.69 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.50 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.22 | 0.20 |
| residual Sharpe after momentum and reversal | 0.57 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.56 |
| rank IC x 100 | -0.78 | -0.30 |
| IC t-stat | -4.69 | -2.58 |
| P&L t-stat, gross, unsmoothed | 0.71 | 0.61 |
| Sharpe, gross, best-net half-life | 0.62 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.62 | **0.57** | 0.05 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.22 | 0.15 | 0.04 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.06 | -0.03 | 0.02 | -0.04 | 0.13 | 0.01 | 0.10 | 0.04 | -0.08 | -0.07 | -0.08 | -0.08 | 0.09 | 0.04 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.22 | -0.33% | 0.48% | 3.8% |
| 2 | -0.13 | 0.23 | -0.23% | 0.39% | 3.1% |
| 5 | -0.11 | 0.24 | -0.19% | 0.36% | 2.9% |
| 10 | -0.06 | 0.28 | -0.11% | 0.34% | 2.7% |
| 20 | 0.05 | 0.39 | 0.09% | 0.31% | 2.4% |
| 40 | 0.23 | 0.56 | 0.35% | 0.27% | 2.2% |
| 60 | 0.28 | 0.62 | 0.42% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.78 | -0.76 | -0.77 | -0.78 | -0.78 | -0.78 | -0.78 | -0.77 | -0.77 | -0.76 | -0.74 | -0.74 | -0.73 | -0.74 | -0.76 | -0.77 | -0.78 | -0.79 | -0.80 | -0.82 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.48 | -0.07 | -0.45 | -0.22 | -0.67 | -0.07 | -0.45 |
| 2013 | -0.54 | 0.15 | -0.26 | -0.40 | -0.84 | 0.15 | -0.26 |
| 2014 | -1.67 | -0.03 | -0.43 | 0.70 | 0.23 | -0.03 | -0.43 |
| 2015 | -0.95 | 0.26 | -0.06 | -0.07 | -0.48 | 0.26 | -0.06 |
| 2016 | 0.04 | 0.60 | 0.25 | -0.51 | -0.92 | 0.60 | 0.25 |
| 2017 | -1.12 | 0.86 | 0.50 | 0.85 | 0.42 | 0.86 | 0.50 |
| 2018 | -0.35 | -0.26 | -0.56 | -0.15 | -0.53 | -0.26 | -0.56 |
| 2019 | -1.05 | 0.70 | 0.36 | -1.16 | -1.54 | 0.70 | 0.36 |
| 2020 | -0.94 | 2.73 | 2.43 | 2.72 | 2.34 | 2.73 | 2.43 |
| 2021 | -0.69 | 0.24 | -0.09 | -0.08 | -0.48 | 0.24 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.62

- Top 1% of name-days: 442% of the gross P&L (25% of the absolute contributions); top 10 names: 164%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 0.90% against 0.93%).
- Against the market: long side 1.32% a year (Sharpe 0.69), short side -0.39% (Sharpe -0.31; positive = its names lagged the market); long share 141%. Raw: long 9.18%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.47% | 0.46 | 0.20 |
| mid | -49% | -0.46% | -0.36 | 0.28 |
| high | 99% | 0.92% | 0.76 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.198% | 21.3% | 989 |
| NVDA@2004-01-02 | NVDA | 0.192% | 20.6% | 2517 |
| TWLO@2016-06-23 | TWLO | 0.168% | 18.0% | 1133 |
| FB@2012-05-18 | FB | 0.164% | 17.6% | 2162 |
| ACAD@2004-05-27 | ACAD | 0.161% | 17.2% | 2245 |
| W@2014-10-02 | W | 0.144% | 15.4% | 1574 |
| ORLY@2004-01-02 | ORLY | 0.137% | 14.7% | 2517 |
| TSS@2004-01-02 |  | 0.125% | 13.4% | 1949 |
| WHR@2004-01-02 | WHR | 0.123% | 13.2% | 2517 |
| FTSV@2018-06-28 |  | 0.116% | 12.4% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.01161 | 61.9% | 0.7191% | 7.7% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00466 | 79.9% | 0.3723% | 4.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00578 | 64.4% | 0.3717% | 4.0% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00628 | 53.6% | 0.3368% | 3.6% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00480 | 66.3% | 0.3187% | 3.4% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.00812 | -38.1% | -0.3092% | -3.3% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.00735 | 39.6% | 0.2912% | 3.1% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00428 | 65.4% | 0.2801% | 3.0% |  |
| 2020-03-24 | W@2014-10-02 | W | 0.00632 | 42.8% | 0.2707% | 2.9% |  |
| 2016-01-19 | FTK@2005-07-27 | FTK | 0.01051 | -24.7% | -0.2596% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: 1233% of the gross P&L (32% of the absolute contributions); top 10 names: 172%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.47% against 0.39%).
- Against the market: long side 0.62% a year (Sharpe 0.28), short side -0.22% (Sharpe -0.16; positive = its names lagged the market); long share 154%. Raw: long 8.47%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.34% | 0.32 | 0.20 |
| mid | -150% | -0.59% | -0.46 | 0.27 |
| high | 164% | 0.64% | 0.45 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | 0.206% | 52.4% | 1133 |
| NVDA@2004-01-02 | NVDA | 0.190% | 48.6% | 2517 |
| MNK@2013-07-01 | MNK | -0.188% | -47.9% | 1302 |
| FB@2012-05-18 | FB | 0.170% | 43.4% | 2162 |
| ACAD@2004-05-27 | ACAD | 0.166% | 42.4% | 2245 |
| AMZN@2004-01-02 | AMZN | 0.114% | 29.0% | 2517 |
| ORLY@2004-01-02 | ORLY | 0.113% | 28.8% | 2517 |
| ANET@2014-06-06 | ANET | 0.113% | 28.7% | 1660 |
| ARIA@2004-01-02 |  | -0.105% | -26.9% | 1257 |
| FTK@2005-07-27 | FTK | -0.102% | -26.1% | 1447 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00918 | -66.0% | -0.6055% | -15.5% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.01573 | -38.1% | -0.5992% | -15.3% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00827 | 53.6% | 0.4432% | 11.3% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00715 | 61.9% | 0.4428% | 11.3% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.00979 | -44.4% | -0.4353% | -11.1% |  |
| 2017-10-23 | AIMT@2015-08-06 | AIMT | 0.01456 | 28.4% | 0.4131% | 10.5% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.01146 | -34.0% | -0.3893% | -9.9% |  |
| 2019-10-30 | ENPH@2012-03-30 | ENPH | 0.01506 | -25.5% | -0.3844% | -9.8% |  |
| 2016-11-03 | FIT@2015-06-18 | FIT | 0.01132 | -33.6% | -0.3800% | -9.7% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | 0.00876 | 43.1% | 0.3779% | 9.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.83 | -0.73 | -0.60 |

## Trials

Trials in this window, every evaluation counted: **84,800**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
