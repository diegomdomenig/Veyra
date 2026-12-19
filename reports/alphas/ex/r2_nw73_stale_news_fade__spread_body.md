# r2_nw73_stale_news_fade__spread_body

Post-hoc: as __spread on the body-text staleness (variant e).

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 20% / 47% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.29 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.29 |
| residual Sharpe after momentum and reversal | 0.36 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.42 |
| rank IC x 100 | 0.03 | 0.02 |
| IC t-stat | 0.64 | 0.38 |
| P&L t-stat, gross, unsmoothed | 0.71 | 0.94 |
| Sharpe, gross, best-net half-life | 0.31 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.36** | 0.08 | -0.06 | 0.06 |
| unsmoothed (h0) | 0.22 | 0.42 | -0.02 | -0.36 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.14 | -0.02 | 0.06 | -0.01 | -0.06 | 0.19 | 0.12 | 0.11 | 0.14 | -0.06 | -0.11 | -0.09 | -0.08 | 0.03 | 0.08 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.60 | 0.22 | -8.96% | 9.93% | 78.8% |
| 2 | -1.06 | 0.24 | -4.03% | 4.70% | 37.3% |
| 5 | -0.87 | 0.20 | -2.44% | 2.74% | 21.7% |
| 10 | -0.70 | 0.17 | -1.58% | 1.71% | 13.6% |
| 20 | -0.47 | 0.25 | -0.87% | 1.08% | 8.6% |
| 40 | -0.29 | 0.30 | -0.49% | 0.75% | 5.9% |
| 60 | -0.21 | 0.31 | -0.36% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.04 | 0.03 | -0.00 | 0.01 | 0.01 | 0.01 | 0.01 | -0.06 | -0.00 | 0.03 | -0.01 | -0.00 | 0.07 | 0.02 | -0.01 | 0.01 | -0.05 | -0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.36 | -0.90 | 1.01 | -1.43 | -0.36 | -0.90 |
| 2013 | -0.00 | 0.63 | 0.03 | -0.28 | -3.12 | 0.63 | 0.03 |
| 2014 | -0.09 | 0.06 | -0.69 | 1.50 | -1.23 | 0.06 | -0.69 |
| 2015 | 0.17 | 0.60 | 0.13 | 0.39 | -1.62 | 0.60 | 0.13 |
| 2016 | 0.01 | 0.73 | 0.08 | -0.29 | -2.26 | 0.73 | 0.08 |
| 2017 | 0.06 | 0.71 | 0.25 | 0.03 | -1.83 | 0.71 | 0.25 |
| 2018 | -0.14 | 0.63 | 0.15 | -1.31 | -3.14 | 0.63 | 0.15 |
| 2019 | -0.03 | 0.89 | 0.40 | -0.65 | -2.32 | 0.89 | 0.40 |
| 2020 | 0.15 | -0.79 | -1.26 | 0.41 | -0.82 | -0.79 | -1.26 |
| 2021 | -0.02 | 0.32 | -0.21 | 1.55 | 0.10 | 0.32 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -21% of the gross P&L (20% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.53% against 0.53%).
- Against the market: long side 0.24% a year (Sharpe 0.14), short side 0.31% (Sharpe 0.19; positive = its names lagged the market); long share 44%. Raw: long 8.09%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.22% | 0.23 | 0.22 |
| mid | 56% | 0.30% | 0.27 | 0.32 |
| high | 2% | 0.01% | 0.01 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.094% | -17.7% | 251 |
| MNK@2013-07-01 | MNK | 0.085% | 15.9% | 1294 |
| WFR@2004-01-02 | SUNE | 0.079% | 14.9% | 568 |
| PLUG@2004-01-02 | PLUG | 0.067% | 12.5% | 419 |
| UNXLD@2010-12-10 | UNXL | -0.065% | -12.2% | 423 |
| SNTS@2004-04-01 |  | 0.065% | 12.2% | 353 |
| SAGE@2014-07-18 | SAGE | 0.063% | 11.9% | 1581 |
| AMBA@2012-10-10 | AMBA | -0.060% | -11.3% | 2056 |
| AG@2010-12-15 | AG | 0.056% | 10.5% | 2245 |
| MAXR@2017-10-10 | MAXR | 0.055% | 10.3% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.03306 | -21.1% | -0.6960% | -13.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.01216 | 47.2% | -0.5732% | -10.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00669 | -81.2% | 0.5434% | 10.2% | yes |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | -0.02559 | -20.0% | 0.5117% | 9.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00500 | 95.9% | 0.4801% | 9.0% |  |
| 2021-01-05 | MARA@2014-07-28 | MARA | -0.01738 | 23.4% | -0.4072% | -7.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00563 | 71.9% | -0.4052% | -7.6% |  |
| 2020-03-18 | RDNT@2007-02-14 | RDNT | 0.01190 | -32.8% | -0.3907% | -7.3% |  |
| 2020-03-09 | NVAX@2004-01-02 | NVAX | -0.01968 | -19.7% | 0.3879% | 7.3% |  |
| 2020-03-19 | RDNT@2007-02-14 | RDNT | 0.01058 | 33.4% | 0.3534% | 6.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: 48% of the gross P&L (15% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.71% against 1.22%).
- Against the market: long side 1.01% a year (Sharpe 0.23), short side 0.20% (Sharpe 0.04; positive = its names lagged the market); long share 83%. Raw: long 8.82%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -54% | -0.66% | -0.21 | 0.17 |
| mid | -24% | -0.29% | -0.08 | 0.28 |
| high | 178% | 2.17% | 0.64 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | -0.365% | -29.9% | 37 |
| COTY@2013-06-13 | COTY | -0.284% | -23.3% | 156 |
| ITEK@2015-02-18 | RCKT | 0.269% | 22.1% | 27 |
| RJET@2004-05-27 | RJET | -0.250% | -20.4% | 59 |
| ALNY@2004-05-28 | ALNY | 0.219% | 18.0% | 296 |
| MNTA@2004-06-22 | MNTA | -0.212% | -17.3% | 135 |
| VIR@2019-10-11 | VIR | 0.210% | 17.2% | 30 |
| ISIS@2004-01-02 | IONS | 0.203% | 16.6% | 300 |
| HTI@2004-11-01 | HALO | 0.198% | 16.2% | 206 |
| TLRY@2018-07-19 | TLRY | -0.195% | -16.0% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.01947 | 171.6% | -3.3406% | -27.4% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.05101 | 52.9% | -2.6989% | -22.1% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.06300 | -38.4% | -2.4187% | -19.8% |  |
| 2019-02-08 | COTY@2013-06-13 | COTY | -0.07068 | 32.2% | -2.2727% | -18.6% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.02399 | 83.4% | 2.0002% | 16.4% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.02758 | 68.1% | 1.8769% | 15.4% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | 0.08997 | 18.7% | 1.6782% | 13.8% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | -0.02995 | 53.0% | -1.5870% | -13.0% |  |
| 2020-11-06 | GBT@2015-08-12 | GBT | -0.03984 | -36.7% | 1.4604% | 12.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01446 | 99.8% | -1.4433% | -11.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.10 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **84,247**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
