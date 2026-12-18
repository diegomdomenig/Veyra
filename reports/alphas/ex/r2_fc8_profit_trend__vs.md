# r2_fc8_profit_trend__vs

The main slope sized by inverse volatility.

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.57 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / -0.57% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.13 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.35 | 0.10 |
| residual Sharpe after momentum and reversal | 0.36 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.14 |
| rank IC x 100 | 0.34 | 0.37 |
| IC t-stat | 3.57 | 3.60 |
| P&L t-stat, gross, unsmoothed | 1.01 | 0.31 |
| Sharpe, gross, best-net half-life | 0.43 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | -0.22 |
| best-net half-life | 60 | 10 |
| style R² | 0.08 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.36** | 0.06 | 0.00 | 0.03 |
| unsmoothed (h0) | 0.35 | 0.26 | 0.11 | -0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | -0.00 | 0.01 | 0.01 | -0.02 | 0.19 | -0.00 | 0.10 | -0.00 | 0.03 | -0.04 | 0.02 | -0.02 | 0.15 | 0.08 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.35 | -0.18% | 0.44% | 3.5% |
| 2 | -0.08 | 0.35 | -0.12% | 0.39% | 3.1% |
| 5 | -0.05 | 0.37 | -0.08% | 0.37% | 3.0% |
| 10 | -0.04 | 0.37 | -0.06% | 0.36% | 2.9% |
| 20 | -0.03 | 0.37 | -0.05% | 0.35% | 2.8% |
| 40 | -0.01 | 0.40 | -0.01% | 0.34% | 2.7% |
| 60 | 0.02 | 0.43 | 0.03% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.34 | 0.33 | 0.33 | 0.33 | 0.32 | 0.33 | 0.32 | 0.32 | 0.31 | 0.31 | 0.30 | 0.31 | 0.29 | 0.30 | 0.29 | 0.30 | 0.30 | 0.30 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.00 | 0.97 | 0.59 | 1.44 | 0.99 | 0.97 | 0.59 |
| 2013 | 0.23 | 0.24 | -0.26 | 0.28 | -0.31 | 0.24 | -0.26 |
| 2014 | 0.86 | 2.79 | 2.25 | 2.37 | 1.75 | 2.79 | 2.25 |
| 2015 | 0.68 | 1.01 | 0.53 | 0.71 | 0.14 | 1.01 | 0.53 |
| 2016 | 0.17 | -0.96 | -1.34 | -1.00 | -1.43 | -0.96 | -1.34 |
| 2017 | 0.76 | 0.68 | 0.27 | 1.16 | 0.71 | 0.68 | 0.27 |
| 2018 | 0.03 | 0.31 | -0.10 | 0.11 | -0.38 | 0.31 | -0.10 |
| 2019 | -0.27 | 0.65 | 0.17 | -0.33 | -0.89 | 0.65 | 0.17 |
| 2020 | -0.69 | -1.64 | -1.99 | -2.57 | -2.97 | -1.64 | -1.99 |
| 2021 | 0.67 | 1.60 | 1.26 | 2.32 | 1.93 | 1.60 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: 9% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.61% against 0.63%).
- Against the market: long side 1.19% a year (Sharpe 0.65), short side -0.57% (Sharpe -0.31; positive = its names lagged the market); long share 192%. Raw: long 9.06%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.05% | 0.07 | 0.29 |
| mid | 70% | 0.44% | 0.54 | 0.31 |
| high | 22% | 0.14% | 0.18 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MASI@2007-08-08 | MASI | -0.048% | -7.7% | 2368 |
| HZNP@2011-07-28 | HZNP | 0.043% | 6.8% | 1993 |
| MELI@2007-08-10 | MELI | -0.042% | -6.8% | 2367 |
| GPAC@2015-10-29 | PRPL | 0.042% | 6.7% | 442 |
| CRM@2004-06-23 | CRM | -0.041% | -6.5% | 2517 |
| SHW@2004-01-02 | SHW | -0.040% | -6.5% | 2517 |
| SNAP@2017-03-02 | SNAP | 0.040% | 6.4% | 731 |
| FLGT@2016-09-29 | FLGT | 0.039% | 6.3% | 442 |
| MXB@2007-11-15 | MSCI | 0.039% | 6.3% | 2225 |
| AAPL@2004-01-02 | AAPL | 0.039% | 6.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00150 | 130.0% | 0.1951% | 3.1% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00571 | -32.8% | 0.1869% | 3.0% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00885 | 18.8% | -0.1662% | -2.7% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00519 | -27.6% | -0.1429% | -2.3% |  |
| 2012-01-31 | RSH@2004-01-02 | RSH | 0.00448 | -29.8% | -0.1334% | -2.1% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.00666 | -19.7% | 0.1314% | 2.1% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00211 | 61.9% | -0.1306% | -2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1281% | -2.0% |  |
| 2012-07-26 | PWN@2004-01-02 | CSH | -0.00674 | -18.7% | 0.1260% | 2.0% |  |
| 2012-01-11 | URBN@2004-01-02 | URBN | -0.00676 | -18.6% | 0.1260% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -63% of the gross P&L (11% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.51% against 0.51%).
- Against the market: long side 1.11% a year (Sharpe 0.59), short side -0.61% (Sharpe -0.35; positive = its names lagged the market); long share 224%. Raw: long 8.99%, short -8.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.02% | 0.03 | 0.29 |
| mid | 59% | 0.30% | 0.39 | 0.31 |
| high | 37% | 0.19% | 0.24 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HZNP@2011-07-28 | HZNP | 0.043% | 8.4% | 1993 |
| NVCR@2015-10-02 | NVCR | 0.041% | 8.0% | 1051 |
| GPS@2004-01-02 | GPS | -0.040% | -7.7% | 2517 |
| SHW@2004-01-02 | SHW | -0.038% | -7.4% | 2517 |
| LE@2014-04-07 | LE | 0.037% | 7.2% | 1653 |
| GPAC@2015-10-29 | PRPL | 0.037% | 7.2% | 442 |
| INTU@2004-01-02 | INTU | 0.036% | 7.1% | 2505 |
| AAPL@2004-01-02 | AAPL | 0.036% | 7.1% | 2517 |
| MASI@2007-08-08 | MASI | -0.036% | -7.0% | 2368 |
| YELP@2012-03-02 | YELP | 0.035% | 6.9% | 1973 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00136 | 130.0% | 0.1764% | 3.4% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00938 | 18.8% | -0.1762% | -3.4% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00527 | -32.8% | 0.1727% | 3.4% |  |
| 2012-01-11 | URBN@2004-01-02 | URBN | -0.00756 | -18.6% | 0.1409% | 2.7% |  |
| 2012-07-24 | DV@2004-01-02 | DV | -0.00567 | -24.5% | 0.1391% | 2.7% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.00682 | -19.7% | 0.1344% | 2.6% |  |
| 2012-02-02 | OTEX@2004-01-02 | OTEX | 0.00879 | 14.7% | 0.1291% | 2.5% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00465 | -27.6% | -0.1282% | -2.5% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00194 | 61.9% | -0.1201% | -2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00078 | 151.2% | -0.1173% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.51 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **49,674**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
