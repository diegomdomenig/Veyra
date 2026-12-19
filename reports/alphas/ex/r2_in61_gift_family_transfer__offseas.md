# r2_in61_gift_family_transfer__offseas

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; only transfers with no trade date from 15 November to 31 December (a chosen date, not the tax calendar).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 536% / 27% / 184% |
| rank IC (1 session ahead), mean | -0.0083 |
| IC information ratio, annualised | -1.51 |
| IC t-stat (Newey-West, 10 lags) | -5.03 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / -0.54% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.33 | 0.25 |
| residual Sharpe after momentum and reversal | 0.46 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.49 |
| rank IC x 100 | -0.83 | -0.37 |
| IC t-stat | -5.03 | -3.26 |
| P&L t-stat, gross, unsmoothed | 1.08 | 0.78 |
| Sharpe, gross, best-net half-life | 0.52 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.46** | 0.04 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.33 | 0.29 | 0.04 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.06 | -0.02 | 0.01 | -0.03 | 0.10 | -0.03 | 0.09 | 0.03 | -0.05 | -0.05 | -0.05 | -0.06 | 0.09 | 0.03 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.33 | -0.12% | 0.50% | 3.9% |
| 2 | -0.04 | 0.30 | -0.08% | 0.39% | 3.1% |
| 5 | -0.05 | 0.27 | -0.10% | 0.35% | 2.8% |
| 10 | -0.02 | 0.30 | -0.03% | 0.32% | 2.6% |
| 20 | 0.08 | 0.39 | 0.14% | 0.30% | 2.4% |
| 40 | 0.19 | 0.50 | 0.32% | 0.27% | 2.2% |
| 60 | 0.21 | 0.52 | 0.34% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.83 | -0.81 | -0.83 | -0.84 | -0.83 | -0.85 | -0.84 | -0.86 | -0.84 | -0.85 | -0.85 | -0.85 | -0.86 | -0.87 | -0.88 | -0.90 | -0.90 | -0.90 | -0.92 | -0.92 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.60 | -0.28 | -0.65 | -0.18 | -0.61 | -0.28 | -0.65 |
| 2013 | -0.55 | 0.62 | 0.26 | -0.21 | -0.66 | 0.62 | 0.26 |
| 2014 | -1.48 | -0.26 | -0.63 | 0.46 | -0.01 | -0.26 | -0.63 |
| 2015 | -1.00 | -0.70 | -1.02 | -0.09 | -0.53 | -0.70 | -1.02 |
| 2016 | -0.07 | 1.32 | 1.00 | 0.02 | -0.37 | 1.32 | 1.00 |
| 2017 | -1.05 | 0.75 | 0.41 | 0.53 | 0.12 | 0.75 | 0.41 |
| 2018 | -0.48 | -0.35 | -0.64 | -0.39 | -0.79 | -0.35 | -0.64 |
| 2019 | -1.31 | 0.70 | 0.40 | -0.93 | -1.32 | 0.70 | 0.40 |
| 2020 | -1.04 | 2.53 | 2.25 | 2.80 | 2.46 | 2.53 | 2.25 |
| 2021 | -0.70 | 0.00 | -0.26 | 0.53 | 0.17 | 0.00 | -0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: 536% of the gross P&L (27% of the absolute contributions); top 10 names: 184%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.82% against 0.85%).
- Against the market: long side 1.39% a year (Sharpe 0.70), short side -0.54% (Sharpe -0.43; positive = its names lagged the market); long share 163%. Raw: long 9.25%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.50% | 0.45 | 0.19 |
| mid | -59% | -0.50% | -0.38 | 0.28 |
| high | 100% | 0.85% | 0.66 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.230% | 27.0% | 989 |
| W@2014-10-02 | W | 0.177% | 20.8% | 1574 |
| ACAD@2004-05-27 | ACAD | 0.176% | 20.7% | 2245 |
| NVDA@2004-01-02 | NVDA | 0.174% | 20.4% | 2517 |
| TWLO@2016-06-23 | TWLO | 0.149% | 17.5% | 1133 |
| FB@2012-05-18 | FB | 0.149% | 17.5% | 2162 |
| ORLY@2004-01-02 | ORLY | 0.141% | 16.6% | 2517 |
| WHR@2004-01-02 | WHR | 0.130% | 15.3% | 2517 |
| TSS@2004-01-02 |  | 0.119% | 14.1% | 1949 |
| FTSV@2018-06-28 |  | 0.118% | 13.9% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.01185 | 61.9% | 0.7334% | 8.6% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00678 | 79.9% | 0.5420% | 6.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00729 | 64.4% | 0.4692% | 5.5% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00675 | 65.4% | 0.4417% | 5.2% |  |
| 2020-03-24 | W@2014-10-02 | W | 0.00958 | 42.8% | 0.4105% | 4.8% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00609 | 66.3% | 0.4037% | 4.8% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.00861 | 42.4% | 0.3655% | 4.3% |  |
| 2020-04-06 | W@2014-10-02 | W | 0.00820 | 41.2% | 0.3378% | 4.0% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00619 | 53.6% | 0.3317% | 3.9% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | 0.00718 | -43.3% | -0.3110% | -3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: 881% of the gross P&L (33% of the absolute contributions); top 10 names: 178%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.70% against 0.62%).
- Against the market: long side 0.94% a year (Sharpe 0.42), short side -0.31% (Sharpe -0.23; positive = its names lagged the market); long share 150%. Raw: long 8.80%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.35% | 0.32 | 0.20 |
| mid | -88% | -0.55% | -0.43 | 0.27 |
| high | 132% | 0.82% | 0.58 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | 0.204% | 32.6% | 1133 |
| MNK@2013-07-01 | MNK | -0.182% | -29.1% | 1302 |
| ACAD@2004-05-27 | ACAD | 0.167% | 26.8% | 2245 |
| ENPH@2012-03-30 | ENPH | 0.157% | 25.2% | 989 |
| NVDA@2004-01-02 | NVDA | 0.152% | 24.4% | 2517 |
| FB@2012-05-18 | FB | 0.137% | 21.9% | 2162 |
| ORLY@2004-01-02 | ORLY | 0.131% | 21.0% | 2517 |
| GLUU@2007-03-22 |  | 0.124% | 19.8% | 880 |
| LTD@2004-01-02 |  | 0.113% | 18.1% | 2433 |
| MOT@2004-01-02 | MSI | 0.106% | 16.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00902 | 61.9% | 0.5583% | 9.0% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00769 | -66.0% | -0.5076% | -8.1% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00918 | 53.6% | 0.4921% | 7.9% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.01279 | -38.1% | -0.4869% | -7.8% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00580 | 64.4% | 0.3733% | 6.0% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.00830 | -44.4% | -0.3689% | -5.9% |  |
| 2017-12-06 | VRA@2010-10-21 | VRA | 0.01284 | 27.7% | 0.3553% | 5.7% |  |
| 2017-12-01 | EGBN@2004-01-02 | EGBN | 0.01411 | -24.5% | -0.3455% | -5.5% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | 0.00794 | 43.1% | 0.3424% | 5.5% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.00844 | 39.6% | 0.3345% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.90 | -0.73 | -0.67 |

## Trials

Trials in this window, every evaluation counted: **85,150**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
