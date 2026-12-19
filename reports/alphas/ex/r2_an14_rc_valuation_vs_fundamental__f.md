# r2_an14_rc_valuation_vs_fundamental__f

Cell F only (downgrade with a cut target, upgrade with a raised one), sign a, DECAY 42.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.29 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 21% / 69% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.21 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.27 |
| residual Sharpe after momentum and reversal | 0.29 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.49 |
| rank IC x 100 | 0.17 | 0.22 |
| IC t-stat | 3.21 | 3.90 |
| P&L t-stat, gross, unsmoothed | 1.13 | 0.88 |
| Sharpe, gross, best-net half-life | 0.49 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.29** | 0.39 | 0.02 | 0.47 |
| unsmoothed (h0) | 0.35 | 0.34 | 0.32 | -0.14 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.11 | 0.09 | 0.07 | -0.04 | -0.05 | 0.65 | -0.04 | 0.25 | 0.14 | -0.28 | -0.24 | -0.22 | -0.18 | 0.21 | 0.47 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.35 | -0.70% | 1.92% | 15.3% |
| 2 | -0.13 | 0.26 | -0.53% | 1.32% | 10.5% |
| 5 | -0.08 | 0.26 | -0.31% | 1.05% | 8.3% |
| 10 | -0.05 | 0.27 | -0.18% | 0.82% | 6.5% |
| 20 | 0.03 | 0.32 | 0.10% | 0.62% | 4.9% |
| 40 | 0.14 | 0.41 | 0.38% | 0.47% | 3.7% |
| 60 | 0.24 | 0.49 | 0.62% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.18 | 0.18 | 0.18 | 0.17 | 0.14 | 0.15 | 0.16 | 0.14 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.09 | 0.09 | 0.11 | 0.12 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 1.09 | 0.77 | 1.19 | 0.43 | 1.09 | 0.77 |
| 2013 | 0.43 | 1.33 | 0.99 | 1.56 | 0.79 | 1.33 | 0.99 |
| 2014 | 0.15 | 1.36 | 1.00 | 0.79 | 0.01 | 1.36 | 1.00 |
| 2015 | 0.26 | 0.66 | 0.36 | 1.88 | 1.15 | 0.66 | 0.36 |
| 2016 | -0.05 | -1.86 | -2.13 | -0.67 | -1.22 | -1.86 | -2.13 |
| 2017 | -0.16 | 0.99 | 0.73 | 0.57 | 0.25 | 0.99 | 0.73 |
| 2018 | 0.12 | -0.45 | -0.69 | 0.01 | -0.41 | -0.45 | -0.69 |
| 2019 | 0.23 | 0.51 | 0.29 | 0.09 | -0.49 | 0.51 | 0.29 |
| 2020 | -0.00 | 0.28 | 0.09 | -1.02 | -1.46 | 0.28 | 0.09 |
| 2021 | 0.36 | 1.88 | 1.65 | 0.87 | 0.27 | 1.88 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: -54% of the gross P&L (21% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.28% against 1.28%).
- Against the market: long side 0.84% a year (Sharpe 0.47), short side 0.43% (Sharpe 0.22; positive = its names lagged the market); long share 66%. Raw: long 8.71%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.08% | 0.09 | 0.15 |
| mid | 58% | 0.75% | 0.58 | 0.30 |
| high | 35% | 0.45% | 0.24 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.152% | 11.9% | 464 |
| ARWR@2004-09-03 | ARWR | 0.127% | 9.9% | 1247 |
| AMD@2004-01-02 | AMD | 0.123% | 9.6% | 1532 |
| ADNT@2016-10-31 | ADNT | 0.117% | 9.1% | 994 |
| FB@2012-05-18 | FB | 0.097% | 7.6% | 2162 |
| SQ@2015-11-19 | SQ | 0.097% | 7.5% | 1279 |
| ARNA@2004-01-02 | ARNA | 0.089% | 6.9% | 970 |
| AMC@2013-12-18 | AMC | 0.088% | 6.9% | 943 |
| AAPL@2004-01-02 | AAPL | -0.088% | -6.9% | 2438 |
| ESPR@2013-06-26 | ESPR | 0.086% | 6.7% | 1750 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-06-18 | ARWR@2004-09-03 | ARWR | 0.02457 | 24.0% | 0.5904% | 4.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00611 | 85.8% | -0.5247% | -4.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00445 | 95.2% | 0.4241% | 3.3% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00538 | 74.6% | 0.4012% | 3.1% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.01323 | 28.7% | 0.3797% | 3.0% |  |
| 2018-05-08 | PI@2016-07-21 | PI | -0.01320 | 28.1% | -0.3713% | -2.9% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00557 | 62.5% | 0.3484% | 2.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00459 | 74.6% | -0.3426% | -2.7% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.01165 | 26.0% | -0.3029% | -2.4% |  |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | 0.00823 | 36.7% | 0.3024% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: 16% of the gross P&L (15% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.48% against 1.47%).
- Against the market: long side 1.68% a year (Sharpe 0.56), short side -0.22% (Sharpe -0.07; positive = its names lagged the market); long share 115%. Raw: long 8.87%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.21% | 0.12 | 0.12 |
| mid | 77% | 1.13% | 0.46 | 0.28 |
| high | 9% | 0.13% | 0.04 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYNE@2015-08-05 | ZYNE | 0.336% | 22.9% | 21 |
| VRX@2004-01-02 | BHC | 0.329% | 22.4% | 551 |
| SEDG@2015-03-26 | SEDG | 0.279% | 19.0% | 259 |
| OPK@2007-06-13 | OPK | -0.278% | -19.0% | 41 |
| APA@2004-01-02 | APA | -0.216% | -14.8% | 750 |
| MNK@2013-07-01 | MNK | 0.216% | 14.7% | 132 |
| WDC@2004-01-02 | WDC | -0.208% | -14.2% | 823 |
| ARWR@2004-09-03 | ARWR | 0.190% | 13.0% | 160 |
| WPI@2004-01-02 | AGN | 0.187% | 12.7% | 327 |
| AMD@2004-01-02 | AMD | 0.162% | 11.0% | 436 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.11485 | 20.8% | 2.3874% | 16.3% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.05792 | -35.5% | 2.0565% | 14.0% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.02958 | 52.5% | 1.5530% | 10.6% |  |
| 2017-11-09 | OPK@2007-06-13 | OPK | 0.08972 | -16.0% | -1.4396% | -9.8% |  |
| 2018-03-23 | WDC@2004-01-02 | WDC | 0.15588 | -8.4% | -1.3125% | -9.0% |  |
| 2017-08-14 | ZYNE@2015-08-05 | ZYNE | -0.13793 | -8.7% | 1.1968% | 8.2% |  |
| 2018-05-08 | VRX@2004-01-02 | VRX | 0.13414 | 8.9% | 1.1892% | 8.1% |  |
| 2017-11-02 | WPI@2004-01-02 | AGN | -0.21348 | -5.0% | 1.0641% | 7.3% |  |
| 2017-07-03 | CARA@2014-01-31 | CARA | -0.14547 | 6.8% | -0.9831% | -6.7% |  |
| 2017-11-01 | WPI@2004-01-02 | AGN | -0.22984 | 4.1% | -0.9532% | -6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.21 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **89,399**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
