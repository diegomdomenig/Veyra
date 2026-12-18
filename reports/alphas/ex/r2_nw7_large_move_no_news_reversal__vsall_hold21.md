# r2_nw7_large_move_no_news_reversal__vsall_hold21

As __vsall, held flat for 21 sessions (the event study's reversal runs through k+22 on both signs).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.05** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.83 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.16 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 17% / -4% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.31 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 80% |
| event IC (scored names only), mean / t-stat | 0.0060 / 4.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 1.04% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.63 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.57 | 0.36 |
| residual Sharpe after momentum and reversal | 0.83 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 0.71 |
| rank IC x 100 | -0.03 | 0.18 |
| IC t-stat | -0.31 | 1.73 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.18 |
| Sharpe, gross, best-net half-life | 1.05 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.20 |
| best-net half-life | 20 | 20 |
| style R² | 0.20 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.05 | **0.83** | -0.01 | 0.19 | 0.15 |
| unsmoothed (h0) | 0.57 | 0.11 | 0.05 | 0.39 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.16 | -0.05 | -0.04 | 0.03 | 0.14 | -0.09 | -0.30 | 0.08 | -0.16 | 0.07 | 0.13 | 0.19 | 0.14 | 0.07 | 0.20 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.57 | -0.93% | 2.10% | 16.7% |
| 2 | 0.06 | 0.80 | 0.13% | 1.49% | 11.8% |
| 5 | 0.24 | 0.95 | 0.49% | 1.23% | 9.7% |
| 10 | 0.38 | 1.05 | 0.71% | 0.98% | 7.8% |
| 20 | 0.46 | 1.05 | 0.77% | 0.73% | 5.8% |
| 40 | 0.38 | 0.89 | 0.60% | 0.55% | 4.4% |
| 60 | 0.32 | 0.79 | 0.50% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.09 | -0.06 | -0.09 | -0.04 | -0.07 | -0.02 | -0.00 | 0.01 | 0.05 | 0.04 | -0.02 | -0.04 | 0.02 | 0.04 | 0.07 | 0.02 | -0.02 | -0.02 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 1.76 | 0.81 | 1.80 | 0.23 | 1.51 | 0.71 |
| 2013 | -0.35 | 0.11 | -0.87 | -0.89 | -2.47 | 0.05 | -0.78 |
| 2014 | -0.40 | 0.87 | 0.12 | 0.64 | -0.56 | 0.50 | -0.12 |
| 2015 | 0.19 | 1.11 | 0.39 | 1.06 | -0.07 | 1.32 | 0.73 |
| 2016 | -0.30 | -0.58 | -1.29 | -0.72 | -1.90 | 0.13 | -0.49 |
| 2017 | 0.18 | 0.04 | -0.74 | -0.98 | -2.22 | 0.23 | -0.40 |
| 2018 | -0.11 | 0.89 | -0.05 | 0.98 | -0.42 | 0.76 | -0.00 |
| 2019 | 0.13 | 2.22 | 1.55 | 1.19 | 0.11 | 2.12 | 1.53 |
| 2020 | -0.56 | 1.13 | 0.73 | 0.45 | -0.07 | 1.17 | 0.78 |
| 2021 | 0.85 | 2.95 | 2.31 | 2.35 | 1.43 | 2.45 | 1.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.05

- Top 1% of name-days: -7% of the gross P&L (17% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 2.06% against 1.94%).
- Against the market: long side 0.91% a year (Sharpe 0.73), short side 1.03% (Sharpe 0.85; positive = its names lagged the market); long share 47%. Raw: long 8.77%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.64% | 0.60 | 0.37 |
| mid | 38% | 0.73% | 0.69 | 0.34 |
| high | 29% | 0.57% | 0.71 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.062% | -3.2% | 1491 |
| KMRT@2004-01-02 | SHLD | 0.051% | 2.6% | 1490 |
| TMSTw@2014-06-19 | TMST | 0.050% | 2.6% | 1174 |
| BE@2018-07-25 | BE | -0.043% | -2.2% | 547 |
| SSW@2005-08-09 | ATCO | 0.039% | 2.0% | 2517 |
| GME@2004-01-02 | GME | -0.037% | -1.9% | 2285 |
| TDSC@2004-01-02 | DDD | -0.036% | -1.8% | 2434 |
| ALLK@2018-07-19 | ALLK | 0.035% | 1.8% | 610 |
| WOR@2004-01-02 | WOR | -0.035% | -1.8% | 2517 |
| PBF@2012-12-13 | PBF | -0.034% | -1.8% | 1974 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00294 | 110.5% | 0.3247% | 1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00151 | 172.2% | -0.2592% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00260 | 95.2% | -0.2475% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 230.9% | -0.2342% | -1.2% |  |
| 2020-07-15 | BE@2018-07-25 | BE | -0.00669 | 34.8% | -0.2330% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00167 | 134.8% | -0.2257% | -1.2% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00349 | -60.0% | -0.2095% | -1.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00195 | 106.0% | -0.2064% | -1.1% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00563 | 36.2% | 0.2040% | 1.1% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00341 | 57.2% | -0.1952% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: -68% of the gross P&L (22% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.77% against 1.43%).
- Against the market: long side 0.58% a year (Sharpe 0.37), short side 0.86% (Sharpe 0.50; positive = its names lagged the market); long share 40%. Raw: long 8.44%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.28% | 0.20 | 0.38 |
| mid | 42% | 0.61% | 0.45 | 0.34 |
| high | 38% | 0.54% | 0.55 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.090% | -6.3% | 1491 |
| MGNX@2013-10-10 | MGNX | -0.064% | -4.5% | 1742 |
| KMRT@2004-01-02 | SHLD | 0.057% | 4.0% | 1490 |
| ASPS@2009-08-10 | ASPS | -0.053% | -3.7% | 2223 |
| SGMO@2004-01-02 | SGMO | 0.052% | 3.6% | 1890 |
| MSTR@2004-01-02 | MSTR | -0.051% | -3.6% | 2517 |
| SXC@2011-07-21 | SXC | 0.046% | 3.2% | 1612 |
| TMSTw@2014-06-19 | TMST | 0.045% | 3.2% | 1174 |
| MYOK@2015-10-29 |  | -0.045% | -3.2% | 797 |
| CENX@2004-01-02 | CENX | -0.045% | -3.1% | 1972 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00313 | 230.9% | -0.7220% | -5.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00370 | 193.5% | -0.7150% | -5.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00397 | 95.2% | -0.3784% | -2.7% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00563 | 65.4% | -0.3683% | -2.6% |  |
| 2020-06-30 | BE@2018-07-25 | BE | -0.00903 | 32.4% | -0.2923% | -2.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00243 | 119.6% | -0.2906% | -2.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00331 | -87.3% | -0.2894% | -2.0% | yes |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00338 | 85.3% | -0.2888% | -2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00166 | 172.2% | -0.2863% | -2.0% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | -0.00475 | 58.6% | -0.2782% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.01 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **54,182**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
