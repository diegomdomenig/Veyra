# r2_nw39_channel_reaction_drift__g_mna

Single group MNA (m&a, m\u0026a): +z[k] of a FOC article in the group with |z[k]| >= 0.5, decayed over rows k+1 .. k+10 (variant a; the sign is the drift); sessions with fewer than 10 live names empty.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 27% / 42% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.79 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.79% / 1.42% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | -0.08 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.20 | -0.13 |
| residual Sharpe after momentum and reversal | 0.22 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | -0.08 |
| rank IC x 100 | -0.03 | -0.04 |
| IC t-stat | -0.79 | -1.06 |
| P&L t-stat, gross, unsmoothed | 0.65 | -0.42 |
| Sharpe, gross, best-net half-life | 0.24 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.54 |
| best-net half-life | 60 | 10 |
| style R² | 0.08 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.24 | **0.22** | 0.04 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.20 | 0.29 | -0.04 | -0.22 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.19 | -0.18 | 0.07 | 0.02 | -0.09 | 0.03 | -0.01 | -0.03 | 0.15 | -0.05 | -0.01 | 0.03 | 0.05 | -0.04 | 0.08 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.20 | -5.80% | 7.06% | 56.0% |
| 2 | -0.52 | 0.11 | -3.28% | 3.72% | 29.5% |
| 5 | -0.45 | 0.07 | -2.22% | 2.31% | 18.4% |
| 10 | -0.35 | 0.09 | -1.39% | 1.50% | 11.9% |
| 20 | -0.29 | 0.09 | -0.92% | 0.96% | 7.6% |
| 40 | -0.18 | 0.17 | -0.45% | 0.65% | 5.1% |
| 60 | -0.09 | 0.24 | -0.22% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.02 | 0.03 | -0.01 | 0.02 | 0.01 | -0.04 | -0.09 | -0.04 | -0.07 | -0.07 | -0.06 | -0.05 | -0.03 | -0.02 | -0.04 | -0.00 | -0.01 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.22 | -0.10 | 0.80 | -0.10 | 0.22 | -0.10 |
| 2013 | -0.21 | 0.96 | 0.64 | -0.40 | -1.53 | 0.96 | 0.64 |
| 2014 | -0.01 | 0.17 | -0.18 | 0.09 | -1.00 | 0.17 | -0.18 |
| 2015 | -0.07 | 1.56 | 1.20 | -0.64 | -1.66 | 1.56 | 1.20 |
| 2016 | 0.01 | -0.32 | -0.71 | 1.18 | 0.32 | -0.32 | -0.71 |
| 2017 | -0.14 | -1.79 | -2.19 | -0.58 | -1.58 | -1.79 | -2.19 |
| 2018 | -0.06 | -0.01 | -0.36 | -0.69 | -1.86 | -0.01 | -0.36 |
| 2019 | 0.02 | 0.24 | -0.12 | 0.15 | -0.80 | 0.24 | -0.12 |
| 2020 | -0.14 | -0.41 | -0.66 | 0.38 | -0.20 | -0.41 | -0.66 |
| 2021 | 0.16 | 1.51 | 1.20 | 1.30 | 0.25 | 1.51 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.24

