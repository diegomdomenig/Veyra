# r2_fl78_lockup_predrift__fo60

FL78 follow-on lock-up (adapted to members): -1 on the 10 sessions before X' = the offering's known date + 60 calendar days, for equity offerings (424B7 resale, 424B4, 424B5; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.42** |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.27 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.32 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 205% / 29% / 127% |
| rank IC (1 session ahead), mean | -0.0062 |
| IC information ratio, annualised | -0.87 |
| IC t-stat (Newey-West, 10 lags) | -2.79 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0127 / -1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | -2.38% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / -1.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.42 | -0.23 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.42 | -0.23 |
| residual Sharpe after momentum and reversal | -0.27 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | -0.32 | -0.20 |
| rank IC x 100 | -0.62 | -0.25 |
| IC t-stat | -2.79 | -1.47 |
| P&L t-stat, gross, unsmoothed | -1.27 | -0.72 |
| Sharpe, gross, best-net half-life | -0.42 | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.42 | **-0.27** | -0.32 | -0.03 | 0.15 |
| unsmoothed (h0) | -0.42 | -0.37 | -0.25 | 0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | -0.30 | 0.04 | 0.01 | -0.19 | -0.39 | 0.05 | -0.21 | 0.02 | 0.17 | 0.22 | 0.33 | 0.21 | -0.13 | 0.27 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.42 | -6.06% | 3.29% | 26.1% |
| 2 | -0.96 | -0.48 | -4.92% | 2.21% | 17.6% |
| 5 | -0.94 | -0.55 | -4.25% | 1.54% | 12.2% |
| 10 | -0.84 | -0.52 | -3.52% | 1.09% | 8.7% |
| 20 | -0.74 | -0.48 | -2.93% | 0.77% | 6.1% |
| 40 | -0.66 | -0.44 | -2.54% | 0.60% | 4.7% |
| 60 | -0.63 | -0.42 | -2.38% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.62 | -0.81 | -0.80 | -0.64 | -0.60 | -0.70 | -0.86 | -0.73 | -0.70 | -0.67 | -0.57 | -0.38 | -0.39 | -0.33 | -0.42 | -0.40 | -0.47 | -0.51 | -0.52 | -0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.20 | -0.36 | -0.55 | -0.73 | -1.32 | -0.36 | -0.55 |
| 2013 | -0.69 | -0.77 | -1.09 | 0.16 | -0.60 | -0.77 | -1.09 |
| 2014 | -1.59 | -1.09 | -1.34 | -1.87 | -2.54 | -1.09 | -1.34 |
| 2015 | -0.26 | -0.15 | -0.35 | 0.83 | 0.35 | -0.15 | -0.35 |
| 2016 | 0.33 | 1.20 | 0.95 | 1.51 | 0.91 | 1.20 | 0.95 |
| 2017 | 0.27 | -0.27 | -0.50 | -0.17 | -0.87 | -0.27 | -0.50 |
| 2018 | -0.80 | 0.89 | 0.65 | -0.92 | -1.56 | 0.89 | 0.65 |
| 2019 | -0.43 | -1.10 | -1.33 | -0.85 | -1.49 | -1.10 | -1.33 |
| 2020 | -0.28 | -2.12 | -2.29 | -2.01 | -2.51 | -2.12 | -2.29 |
| 2021 | -1.59 | 0.21 | 0.05 | -0.32 | -0.80 | 0.21 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.42

- Top 1% of name-days: 205% of the gross P&L (29% of the absolute contributions); top 10 names: 127%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -1.17% against -1.58%).
- Against the market: long side -0.34% a year (Sharpe -0.17), short side -1.23% (Sharpe -0.26; positive = its names lagged the market); long share 22%. Raw: long 7.52%, short -9.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -48% | 0.77% | 0.37 | 0.29 |
| mid | 66% | -1.05% | -0.42 | 0.37 |
| high | 82% | -1.30% | -0.62 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IDIX@2004-07-22 |  | -0.433% | 27.3% | 229 |
| NVAX@2004-01-02 | NVAX | -0.405% | 25.6% | 985 |
| CODX@2017-07-12 | CODX | -0.257% | 16.2% | 442 |
| BTAI@2018-03-08 | BTAI | -0.215% | 13.6% | 442 |
| GEB@2004-01-02 | INO | -0.181% | 11.5% | 1305 |
| BLUE@2013-06-19 | BLUE | -0.173% | 10.9% | 1868 |
| TSLA@2010-06-29 | TSLA | -0.160% | 10.1% | 2517 |
| FTSV@2018-06-28 |  | -0.154% | 9.7% | 62 |
| FANG@2012-10-12 | FANG | -0.152% | 9.6% | 2078 |
| WVE@2015-11-11 | WVE | 0.126% | -7.9% | 632 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | IDIX@2004-07-22 | IDIX | -0.06847 | 37.0% | -2.5349% | 16.0% |  |
| 2012-01-10 | IDIX@2004-07-22 | IDIX | -0.06846 | 24.2% | -1.6584% | 10.5% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.01996 | 61.9% | -1.2349% | 7.8% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.02483 | -41.2% | 1.0232% | -6.5% |  |
| 2014-03-26 | EXEL@2004-01-02 | EXEL | -0.02539 | -39.4% | 0.9992% | -6.3% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.01361 | 72.7% | -0.9889% | 6.3% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | -0.02473 | 37.5% | -0.9269% | 5.9% |  |
| 2012-01-13 | IDIX@2004-07-22 | IDIX | -0.06705 | 13.5% | -0.9021% | 5.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.01446 | 61.9% | -0.8950% | 5.7% |  |
| 2020-04-16 | CODX@2017-07-12 | CODX | -0.01983 | 43.7% | -0.8662% | 5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.42

