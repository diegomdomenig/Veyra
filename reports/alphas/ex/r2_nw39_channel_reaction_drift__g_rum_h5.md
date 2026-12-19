# r2_nw39_channel_reaction_drift__g_rum_h5

Post-hoc: single group RUM (+z, the continuation the ex single found, against the catalogue's -z) held on a shorter decay, H = 5 (the single peaked at h2).

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.36** |
| Sharpe, gross, unsmoothed | -0.54 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.45 / -0.44 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.30 / -0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 105% / 31% / 98% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.50 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -1.62 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 26.8% |
| cost-model cost a year | 19.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.58% / -0.11% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | -0.19 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.54 | -0.31 |
| residual Sharpe after momentum and reversal | 0.45 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | -0.24 |
| rank IC x 100 | 0.01 | -0.02 |
| IC t-stat | 0.12 | -0.36 |
| P&L t-stat, gross, unsmoothed | -1.50 | -0.95 |
| Sharpe, gross, best-net half-life | 0.36 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.49 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.36 | **0.45** | 0.01 | -0.29 | 0.01 |
| unsmoothed (h0) | -0.54 | -0.44 | -0.03 | -0.18 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | -0.05 | -0.01 | 0.01 | -0.06 | 0.00 | 0.10 | -0.03 | 0.04 | 0.00 | -0.03 | -0.01 | -0.04 | -0.01 | 0.02 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.54 | -5.26% | 2.24% | 17.7% |
| 2 | -0.01 | 0.36 | -0.06% | 3.37% | 26.8% |
| 5 | -0.09 | 0.19 | -0.70% | 2.04% | 16.2% |
| 10 | -0.13 | 0.12 | -0.81% | 1.33% | 10.5% |
| 20 | -0.34 | -0.12 | -1.84% | 0.94% | 7.5% |
| 40 | -0.35 | -0.13 | -1.54% | 0.71% | 5.6% |
| 60 | -0.40 | -0.19 | -1.62% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | 0.02 | -0.02 | 0.04 | 0.09 | 0.00 | -0.04 | 0.02 | -0.00 | -0.05 | 0.03 | -0.00 | -0.04 | 0.03 | 0.02 | -0.06 | -0.07 | -0.08 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.61 | 0.35 | n/a | n/a | 0.61 | 0.35 |
| 2013 | 0.20 | -0.46 | -0.84 | -0.27 | -0.88 | -0.46 | -0.84 |
| 2014 | -0.03 | 2.13 | 1.60 | -1.88 | -2.34 | 2.13 | 1.60 |
| 2015 | 0.08 | 0.33 | -0.24 | 0.87 | 0.38 | 0.33 | -0.24 |
| 2016 | 0.05 | 0.60 | 0.31 | -0.22 | -0.75 | 0.60 | 0.31 |
| 2017 | -0.09 | 0.76 | 0.29 | 0.42 | 0.08 | 0.76 | 0.29 |
| 2018 | 0.27 | 2.24 | 1.81 | -1.05 | -1.62 | 2.24 | 1.81 |
| 2019 | -0.17 | -1.73 | -2.17 | 0.83 | -0.10 | -1.73 | -2.17 |
| 2020 | -0.23 | -1.04 | -1.31 | -2.70 | -2.96 | -1.04 | -1.31 |
| 2021 | -0.23 | 0.74 | 0.47 | 0.12 | -0.15 | 0.74 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.36

- Top 1% of name-days: 105% of the gross P&L (31% of the absolute contributions); top 10 names: 98%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 2.63% against 3.49%).
- Against the market: long side 3.58% a year (Sharpe 0.45), short side -0.11% (Sharpe -0.01; positive = its names lagged the market); long share 103%. Raw: long 8.00%, short -4.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.47% | -0.20 | 0.04 |
| mid | 25% | 0.88% | 0.16 | 0.11 |
| high | 88% | 3.08% | 0.38 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 1.674% | 48.0% | 475 |
| BA@2004-01-02 | BA | -1.335% | -38.3% | 1547 |
| SNAP@2017-03-02 | SNAP | 1.053% | 30.2% | 346 |
| TWTR@2013-11-07 | TWTR | 0.785% | 22.5% | 1077 |
| PAY@2005-04-29 | PAY | 0.644% | 18.5% | 81 |
| WKHS@2016-01-07 | WKHS | 0.639% | 18.3% | 54 |
| MGNX@2013-10-10 | MGNX | -0.489% | -14.0% | 43 |
| NLSN@2011-01-26 | NLSN | -0.462% | -13.2% | 288 |
| PCS@2007-04-19 | TMUS | 0.461% | 13.2% | 349 |
| ALNY@2004-05-28 | ALNY | 0.453% | 13.0% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.15010 | 73.9% | 11.0856% | 31.8% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.14320 | 51.9% | 7.4275% | 21.3% |  |
| 2019-08-01 | FIVN@2014-04-04 | FIVN | -0.23204 | 16.6% | -3.8587% | -11.1% |  |
| 2020-03-25 | BA@2004-01-02 | BA | -0.14973 | 24.3% | -3.6411% | -10.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.05945 | -55.0% | 3.2700% | 9.4% |  |
| 2016-12-21 | INVN@2011-11-16 | INVN | 0.18264 | 17.6% | 3.2181% | 9.2% |  |
| 2020-03-24 | BA@2004-01-02 | BA | -0.13795 | 20.9% | -2.8812% | -8.3% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | -0.09451 | -30.5% | 2.8778% | 8.3% |  |
| 2019-06-04 | MGNX@2013-10-10 | MGNX | 0.17007 | -16.7% | -2.8451% | -8.2% |  |
| 2017-06-28 | SPNC@2004-01-02 | SPNC | -0.10489 | 26.2% | -2.7430% | -7.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.54