- Top 1% of name-days: 102% of the gross P&L (27% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.52% against 0.57%).
- Against the market: long side -0.79% a year (Sharpe -0.34), short side 1.42% (Sharpe 0.61; positive = its names lagged the market); long share -124%. Raw: long 7.02%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 0.53% | 0.38 | 0.23 |
| mid | -90% | -0.52% | -0.31 | 0.33 |
| high | 97% | 0.56% | 0.40 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | -0.215% | -37.7% | 323 |
| RDNT@2007-02-14 | RDNT | 0.153% | 26.8% | 456 |
| FB@2012-05-18 | FB | -0.151% | -26.5% | 2162 |
| VET@2013-03-12 | VET | 0.121% | 21.2% | 21 |
| ARWR@2004-09-03 | ARWR | -0.117% | -20.5% | 480 |
| AAPL@2004-01-02 | AAPL | 0.097% | 17.0% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.095% | 16.6% | 1441 |
| RCII@2004-01-02 | RCII | 0.093% | 16.2% | 2517 |
| KNDI@2008-03-18 | KNDI | 0.086% | 15.0% | 842 |
| TWOU@2014-03-28 | TWOU | 0.081% | 14.2% | 1175 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | RDNT@2007-02-14 | RDNT | 0.03885 | 33.4% | 1.2971% | 22.7% |  |
| 2020-03-18 | RDNT@2007-02-14 | RDNT | 0.03514 | -32.8% | -1.1534% | -20.2% |  |
| 2020-03-26 | RDNT@2007-02-14 | RDNT | 0.04470 | 18.7% | 0.8370% | 14.7% |  |
| 2020-03-27 | RDNT@2007-02-14 | RDNT | 0.04267 | -19.2% | -0.8172% | -14.3% |  |
| 2020-03-16 | RDNT@2007-02-14 | RDNT | 0.02667 | -28.8% | -0.7668% | -13.4% |  |
| 2020-03-30 | RDNT@2007-02-14 | RDNT | 0.04109 | 16.8% | 0.6914% | 12.1% |  |
| 2016-02-04 | SPSC@2010-04-22 | SPSC | -0.03112 | -20.2% | 0.6301% | 11.0% |  |
| 2013-07-25 | FB@2012-05-18 | FB | -0.01936 | 29.6% | -0.5733% | -10.0% |  |
| 2020-04-01 | RDNT@2007-02-14 | RDNT | 0.03799 | -14.2% | -0.5385% | -9.4% |  |
| 2020-11-23 | ACTY@2004-02-05 | PEIX | -0.03124 | 15.1% | -0.4713% | -8.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: 166% of the gross P&L (15% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 1.40% against 1.50%).
- Against the market: long side -0.03% a year (Sharpe -0.01), short side 1.53% (Sharpe 0.26; positive = its names lagged the market); long share -2%. Raw: long 6.88%, short -5.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.44% | 0.10 | 0.20 |
| mid | 146% | 2.18% | 0.41 | 0.30 |
| high | -75% | -1.12% | -0.23 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACHC@2011-11-01 | ACHC | -0.451% | -30.1% | 70 |
| SSYS@2004-01-02 | SSYS | 0.421% | 28.1% | 87 |
| ADS@2004-01-02 | ADS | 0.390% | 26.0% | 40 |
| MCO@2004-01-02 | MCO | -0.386% | -25.8% | 172 |
| VA@2014-11-14 | VA | 0.374% | 25.0% | 10 |
| RCII@2004-01-02 | RCII | 0.369% | 24.7% | 145 |
| ZAGG@2009-11-10 | ZAGG | -0.340% | -22.7% | 67 |
| WIFI@2011-05-04 | WIFI | -0.330% | -22.1% | 30 |
| TDSC@2004-01-02 | DDD | -0.325% | -21.7% | 161 |
| ACHN@2006-10-26 | ACHN | 0.325% | 21.7% | 47 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-04 | VA@2014-11-14 | VA | 0.08699 | 41.7% | 3.6251% | 24.2% |  |
| 2012-04-23 | ACHN@2006-10-26 | ACHN | -0.18815 | -18.5% | 3.4881% | 23.3% |  |
| 2019-06-03 | CY@2004-01-02 | CY | 0.11605 | 23.8% | 2.7679% | 18.5% |  |
| 2020-03-09 | MCO@2004-01-02 | MCO | 0.22784 | -11.6% | -2.6389% | -17.7% |  |
| 2020-03-18 | RDNT@2007-02-14 | RDNT | 0.07940 | -32.8% | -2.6062% | -17.4% |  |
| 2020-03-26 | ACHC@2011-11-01 | ACHC | -0.07763 | 31.0% | -2.4037% | -16.1% |  |
| 2020-03-19 | RDNT@2007-02-14 | RDNT | 0.07131 | 33.4% | 2.3809% | 15.9% |  |
| 2020-04-06 | SSNC@2010-03-31 | SSNC | 0.19342 | 11.1% | 2.1455% | 14.4% |  |
| 2016-05-31 | CCE@2010-10-04 | CCE | 0.08593 | -24.7% | -2.1238% | -14.2% |  |
| 2020-11-05 | PING@2019-09-19 | PING | -0.12722 | -16.5% | 2.0945% | 14.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.02 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **75,854**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
