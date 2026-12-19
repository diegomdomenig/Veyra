# r2_in61_gift_family_transfer__late

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; only events whose earliest trade date is more than 5 sessions before E (late reports, the contrast to variant d).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.23 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.18 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1209% / 28% / 385% |
| rank IC (1 session ahead), mean | -0.0079 |
| IC information ratio, annualised | -1.49 |
| IC t-stat (Newey-West, 10 lags) | -4.65 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / -0.54% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.28 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.04 | -0.01 |
| residual Sharpe after momentum and reversal | 0.23 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.30 |
| rank IC x 100 | -0.79 | -0.34 |
| IC t-stat | -4.65 | -2.87 |
| P&L t-stat, gross, unsmoothed | -0.12 | -0.03 |
| Sharpe, gross, best-net half-life | 0.22 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.07 |
| best-net half-life | 40 | 40 |
| style R² | 0.01 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **0.23** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.04 | -0.05 | -0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | 0.00 | -0.03 | 0.01 | -0.06 | 0.04 | 0.03 | 0.01 | 0.02 | 0.01 | -0.03 | -0.00 | -0.04 | 0.01 | 0.01 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | -0.04 | -0.91% | 0.59% | 4.7% |
| 2 | -0.37 | -0.02 | -0.74% | 0.45% | 3.6% |
| 5 | -0.30 | 0.03 | -0.59% | 0.40% | 3.2% |
| 10 | -0.28 | 0.03 | -0.54% | 0.35% | 2.8% |
| 20 | -0.17 | 0.13 | -0.32% | 0.31% | 2.4% |
| 40 | -0.08 | 0.22 | -0.14% | 0.27% | 2.2% |
| 60 | -0.08 | 0.22 | -0.14% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.79 | -0.79 | -0.78 | -0.79 | -0.82 | -0.81 | -0.80 | -0.80 | -0.80 | -0.80 | -0.79 | -0.80 | -0.83 | -0.83 | -0.83 | -0.86 | -0.86 | -0.83 | -0.85 | -0.87 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.77 | -0.26 | -0.58 | -0.51 | -0.94 | -0.31 | -0.63 |
| 2013 | -0.33 | -1.23 | -1.66 | -0.72 | -1.27 | -1.23 | -1.65 |
| 2014 | -1.48 | -0.04 | -0.38 | 0.40 | -0.01 | 0.20 | -0.13 |
| 2015 | -1.28 | -0.19 | -0.47 | -0.49 | -0.83 | -0.42 | -0.69 |
| 2016 | 0.27 | 0.84 | 0.55 | -0.03 | -0.41 | 0.89 | 0.60 |
| 2017 | -1.53 | 1.03 | 0.71 | 1.20 | 0.76 | 1.16 | 0.85 |
| 2018 | -0.04 | -0.79 | -1.07 | -1.22 | -1.60 | -0.95 | -1.22 |
| 2019 | -1.04 | 0.44 | 0.17 | -0.23 | -0.92 | 0.36 | 0.09 |
| 2020 | -1.09 | 1.43 | 1.15 | 1.23 | 0.87 | 1.55 | 1.27 |
| 2021 | -0.65 | 0.12 | -0.19 | -0.43 | -0.86 | 0.17 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: 1209% of the gross P&L (28% of the absolute contributions); top 10 names: 385%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.30% against 0.37%).
- Against the market: long side 0.87% a year (Sharpe 0.45), short side -0.50% (Sharpe -0.44; positive = its names lagged the market); long share 236%. Raw: long 8.74%, short -8.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 152% | 0.57% | 0.46 | 0.20 |
| mid | -178% | -0.66% | -0.49 | 0.28 |
| high | 126% | 0.47% | 0.39 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FB@2012-05-18 | FB | 0.209% | 56.0% | 2162 |
| ORLY@2004-01-02 | ORLY | 0.148% | 39.8% | 2517 |
| W@2014-10-02 | W | 0.144% | 38.8% | 1574 |
| WHR@2004-01-02 | WHR | 0.144% | 38.6% | 2517 |
| TRUP@2014-07-18 | TRUP | 0.138% | 37.1% | 946 |
| FTSV@2018-06-28 |  | 0.136% | 36.4% | 62 |
| TNET@2014-03-27 | TNET | 0.135% | 36.3% | 1701 |
| NVDA@2004-01-02 | NVDA | 0.128% | 34.3% | 2517 |
| ODFL@2004-01-02 | ODFL | 0.125% | 33.7% | 2517 |
| TSS@2004-01-02 |  | 0.125% | 33.7% | 1949 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.01357 | 61.9% | 0.8402% | 22.6% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00793 | 79.9% | 0.6337% | 17.0% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00887 | 66.3% | 0.5885% | 15.8% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00761 | 65.4% | 0.4976% | 13.4% |  |
| 2020-03-24 | W@2014-10-02 | W | 0.00934 | 42.8% | 0.4002% | 10.8% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.00993 | -38.1% | -0.3782% | -10.2% |  |
| 2018-11-08 | DMN@2004-01-02 | PYX | 0.01316 | -27.7% | -0.3650% | -9.8% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.01037 | -34.0% | -0.3525% | -9.5% |  |
| 2020-04-06 | W@2014-10-02 | W | 0.00796 | 41.2% | 0.3283% | 8.8% |  |
| 2016-01-19 | FTK@2005-07-27 | FTK | 0.01303 | -24.7% | -0.3217% | -8.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: -6719% of the gross P&L (35% of the absolute contributions); top 10 names: -1445%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.04% against -0.08%).
- Against the market: long side 0.24% a year (Sharpe 0.11), short side -0.31% (Sharpe -0.25; positive = its names lagged the market); long share -375%. Raw: long 7.53%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -569% | 0.45% | 0.36 | 0.19 |
| mid | 643% | -0.50% | -0.35 | 0.26 |
| high | 26% | -0.02% | -0.01 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FB@2012-05-18 | FB | 0.222% | -282.8% | 2096 |
| TNET@2014-03-27 | TNET | 0.144% | -184.1% | 1635 |
| TSS@2004-01-02 |  | 0.144% | -183.7% | 1917 |
| ORLY@2004-01-02 | ORLY | 0.140% | -178.9% | 2451 |
| DKS@2004-01-02 | DKS | 0.140% | -178.6% | 2451 |
| FTK@2005-07-27 | FTK | -0.121% | 154.1% | 1447 |
| DVN@2004-01-02 | DVN | 0.118% | -150.6% | 2451 |
| POOL@2004-01-02 | POOL | 0.117% | -149.3% | 2451 |
| TWLO@2016-06-23 | TWLO | 0.116% | -147.8% | 1067 |
| BTU@2004-01-02 | BTU | 0.113% | -143.7% | 877 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.02222 | -38.1% | -0.8463% | 108.1% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00910 | 61.9% | 0.5636% | -72.0% |  |
| 2017-12-01 | EGBN@2004-01-02 | EGBN | 0.02143 | -24.5% | -0.5248% | 67.0% |  |
| 2017-12-06 | VRA@2010-10-21 | VRA | 0.01890 | 27.7% | 0.5228% | -66.8% |  |
| 2017-10-23 | AIMT@2015-08-06 | AIMT | 0.01707 | 28.4% | 0.4844% | -61.9% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.01366 | -34.0% | -0.4642% | 59.3% |  |
| 2018-11-08 | DMN@2004-01-02 | PYX | 0.01620 | -27.7% | -0.4494% | 57.4% |  |
| 2019-11-18 | ABMD@2004-01-02 | ABMD | 0.02112 | -20.2% | -0.4270% | 54.5% |  |
| 2015-11-09 | FTK@2005-07-27 | FTK | 0.02149 | -19.3% | -0.4156% | 53.1% |  |
| 2018-11-08 | ZAYO@2014-10-17 | ZAYO | 0.01610 | -25.7% | -0.4144% | 52.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.68 | -0.68 | -0.63 |

## Trials

Trials in this window, every evaluation counted: **85,080**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
