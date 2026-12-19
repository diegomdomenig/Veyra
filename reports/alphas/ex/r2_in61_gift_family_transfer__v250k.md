# r2_in61_gift_family_transfer__v250k

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $250,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120 (variant c).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 565% / 24% / 211% |
| rank IC (1 session ahead), mean | -0.0079 |
| IC information ratio, annualised | -1.47 |
| IC t-stat (Newey-West, 10 lags) | -4.79 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0032 / -1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / -0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.23 |
| residual Sharpe after momentum and reversal | 0.40 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.44 |
| rank IC x 100 | -0.79 | -0.31 |
| IC t-stat | -4.79 | -2.78 |
| P&L t-stat, gross, unsmoothed | 0.99 | 0.72 |
| Sharpe, gross, best-net half-life | 0.44 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.40** | 0.04 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.30 | 0.25 | 0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.00 | 0.03 | -0.01 | -0.00 | -0.06 | 0.11 | 0.02 | 0.09 | 0.04 | -0.06 | -0.05 | -0.06 | -0.05 | 0.07 | 0.03 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.30 | -0.25% | 0.50% | 3.9% |
| 2 | -0.11 | 0.28 | -0.18% | 0.39% | 3.1% |
| 5 | -0.11 | 0.26 | -0.17% | 0.35% | 2.8% |
| 10 | -0.10 | 0.26 | -0.16% | 0.32% | 2.6% |
| 20 | -0.04 | 0.32 | -0.06% | 0.29% | 2.3% |
| 40 | 0.06 | 0.41 | 0.09% | 0.27% | 2.1% |
| 60 | 0.09 | 0.44 | 0.13% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.79 | -0.78 | -0.79 | -0.80 | -0.81 | -0.81 | -0.81 | -0.81 | -0.79 | -0.79 | -0.79 | -0.79 | -0.79 | -0.80 | -0.81 | -0.83 | -0.85 | -0.86 | -0.88 | -0.88 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.68 | -0.23 | -0.63 | 0.34 | -0.17 | -0.23 | -0.63 |
| 2013 | -0.50 | -0.55 | -0.99 | -0.83 | -1.37 | -0.55 | -0.99 |
| 2014 | -1.54 | -0.37 | -0.78 | 0.40 | -0.12 | -0.37 | -0.78 |
| 2015 | -0.93 | 0.29 | -0.04 | 0.27 | -0.18 | 0.29 | -0.04 |
| 2016 | 0.00 | 0.69 | 0.32 | 0.10 | -0.36 | 0.69 | 0.32 |
| 2017 | -1.09 | 0.71 | 0.34 | 0.84 | 0.38 | 0.71 | 0.34 |
| 2018 | -0.28 | -0.11 | -0.43 | -0.08 | -0.49 | -0.11 | -0.43 |
| 2019 | -1.20 | 0.41 | 0.07 | -1.39 | -1.84 | 0.41 | 0.07 |
| 2020 | -1.03 | 2.35 | 2.05 | 2.38 | 1.98 | 2.35 | 2.05 |
| 2021 | -0.64 | 0.03 | -0.30 | 0.23 | -0.23 | 0.03 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: 565% of the gross P&L (24% of the absolute contributions); top 10 names: 211%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.62% against 0.63%).
- Against the market: long side 1.15% a year (Sharpe 0.63), short side -0.52% (Sharpe -0.43; positive = its names lagged the market); long share 182%. Raw: long 9.02%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.47% | 0.48 | 0.20 |
| mid | -93% | -0.59% | -0.48 | 0.28 |
| high | 118% | 0.75% | 0.65 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.183% | 28.9% | 989 |
| NVDA@2004-01-02 | NVDA | 0.171% | 27.1% | 2517 |
| W@2014-10-02 | W | 0.148% | 23.4% | 1574 |
| TWLO@2016-06-23 | TWLO | 0.138% | 21.8% | 1133 |
| FB@2012-05-18 | FB | 0.136% | 21.4% | 2162 |
| ORLY@2004-01-02 | ORLY | 0.127% | 20.1% | 2517 |
| TSS@2004-01-02 |  | 0.116% | 18.3% | 1949 |
| ACAD@2004-05-27 | ACAD | 0.114% | 18.0% | 2245 |
| WHR@2004-01-02 | WHR | 0.106% | 16.7% | 2517 |
| PAYC@2014-04-15 | PAYC | 0.096% | 15.2% | 1701 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00919 | 61.9% | 0.5687% | 9.0% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00487 | 79.9% | 0.3897% | 6.2% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00537 | 65.4% | 0.3514% | 5.6% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00520 | 66.3% | 0.3450% | 5.5% |  |
| 2020-03-24 | W@2014-10-02 | W | 0.00785 | 42.8% | 0.3364% | 5.3% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.00680 | 42.4% | 0.2887% | 4.6% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00438 | 64.4% | 0.2818% | 4.5% |  |
| 2020-04-06 | W@2014-10-02 | W | 0.00669 | 41.2% | 0.2757% | 4.4% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00512 | 53.6% | 0.2747% | 4.3% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.00630 | 39.6% | 0.2496% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 831% of the gross P&L (29% of the absolute contributions); top 10 names: 200%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.56% against 0.50%).
- Against the market: long side 0.78% a year (Sharpe 0.38), short side -0.28% (Sharpe -0.21; positive = its names lagged the market); long share 155%. Raw: long 8.64%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | 0.52% | 0.52 | 0.20 |
| mid | -101% | -0.50% | -0.43 | 0.27 |
| high | 97% | 0.48% | 0.37 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | 0.182% | 36.5% | 1133 |
| NVDA@2004-01-02 | NVDA | 0.162% | 32.5% | 2517 |
| FB@2012-05-18 | FB | 0.146% | 29.3% | 2162 |
| MNK@2013-07-01 | MNK | -0.142% | -28.5% | 1302 |
| ENPH@2012-03-30 | ENPH | 0.119% | 23.8% | 989 |
| ORLY@2004-01-02 | ORLY | 0.114% | 22.9% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.111% | 22.2% | 2245 |
| ANET@2014-06-06 | ANET | 0.106% | 21.2% | 1660 |
| AMZN@2004-01-02 | AMZN | 0.103% | 20.7% | 2517 |
| TSS@2004-01-02 |  | 0.099% | 19.9% | 1949 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00873 | 53.6% | 0.4684% | 9.4% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.01189 | -38.1% | -0.4528% | -9.1% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00683 | -66.0% | -0.4506% | -9.0% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00595 | 61.9% | 0.3681% | 7.4% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.00726 | -44.4% | -0.3225% | -6.5% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | 0.00746 | 43.1% | 0.3219% | 6.5% |  |
| 2017-10-23 | AIMT@2015-08-06 | AIMT | 0.01081 | 28.4% | 0.3066% | 6.2% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.00882 | -34.0% | -0.2998% | -6.0% |  |
| 2017-12-01 | EGBN@2004-01-02 | EGBN | 0.01207 | -24.5% | -0.2955% | -5.9% |  |
| 2016-11-03 | FIT@2015-06-18 | FIT | 0.00877 | -33.6% | -0.2943% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.84 | -0.72 | -0.65 |

## Trials

Trials in this window, every evaluation counted: **84,968**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
