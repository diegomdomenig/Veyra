# r2_in61_gift_family_transfer__mkt

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; neutralised to market and style instead of industry.

Family IN, catalogue idea IN61; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.78 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.83 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 302% / 27% / 102% |
| rank IC (1 session ahead), mean | -0.0085 |
| IC information ratio, annualised | -1.08 |
| IC t-stat (Newey-West, 10 lags) | -3.53 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0059 / -1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.39 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / -0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.75.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.66 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.57 | 0.40 |
| residual Sharpe after momentum and reversal | 0.78 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.71 |
| rank IC x 100 | -0.85 | 0.20 |
| IC t-stat | -3.53 | 3.45 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.26 |
| Sharpe, gross, best-net half-life | 0.83 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.45 |
| best-net half-life | 40 | 40 |
| style R² | 0.04 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.83 | **0.78** | 0.05 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.57 | 0.50 | 0.04 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.02 | -0.06 | 0.03 | 0.00 | 0.14 | 0.05 | 0.12 | 0.04 | -0.10 | -0.10 | -0.07 | -0.07 | 0.08 | 0.04 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.57 | 0.46% | 0.42% | 3.3% |
| 2 | 0.26 | 0.56 | 0.51% | 0.34% | 2.7% |
| 5 | 0.29 | 0.58 | 0.56% | 0.32% | 2.5% |
| 10 | 0.35 | 0.63 | 0.66% | 0.30% | 2.4% |
| 20 | 0.46 | 0.74 | 0.84% | 0.28% | 2.2% |
| 40 | 0.54 | 0.83 | 0.95% | 0.25% | 2.0% |
| 60 | 0.53 | 0.82 | 0.90% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.85 | -0.86 | -0.85 | -0.87 | -0.87 | -0.89 | -0.90 | -0.90 | -0.89 | -0.89 | -0.89 | -0.90 | -0.90 | -0.91 | -0.92 | -0.92 | -0.92 | -0.93 | -0.93 | -0.92 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.72 | 0.36 | 0.01 | 0.69 | 0.30 | 0.36 | 0.01 |
| 2013 | -0.35 | -0.11 | -0.49 | -0.54 | -0.95 | -0.11 | -0.49 |
| 2014 | -1.87 | 0.57 | 0.24 | 1.25 | 0.87 | 0.57 | 0.24 |
| 2015 | -1.06 | -0.99 | -1.25 | -0.64 | -0.96 | -0.99 | -1.25 |
| 2016 | 0.11 | 1.34 | 1.05 | 0.09 | -0.24 | 1.34 | 1.05 |
| 2017 | -1.27 | 0.98 | 0.68 | 1.01 | 0.67 | 0.98 | 0.68 |
| 2018 | -0.47 | -0.55 | -0.84 | -0.44 | -0.76 | -0.55 | -0.84 |
| 2019 | -1.22 | 1.30 | 0.99 | 0.08 | -0.27 | 1.30 | 0.99 |
| 2020 | -0.63 | 3.40 | 3.16 | 3.13 | 2.85 | 3.40 | 3.16 |
| 2021 | -0.99 | 0.60 | 0.30 | 0.05 | -0.31 | 0.60 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.83

- Top 1% of name-days: 302% of the gross P&L (27% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.41% against 1.46%).
- Against the market: long side 1.51% a year (Sharpe 0.71), short side -0.05% (Sharpe -0.04; positive = its names lagged the market); long share 103%. Raw: long 9.37%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.71% | 0.68 | 0.17 |
| mid | -27% | -0.40% | -0.30 | 0.28 |
| high | 79% | 1.15% | 0.86 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.217% | 14.9% | 989 |
| NVDA@2004-01-02 | NVDA | 0.206% | 14.2% | 2517 |
| W@2014-10-02 | W | 0.164% | 11.3% | 1574 |
| TWLO@2016-06-23 | TWLO | 0.157% | 10.8% | 1133 |
| FB@2012-05-18 | FB | 0.148% | 10.2% | 2162 |
| TSS@2004-01-02 |  | 0.124% | 8.5% | 1949 |
| AMZN@2004-01-02 | AMZN | 0.120% | 8.3% | 2517 |
| WHR@2004-01-02 | WHR | 0.117% | 8.1% | 2517 |
| ORLY@2004-01-02 | ORLY | 0.115% | 7.9% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.113% | 7.8% | 2245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.01004 | 61.9% | 0.6219% | 4.3% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00592 | 66.3% | 0.3928% | 2.7% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00472 | 79.9% | 0.3771% | 2.6% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.00874 | 42.4% | 0.3708% | 2.5% |  |
| 2020-03-24 | W@2014-10-02 | W | 0.00830 | 42.8% | 0.3557% | 2.4% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00659 | 53.6% | 0.3534% | 2.4% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.00823 | -38.1% | -0.3133% | -2.2% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00473 | 65.4% | 0.3090% | 2.1% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | 0.00623 | -47.8% | -0.2982% | -2.0% |  |
| 2017-12-06 | VRA@2010-10-21 | VRA | 0.01044 | 27.7% | 0.2888% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: 433% of the gross P&L (33% of the absolute contributions); top 10 names: 100%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.18% against 1.12%).
- Against the market: long side 1.04% a year (Sharpe 0.44), short side 0.10% (Sharpe 0.07; positive = its names lagged the market); long share 91%. Raw: long 8.89%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.62% | 0.58 | 0.17 |
| mid | -28% | -0.31% | -0.23 | 0.27 |
| high | 72% | 0.81% | 0.54 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | 0.200% | 17.8% | 1133 |
| NVDA@2004-01-02 | NVDA | 0.192% | 17.1% | 2517 |
| FB@2012-05-18 | FB | 0.162% | 14.4% | 2162 |
| MNK@2013-07-01 | MNK | -0.154% | -13.7% | 1302 |
| ENPH@2012-03-30 | ENPH | 0.136% | 12.1% | 989 |
| AMZN@2004-01-02 | AMZN | 0.127% | 11.3% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.117% | 10.4% | 2245 |
| ANET@2014-06-06 | ANET | 0.117% | 10.4% | 1660 |
| ORLY@2004-01-02 | ORLY | 0.116% | 10.3% | 2517 |
| TSS@2004-01-02 |  | 0.109% | 9.7% | 1949 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00777 | -66.0% | -0.5128% | -4.6% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00945 | 53.6% | 0.5069% | 4.5% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.01329 | -38.1% | -0.5061% | -4.5% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00657 | 61.9% | 0.4069% | 3.6% |  |
| 2017-12-06 | VRA@2010-10-21 | VRA | 0.01359 | 27.7% | 0.3759% | 3.3% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | 0.00857 | 43.1% | 0.3699% | 3.3% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.00826 | -44.4% | -0.3671% | -3.3% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.01031 | -34.0% | -0.3503% | -3.1% |  |
| 2016-11-03 | FIT@2015-06-18 | FIT | 0.01014 | -33.6% | -0.3405% | -3.0% |  |
| 2017-10-23 | AIMT@2015-08-06 | AIMT | 0.01197 | 28.4% | 0.3395% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.07 | -0.71 | -0.62 |

## Trials

Trials in this window, every evaluation counted: **84,814**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