- Top 1% of name-days: 217% of the gross P&L (53% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -2.42% against -2.52%).
- Against the market: long side -0.33% a year (Sharpe -0.11), short side -2.18% (Sharpe -0.32; positive = its names lagged the market); long share 13%. Raw: long 7.20%, short -9.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | -1.78% | -0.50 | 0.26 |
| mid | 61% | -1.53% | -0.36 | 0.37 |
| high | -31% | 0.79% | 0.21 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCTY@2012-12-13 |  | 0.400% | -15.8% | 748 |
| WPXw@2011-12-12 |  | 0.384% | -15.2% | 1953 |
| VNDA@2006-04-12 | VNDA | 0.366% | -14.5% | 2082 |
| CVM@2004-01-02 | CVM | -0.323% | 12.8% | 588 |
| PTCT@2013-06-20 | PTCT | -0.274% | 10.9% | 1814 |
| FTSV@2018-06-28 |  | -0.274% | 10.8% | 62 |
| JCP@2004-01-02 | JCP | 0.249% | -9.9% | 1369 |
| IDIX@2004-07-22 |  | -0.244% | 9.6% | 221 |
| TTPH@2013-03-20 | TTPH | -0.237% | 9.4% | 328 |
| ADXS@2013-10-17 | ADXS | 0.236% | -9.4% | 649 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-02-19 | VNDA@2006-04-12 | VNDA | -0.26155 | -13.7% | 3.5739% | -14.2% |  |
| 2016-02-10 | SCTY@2012-12-13 | SCTY | -0.09115 | -29.3% | 2.6704% | -10.6% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.04121 | 61.9% | -2.5512% | 10.1% |  |
| 2012-08-22 | ELLI@2011-04-15 | ELLI | -0.25805 | 8.6% | -2.2205% | 8.8% |  |
| 2015-02-23 | VNDA@2006-04-12 | VNDA | -0.26583 | -7.9% | 2.0932% | -8.3% |  |
| 2013-10-21 | JCP@2004-01-02 | JCP | -0.24069 | -8.3% | 1.9943% | -7.9% |  |
| 2015-11-04 | FBST@2004-01-02 | EFOI | -0.05238 | 37.0% | -1.9372% | 7.7% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | -0.03961 | -45.8% | 1.8158% | -7.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01191 | 134.8% | -1.6057% | 6.4% |  |
| 2014-09-29 | ATHL@2013-08-02 | ATHL | -0.06421 | 24.8% | -1.5926% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.58 | -0.61 | -0.64 |

## Trials

Trials in this window, every evaluation counted: **68,938**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
