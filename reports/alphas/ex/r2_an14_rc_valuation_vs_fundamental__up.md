# r2_an14_rc_valuation_vs_fundamental__up

Main on upgrades only: +1 with a raised target (F), -1 with a cut target (V), DECAY 42.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -36% / 27% / 53% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.13% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.06 | 0.00 |
| residual Sharpe after momentum and reversal | 0.27 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.50 |
| rank IC x 100 | -0.03 | 0.02 |
| IC t-stat | -0.56 | 0.48 |
| P&L t-stat, gross, unsmoothed | 0.18 | 0.01 |
| Sharpe, gross, best-net half-life | 0.35 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **0.27** | 0.26 | -0.05 | 0.18 |
| unsmoothed (h0) | 0.06 | 0.01 | 0.19 | -0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.17 | 0.00 | 0.08 | -0.04 | 0.01 | 0.38 | 0.07 | 0.14 | 0.14 | -0.20 | -0.20 | -0.18 | -0.11 | 0.13 | 0.20 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.06 | -2.38% | 2.38% | 18.9% |
| 2 | -0.66 | -0.18 | -2.58% | 1.66% | 13.1% |
| 5 | -0.60 | -0.18 | -2.25% | 1.32% | 10.5% |
| 10 | -0.51 | -0.16 | -1.91% | 1.06% | 8.4% |
| 20 | -0.40 | -0.11 | -1.44% | 0.81% | 6.4% |
| 40 | -0.05 | 0.23 | -0.15% | 0.58% | 4.6% |
| 60 | 0.08 | 0.35 | 0.21% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.01 | -0.01 | -0.02 | -0.06 | -0.06 | -0.04 | -0.02 | 0.00 | -0.01 | -0.01 | -0.01 | -0.03 | -0.03 | 0.01 | -0.00 | -0.03 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.61 | -0.88 | 0.23 | -0.51 | -0.61 | -0.88 |
| 2013 | 0.05 | 0.82 | 0.46 | 1.04 | 0.00 | 0.82 | 0.46 |
| 2014 | -0.00 | 0.84 | 0.49 | 0.52 | -0.30 | 0.84 | 0.49 |
| 2015 | -0.25 | -0.28 | -0.59 | -1.49 | -2.23 | -0.28 | -0.59 |
| 2016 | 0.14 | -0.29 | -0.53 | 1.07 | 0.53 | -0.29 | -0.53 |
| 2017 | 0.10 | 0.74 | 0.52 | 0.72 | 0.23 | 0.74 | 0.52 |
| 2018 | 0.05 | 0.38 | 0.11 | -0.61 | -1.09 | 0.38 | 0.11 |
| 2019 | -0.18 | -0.51 | -0.75 | -0.86 | -1.44 | -0.51 | -0.75 |
| 2020 | -0.06 | 1.67 | 1.42 | -0.33 | -0.98 | 1.67 | 1.42 |
| 2021 | 0.05 | 0.81 | 0.53 | 0.77 | 0.10 | 0.81 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: -36% of the gross P&L (27% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.01% against 0.95%).
- Against the market: long side 0.81% a year (Sharpe 0.37), short side 0.13% (Sharpe 0.05; positive = its names lagged the market); long share 86%. Raw: long 8.68%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.62% | 0.44 | 0.15 |
| mid | -35% | -0.34% | -0.22 | 0.29 |
| high | 70% | 0.67% | 0.36 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FB@2012-05-18 | FB | 0.204% | 21.3% | 2162 |
| ARNA@2004-01-02 | ARNA | 0.202% | 21.2% | 970 |
| NVAX@2004-01-02 | NVAX | 0.198% | 20.8% | 453 |
| MRTX@2013-07-15 | MRTX | 0.168% | 17.6% | 710 |
| SQ@2015-11-19 | SQ | 0.167% | 17.5% | 1279 |
| NE@2004-01-02 | NE | -0.163% | -17.1% | 1370 |
| ADT@2018-01-19 | ADT | -0.156% | -16.3% | 293 |
| BAS@2005-12-09 | BAS | 0.143% | 15.0% | 943 |
| GPRO@2014-06-26 | GPRO | -0.133% | -14.0% | 1038 |
| APA@2004-01-02 | APA | -0.126% | -13.3% | 2139 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-14 | SWCH@2017-10-06 | SWCH | -0.04904 | -23.7% | 1.1597% | 12.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.01052 | 92.5% | -0.9731% | -10.2% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.02838 | 28.7% | 0.8144% | 8.6% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.02564 | 29.6% | 0.7590% | 8.0% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00840 | 74.6% | 0.6263% | 6.6% |  |
| 2016-06-06 | MRTX@2013-07-15 | MRTX | -0.01358 | -44.4% | 0.6031% | 6.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00812 | 73.9% | 0.5998% | 6.3% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.02084 | -26.1% | 0.5433% | 5.7% |  |
| 2018-11-15 | SWCH@2017-10-06 | SWCH | -0.04767 | 11.3% | -0.5394% | -5.7% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00812 | 62.5% | 0.5080% | 5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -227% of the gross P&L (14% of the absolute contributions); top 10 names: -207%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.20% against 0.24%).
- Against the market: long side 0.80% a year (Sharpe 0.25), short side -0.56% (Sharpe -0.16; positive = its names lagged the market); long share 331%. Raw: long 7.82%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 260% | 0.62% | 0.31 | 0.12 |
| mid | -137% | -0.33% | -0.13 | 0.27 |
| high | -23% | -0.05% | -0.02 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APC@2004-01-02 | APC | -0.289% | -120.7% | 376 |
| MRTX@2013-07-15 | MRTX | 0.265% | 110.5% | 168 |
| WDC@2004-01-02 | WDC | -0.250% | -104.1% | 548 |
| ARWR@2004-09-03 | ARWR | -0.233% | -97.4% | 76 |
| APA@2004-01-02 | APA | -0.218% | -90.8% | 499 |
| FD@2004-01-02 | M | 0.190% | 79.4% | 192 |
| SPR@2006-11-21 | SPR | 0.178% | 74.1% | 364 |
| FINL@2004-01-02 | FINL | 0.175% | 73.1% | 220 |
| VRX@2004-01-02 | BHC | -0.159% | -66.3% | 304 |
| MTSI@2012-03-15 | MTSI | -0.156% | -64.9% | 123 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-06 | MRTX@2013-07-15 | MRTX | -0.03867 | -44.4% | 1.7176% | 71.7% |  |
| 2018-03-23 | WDC@2004-01-02 | WDC | 0.17612 | -8.4% | -1.4830% | -61.9% |  |
| 2017-05-01 | OCN@2004-01-02 | OCN | -0.03665 | 35.4% | -1.2964% | -54.1% |  |
| 2019-04-12 | APC@2004-01-02 | APC | -0.03899 | 32.0% | -1.2481% | -52.1% |  |
| 2012-01-20 | COI@2004-01-02 | CCOI | -0.05888 | -18.7% | 1.0988% | 45.9% |  |
| 2018-06-06 | VRX@2004-01-02 | VRX | -0.14235 | 7.7% | -1.0982% | -45.9% |  |
| 2018-06-05 | VRX@2004-01-02 | VRX | -0.14251 | 7.2% | -1.0300% | -43.0% |  |
| 2019-07-24 | SNAP@2017-03-02 | SNAP | 0.05231 | 18.7% | 0.9806% | 41.0% |  |
| 2018-05-31 | DG@2009-11-13 | DG | -0.10428 | -9.4% | 0.9766% | 40.8% |  |
| 2021-10-25 | BE@2018-07-25 | BE | -0.02601 | 37.1% | -0.9662% | -40.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.07 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **89,469**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
