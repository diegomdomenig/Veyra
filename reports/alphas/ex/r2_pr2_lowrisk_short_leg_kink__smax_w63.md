# r2_pr2_lowrisk_short_leg_kink__smax_w63

SMAX hinge with the 5 largest returns over 63 sessions (slower lottery).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.31 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.47 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -95% / 14% / -3% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 6.1% |
| cost-model cost a year | 1.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 0.51% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.43 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.41 | 0.42 |
| residual Sharpe after momentum and reversal | 0.31 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.48 |
| rank IC x 100 | -0.15 | 0.13 |
| IC t-stat | -1.13 | 1.19 |
| P&L t-stat, gross, unsmoothed | 1.05 | 1.19 |
| Sharpe, gross, best-net half-life | 0.37 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.00 |
| best-net half-life | 5 | 2 |
| style R² | 0.47 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.44 | **0.31** | -0.20 | 0.28 | 0.38 |
| unsmoothed (h0) | 0.41 | 0.17 | -0.17 | 0.33 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.40 | 0.38 | 0.06 | -0.10 | 0.06 | 0.15 | -0.41 | -0.35 | -0.07 | -0.35 | 0.13 | 0.25 | 0.19 | 0.09 | -0.05 | 0.47 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.41 | -1.08% | 1.77% | 14.1% |
| 2 | -0.12 | 0.44 | -0.26% | 1.02% | 8.1% |
| 5 | -0.09 | 0.37 | -0.20% | 0.76% | 6.1% |
| 10 | -0.16 | 0.23 | -0.36% | 0.63% | 5.0% |
| 20 | -0.30 | 0.04 | -0.68% | 0.53% | 4.2% |
| 40 | -0.47 | -0.18 | -1.13% | 0.45% | 3.6% |
| 60 | -0.53 | -0.26 | -1.32% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.13 | -0.10 | -0.11 | -0.13 | -0.11 | -0.10 | -0.11 | -0.10 | -0.12 | -0.10 | -0.13 | -0.10 | -0.10 | -0.09 | -0.11 | -0.13 | -0.16 | -0.10 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 0.31 | -0.37 | 0.19 | -0.95 | 0.27 | -0.26 |
| 2013 | -0.32 | -0.89 | -1.70 | -1.11 | -2.47 | -0.70 | -1.31 |
| 2014 | -0.32 | -0.60 | -1.31 | -0.93 | -2.12 | -0.39 | -0.95 |
| 2015 | -0.66 | -0.74 | -1.41 | -0.79 | -1.89 | -0.56 | -1.08 |
| 2016 | -0.32 | 3.09 | 2.36 | 2.49 | 1.32 | 3.09 | 2.51 |
| 2017 | 0.14 | 0.02 | -0.75 | 0.08 | -1.18 | -0.18 | -0.77 |
| 2018 | 0.23 | -0.76 | -1.43 | -0.75 | -1.83 | -0.93 | -1.46 |
| 2019 | 0.29 | 0.85 | 0.29 | 0.97 | 0.01 | 0.73 | 0.30 |
| 2020 | 0.64 | 1.57 | 1.23 | 1.72 | 1.22 | 1.50 | 1.21 |
| 2021 | -0.99 | 0.02 | -0.54 | -0.02 | -0.94 | -0.32 | -0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.44

- Top 1% of name-days: -95% of the gross P&L (14% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.06% against 1.00%).
- Against the market: long side 0.25% a year (Sharpe 0.26), short side 0.74% (Sharpe 0.33; positive = its names lagged the market); long share 25%. Raw: long 8.09%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.11% | 0.12 | 0.33 |
| mid | 55% | 0.55% | 0.56 | 0.34 |
| high | 34% | 0.34% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.062% | -6.2% | 2285 |
| APA@2004-01-02 | APA | 0.038% | 3.8% | 2496 |
| AMC@2013-12-18 | AMC | -0.038% | -3.8% | 1491 |
| VSTO@2015-02-10 | VSTO | 0.038% | 3.8% | 1491 |
| BCEI@2011-12-15 |  | 0.037% | 3.7% | 1590 |
| W@2014-10-02 | W | -0.036% | -3.6% | 1574 |
| TASR@2004-01-02 | AXON | -0.034% | -3.4% | 2266 |
| BE@2018-07-25 | BE | -0.032% | -3.2% | 547 |
| PCG@2004-01-02 | PCG | 0.031% | 3.1% | 2517 |
| CD@2004-01-02 | CAR | 0.029% | 2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00144 | 199.7% | -0.2875% | -2.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00150 | 134.8% | -0.2026% | -2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00115 | 151.2% | -0.1745% | -1.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00118 | 140.1% | -0.1650% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00053 | 295.4% | 0.1552% | 1.6% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | 0.00053 | 281.1% | 0.1489% | 1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00156 | 95.2% | -0.1484% | -1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00139 | 98.0% | -0.1363% | -1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00146 | 92.7% | -0.1358% | -1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00079 | 170.8% | 0.1357% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: -119% of the gross P&L (13% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.01% against 0.94%).
- Against the market: long side 0.08% a year (Sharpe 0.08), short side 0.85% (Sharpe 0.36; positive = its names lagged the market); long share 9%. Raw: long 7.92%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.01% | -0.02 | 0.33 |
| mid | 69% | 0.65% | 0.64 | 0.34 |
| high | 33% | 0.31% | 0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -5.9% | 2285 |
| BCEI@2011-12-15 |  | 0.037% | 3.9% | 1590 |
| VSTO@2015-02-10 | VSTO | 0.035% | 3.8% | 1491 |
| AMC@2013-12-18 | AMC | -0.035% | -3.7% | 1491 |
| TASR@2004-01-02 | AXON | -0.035% | -3.7% | 2266 |
| W@2014-10-02 | W | -0.034% | -3.6% | 1574 |
| CGNX@2004-01-02 | CGNX | -0.032% | -3.4% | 2517 |
| CD@2004-01-02 | CAR | 0.032% | 3.4% | 2517 |
| AAOI@2013-09-26 | AAOI | -0.031% | -3.3% | 1532 |
| MSTR@2004-01-02 | MSTR | -0.029% | -3.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00134 | 199.7% | -0.2685% | -2.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00103 | 193.5% | -0.1993% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00146 | 134.8% | -0.1972% | -2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00106 | 151.2% | -0.1599% | -1.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00107 | 140.1% | -0.1496% | -1.6% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | 0.00051 | 281.1% | 0.1436% | 1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00144 | 95.2% | -0.1368% | -1.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00147 | 92.7% | -0.1366% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1362% | 1.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00111 | 120.1% | -0.1332% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.07 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **2,256**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