- Top 1% of name-days: 90% of the gross P&L (15% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe -0.51 (return a year -2.76% against -2.98%).
- Against the market: long side -2.03% a year (Sharpe -0.44), short side -0.95% (Sharpe -0.19; positive = its names lagged the market); long share 68%. Raw: long -0.36%, short -2.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | -0.54% | -0.36 | 0.01 |
| mid | 13% | -0.38% | -0.12 | 0.03 |
| high | 69% | -2.06% | -0.45 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.940% | -31.5% | 213 |
| BA@2004-01-02 | BA | -0.869% | 29.1% | 156 |
| NE@2004-01-02 | NE | -0.488% | 16.3% | 5 |
| VIA.B@2006-01-03 | VIAB | -0.477% | 16.0% | 12 |
| UAUA@2006-02-02 | UAL | -0.411% | 13.8% | 16 |
| CY@2004-01-02 | CY | -0.375% | 12.6% | 5 |
| GCP@2016-02-04 | GCP | 0.314% | -10.5% | 12 |
| CCL@2004-01-02 | CCL | -0.300% | 10.1% | 4 |
| TXT@2004-01-02 | TXT | -0.289% | 9.7% | 5 |
| LYV@2005-12-22 | LYV | -0.285% | 9.6% | 6 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-25 | BA@2004-01-02 | BA | -0.17903 | 24.3% | -4.3537% | 14.6% |  |
| 2020-03-24 | BA@2004-01-02 | BA | -0.19273 | 20.9% | -4.0255% | 13.5% |  |
| 2020-03-12 | UAUA@2006-02-02 | UAL | 0.15631 | -24.8% | -3.8840% | 13.0% |  |
| 2016-03-08 | NE@2004-01-02 | NE | 0.31321 | -11.9% | -3.7418% | 12.6% |  |
| 2020-03-10 | CY@2004-01-02 | CY | -0.07448 | 48.9% | -3.6411% | 12.2% |  |
| 2016-04-21 | VIA.B@2006-01-03 | VIAB | -0.23954 | 13.9% | -3.3194% | 11.1% |  |
| 2020-03-12 | DALw@2007-04-26 | DAL | -0.15631 | -21.0% | 3.2823% | -11.0% |  |
| 2016-03-17 | AVII@2004-01-02 | SRPT | 0.18496 | 17.0% | 3.1526% | -10.6% |  |
| 2018-12-26 | IMMU@2004-01-02 | IMMU | -0.20305 | 13.5% | -2.7477% | 9.2% |  |
| 2020-03-13 | NCLH@2013-01-18 | NCLH | -0.18101 | 15.0% | -2.7198% | 9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.19 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **77,548**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
