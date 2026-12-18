# r2_fc1_growth_accel_sur__ni_mcap

Net-income acceleration in dollars, SD4(NI) - SD4(NI)[1], over the previous close's market cap; held 60 sessions from the release (the old fund_accel).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.04 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -637% / 12% / -70% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.87 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / -0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.26 |
| residual Sharpe after momentum and reversal | 0.04 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.25 |
| rank IC x 100 | 0.19 | 0.23 |
| IC t-stat | 2.87 | 3.09 |
| P&L t-stat, gross, unsmoothed | 0.35 | 0.86 |
| Sharpe, gross, best-net half-life | -0.26 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 | -0.47 |
| best-net half-life | 40 | 20 |
| style R² | 0.19 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **0.04** | 0.06 | -0.00 | 0.05 |
| unsmoothed (h0) | 0.11 | 0.04 | 0.06 | -0.00 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | -0.05 | 0.02 | -0.01 | -0.10 | 0.32 | 0.09 | -0.05 | 0.17 | -0.11 | -0.13 | -0.11 | -0.00 | 0.11 | 0.19 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.11 | -1.10% | 0.99% | 7.8% |
| 2 | -0.88 | -0.11 | -1.12% | 0.73% | 5.8% |
| 5 | -0.84 | -0.15 | -1.09% | 0.64% | 5.1% |
| 10 | -0.77 | -0.16 | -1.03% | 0.57% | 4.5% |
| 20 | -0.77 | -0.22 | -1.08% | 0.53% | 4.2% |
| 40 | -0.75 | -0.26 | -1.13% | 0.49% | 3.9% |
| 60 | -0.78 | -0.34 | -1.27% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.13 | 0.11 | 0.12 | 0.09 | 0.11 | 0.11 | 0.11 | 0.12 | 0.13 | 0.14 | 0.13 | 0.12 | 0.09 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.52 | 0.40 | 1.52 | 0.40 | 0.88 | 0.36 |
| 2013 | 0.36 | 0.59 | -0.84 | 0.59 | -0.84 | -2.24 | -2.89 |
| 2014 | 0.16 | -0.10 | -1.37 | -0.10 | -1.37 | -0.41 | -1.02 |
| 2015 | 0.66 | 1.25 | 0.19 | 1.25 | 0.19 | 0.33 | -0.20 |
| 2016 | 0.23 | -0.63 | -1.69 | -0.63 | -1.69 | -0.13 | -0.68 |
| 2017 | 0.42 | 1.77 | 0.59 | 1.77 | 0.59 | 0.03 | -0.55 |
| 2018 | -0.06 | -1.01 | -2.27 | -1.01 | -2.27 | -1.92 | -2.50 |
| 2019 | -0.21 | -0.18 | -1.32 | -0.18 | -1.32 | -0.22 | -0.70 |
| 2020 | -0.28 | -1.62 | -2.23 | -1.62 | -2.23 | -0.93 | -1.26 |
| 2021 | 0.29 | 1.19 | 0.30 | 1.19 | 0.30 | 1.46 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: -637% of the gross P&L (12% of the absolute contributions); top 10 names: -70%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.09% against 0.14%).
- Against the market: long side 0.57% a year (Sharpe 0.48), short side -0.43% (Sharpe -0.33; positive = its names lagged the market); long share 421%. Raw: long 8.45%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 0.11% | 0.15 | 0.35 |
| mid | -182% | -0.25% | -0.35 | 0.33 |
| high | 202% | 0.28% | 0.44 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.052% | -37.6% | 1839 |
| PBYI@2012-10-19 | PBYI | -0.043% | -31.3% | 1782 |
| NVAX@2004-01-02 | NVAX | -0.037% | -27.2% | 882 |
| AMC@2013-12-18 | AMC | 0.034% | 25.1% | 1154 |
| MGNX@2013-10-10 | MGNX | 0.034% | 24.9% | 1568 |
| AXL@2004-01-02 | AXL | -0.034% | -24.6% | 1928 |
| UNFI@2004-01-02 | UNFI | 0.034% | 24.6% | 2338 |
| FOSL@2004-01-02 | FOSL | 0.034% | 24.5% | 1930 |
| ESPR@2013-06-26 | ESPR | -0.034% | -24.4% | 1602 |
| GME@2004-01-02 | GME | -0.033% | -23.9% | 1994 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00114 | 230.9% | 0.2623% | 19.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00086 | 281.1% | -0.2429% | -17.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00179 | 130.4% | 0.2332% | 17.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00116 | 199.7% | 0.2309% | 16.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00107 | 172.2% | 0.1846% | 13.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00057 | 295.4% | -0.1698% | -12.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00098 | 171.6% | 0.1673% | 12.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00115 | 130.0% | -0.1500% | -10.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00098 | 151.2% | -0.1475% | -10.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00151 | 95.2% | 0.1436% | 10.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.14 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **56,814**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
