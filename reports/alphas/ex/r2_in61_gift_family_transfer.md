# r2_in61_gift_family_transfer

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120.

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.59 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 444% / 25% / 161% |
| rank IC (1 session ahead), mean | -0.0077 |
| IC information ratio, annualised | -1.43 |
| IC t-stat (Newey-West, 10 lags) | -4.67 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / -0.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.48 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.38 | 0.28 |
| residual Sharpe after momentum and reversal | 0.53 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.54 |
| rank IC x 100 | -0.77 | -0.28 |
| IC t-stat | -4.67 | -2.56 |
| P&L t-stat, gross, unsmoothed | 1.24 | 0.89 |
| Sharpe, gross, best-net half-life | 0.58 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.53** | 0.05 | 0.00 | 0.02 |
| unsmoothed (h0) | 0.38 | 0.32 | 0.04 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | 0.05 | -0.02 | 0.01 | -0.04 | 0.13 | 0.00 | 0.10 | 0.04 | -0.08 | -0.07 | -0.08 | -0.07 | 0.08 | 0.03 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.38 | -0.10% | 0.50% | 4.0% |
| 2 | -0.01 | 0.37 | -0.02% | 0.39% | 3.1% |
| 5 | 0.01 | 0.37 | 0.01% | 0.35% | 2.8% |
| 10 | 0.04 | 0.39 | 0.07% | 0.32% | 2.6% |
| 20 | 0.12 | 0.46 | 0.20% | 0.30% | 2.3% |
| 40 | 0.23 | 0.56 | 0.35% | 0.27% | 2.1% |
| 60 | 0.25 | 0.58 | 0.37% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.77 | -0.75 | -0.77 | -0.78 | -0.79 | -0.79 | -0.78 | -0.79 | -0.76 | -0.77 | -0.77 | -0.77 | -0.78 | -0.78 | -0.79 | -0.81 | -0.83 | -0.83 | -0.85 | -0.86 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.64 | -0.02 | -0.41 | 0.48 | -0.00 | -0.02 | -0.41 |
| 2013 | -0.50 | -0.31 | -0.74 | -0.70 | -1.22 | -0.31 | -0.74 |
| 2014 | -1.58 | -0.25 | -0.66 | 0.57 | 0.07 | -0.25 | -0.66 |
| 2015 | -0.91 | 0.08 | -0.24 | 0.11 | -0.33 | 0.08 | -0.24 |
| 2016 | 0.08 | 0.95 | 0.61 | 0.11 | -0.32 | 0.95 | 0.61 |
| 2017 | -1.09 | 0.84 | 0.47 | 0.58 | 0.14 | 0.84 | 0.47 |
| 2018 | -0.21 | -0.18 | -0.49 | -0.12 | -0.52 | -0.18 | -0.49 |
| 2019 | -1.19 | 0.86 | 0.53 | -0.91 | -1.35 | 0.86 | 0.53 |
| 2020 | -0.99 | 2.60 | 2.30 | 2.70 | 2.31 | 2.60 | 2.30 |
| 2021 | -0.63 | 0.13 | -0.19 | 0.22 | -0.23 | 0.13 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: 444% of the gross P&L (25% of the absolute contributions); top 10 names: 161%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.85% against 0.87%).
- Against the market: long side 1.32% a year (Sharpe 0.70), short side -0.45% (Sharpe -0.37; positive = its names lagged the market); long share 152%. Raw: long 9.19%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.50% | 0.49 | 0.20 |
| mid | -58% | -0.51% | -0.41 | 0.28 |
| high | 101% | 0.88% | 0.75 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.192% | 22.1% | 989 |
| NVDA@2004-01-02 | NVDA | 0.187% | 21.5% | 2517 |
| W@2014-10-02 | W | 0.157% | 18.0% | 1574 |
| TWLO@2016-06-23 | TWLO | 0.147% | 16.9% | 1133 |
| FB@2012-05-18 | FB | 0.147% | 16.8% | 2162 |
| TSS@2004-01-02 |  | 0.126% | 14.4% | 1949 |
| ACAD@2004-05-27 | ACAD | 0.119% | 13.7% | 2245 |
| ORLY@2004-01-02 | ORLY | 0.115% | 13.2% | 2517 |
| WHR@2004-01-02 | WHR | 0.112% | 12.9% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.100% | 11.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00976 | 61.9% | 0.6041% | 6.9% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00531 | 79.9% | 0.4244% | 4.9% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00586 | 65.4% | 0.3834% | 4.4% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00555 | 66.3% | 0.3683% | 4.2% |  |
| 2020-03-24 | W@2014-10-02 | W | 0.00772 | 42.8% | 0.3306% | 3.8% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.00720 | 42.4% | 0.3057% | 3.5% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00545 | 53.6% | 0.2924% | 3.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00448 | 64.4% | 0.2881% | 3.3% |  |
| 2020-04-06 | W@2014-10-02 | W | 0.00657 | 41.2% | 0.2708% | 3.1% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.00700 | -38.1% | -0.2667% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 700% of the gross P&L (30% of the absolute contributions); top 10 names: 164%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.71% against 0.65%).
- Against the market: long side 0.88% a year (Sharpe 0.42), short side -0.22% (Sharpe -0.17; positive = its names lagged the market); long share 134%. Raw: long 8.73%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.48% | 0.47 | 0.20 |
| mid | -74% | -0.48% | -0.38 | 0.27 |
| high | 100% | 0.65% | 0.48 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | 0.193% | 29.8% | 1133 |
| NVDA@2004-01-02 | NVDA | 0.178% | 27.4% | 2517 |
| FB@2012-05-18 | FB | 0.157% | 24.2% | 2162 |
| MNK@2013-07-01 | MNK | -0.152% | -23.5% | 1302 |
| ENPH@2012-03-30 | ENPH | 0.124% | 19.2% | 989 |
| ACAD@2004-05-27 | ACAD | 0.117% | 18.0% | 2245 |
| AMZN@2004-01-02 | AMZN | 0.115% | 17.7% | 2517 |
| ANET@2014-06-06 | ANET | 0.112% | 17.3% | 1660 |
| ORLY@2004-01-02 | ORLY | 0.110% | 17.0% | 2517 |
| TSS@2004-01-02 |  | 0.106% | 16.4% | 1949 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00916 | 53.6% | 0.4913% | 7.6% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00721 | -66.0% | -0.4756% | -7.3% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.01238 | -38.1% | -0.4716% | -7.3% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00640 | 61.9% | 0.3960% | 6.1% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.00765 | -44.4% | -0.3401% | -5.3% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.00970 | -34.0% | -0.3297% | -5.1% |  |
| 2017-10-23 | AIMT@2015-08-06 | AIMT | 0.01160 | 28.4% | 0.3291% | 5.1% |  |
| 2017-12-01 | EGBN@2004-01-02 | EGBN | 0.01335 | -24.5% | -0.3269% | -5.0% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | 0.00756 | 43.1% | 0.3262% | 5.0% |  |
| 2017-12-06 | VRA@2010-10-21 | VRA | 0.01164 | 27.7% | 0.3221% | 5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.81 | -0.70 | -0.59 |

## Trials

Trials in this window, every evaluation counted: **84,604**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
