# r2_fc12_expected_sue_next__ctrl_sue

Control: the latest EPS surprise sue (clipped +-3), plain drift, on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 15.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.05 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.16 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -211% / 15% / 54% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.00 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.04 | -0.08 |
| residual Sharpe after momentum and reversal | -0.05 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.00 |
| rank IC x 100 | 0.13 | 0.17 |
| IC t-stat | 2.31 | 2.74 |
| P&L t-stat, gross, unsmoothed | 0.15 | -0.27 |
| Sharpe, gross, best-net half-life | 0.17 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.18 | **-0.05** | 0.21 | 0.00 | 0.33 |
| unsmoothed (h0) | 0.04 | -0.17 | 0.21 | 0.28 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.17 | -0.02 | 0.04 | -0.03 | -0.02 | 0.51 | -0.01 | 0.20 | 0.17 | -0.19 | -0.24 | 0.05 | -0.12 | 0.30 | 0.39 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.04 | -3.98% | 4.00% | 31.8% |
| 2 | -0.68 | -0.11 | -3.15% | 2.39% | 18.9% |
| 5 | -0.58 | 0.07 | -1.52% | 1.46% | 11.6% |
| 10 | -0.47 | 0.14 | -0.87% | 0.87% | 6.9% |
| 20 | -0.31 | 0.18 | -0.52% | 0.57% | 4.5% |
| 40 | -0.24 | 0.16 | -0.41% | 0.44% | 3.5% |
| 60 | -0.20 | 0.17 | -0.35% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.10 | 0.06 | 0.06 | 0.07 | 0.09 | 0.06 | 0.07 | 0.07 | 0.07 | 0.11 | 0.14 | 0.11 | 0.11 | 0.12 | 0.15 | 0.17 | 0.17 | 0.14 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 1.96 | 1.49 | 0.07 | -0.98 | 1.35 | 0.97 |
| 2013 | 0.28 | 0.47 | -0.20 | -0.54 | -1.80 | 0.82 | 0.30 |
| 2014 | 0.14 | 0.32 | -0.43 | 0.51 | -0.58 | 0.77 | 0.16 |
| 2015 | 0.44 | 0.99 | 0.48 | -0.40 | -1.22 | 1.04 | 0.65 |
| 2016 | 0.02 | -1.31 | -1.80 | 0.84 | 0.03 | -1.56 | -1.92 |
| 2017 | 0.18 | -0.51 | -1.10 | 0.44 | -0.41 | -0.39 | -0.83 |
| 2018 | -0.08 | -0.39 | -0.98 | 0.15 | -0.59 | -0.18 | -0.60 |
| 2019 | -0.33 | -1.12 | -1.69 | -0.27 | -1.07 | -0.79 | -1.24 |
| 2020 | 0.10 | -0.08 | -0.40 | -0.39 | -0.82 | -0.33 | -0.59 |
| 2021 | 0.21 | 1.61 | 1.15 | 0.35 | -0.42 | 1.65 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.18

- Top 1% of name-days: -211% of the gross P&L (15% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.27% against 0.30%).
- Against the market: long side 0.16% a year (Sharpe 0.12), short side 0.15% (Sharpe 0.13; positive = its names lagged the market); long share 51%. Raw: long 8.02%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.14% | 0.16 | 0.29 |
| mid | 21% | 0.06% | 0.07 | 0.32 |
| high | 33% | 0.10% | 0.10 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NIHD@2004-01-02 | NIHD | 0.049% | 16.3% | 420 |
| JCP@2004-01-02 | JCP | 0.046% | 15.1% | 1385 |
| EHTH@2006-10-13 | EHTH | 0.042% | 14.0% | 1446 |
| AMZN@2004-01-02 | AMZN | -0.042% | -14.0% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.039% | -12.8% | 1847 |
| ADXS@2013-10-17 | ADXS | 0.037% | 12.3% | 653 |
| TASR@2004-01-02 | AXON | -0.037% | -12.3% | 2140 |
| TREE@2008-08-21 | TREE | 0.036% | 12.0% | 1732 |
| PLUG@2004-01-02 | PLUG | 0.036% | 11.9% | 420 |
| SPWRA@2008-09-30 | SPWR | 0.036% | 11.9% | 2205 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00183 | 124.5% | 0.2280% | 7.5% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00380 | 55.4% | 0.2103% | 7.0% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00222 | 84.4% | 0.1871% | 6.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00106 | 171.6% | -0.1814% | -6.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00187 | 95.9% | 0.1796% | 5.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00135 | 121.7% | -0.1637% | -5.4% |  |
| 2012-01-26 | NFLX@2004-01-02 | NFLX | 0.00708 | 22.1% | 0.1561% | 5.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00067 | 230.9% | 0.1541% | 5.1% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.00800 | 18.5% | -0.1484% | -4.9% |  |
| 2014-02-26 | ANIK@2004-01-02 | ANIK | 0.00435 | 33.2% | 0.1444% | 4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -191% of the gross P&L (29% of the absolute contributions); top 10 names: -214%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.24% against 0.24%).
- Against the market: long side -0.03% a year (Sharpe -0.01), short side 0.24% (Sharpe 0.06; positive = its names lagged the market); long share -15%. Raw: long 7.95%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 205% | 0.50% | 0.15 | 0.26 |
| mid | 55% | 0.13% | 0.04 | 0.28 |
| high | -159% | -0.39% | -0.13 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RH@2012-11-02 | RH | 0.472% | 194.2% | 456 |
| KBH@2004-01-02 | KBH | -0.408% | -167.8% | 334 |
| RAD@2004-01-02 | RAD | 0.331% | 136.1% | 241 |
| MOV@2004-01-02 | MOV | -0.328% | -134.9% | 490 |
| SFIX@2017-11-17 | SFIX | -0.321% | -131.9% | 114 |
| ADXS@2013-10-17 | ADXS | -0.315% | -129.7% | 150 |
| ANF@2004-01-02 | ANF | -0.282% | -116.0% | 623 |
| LEN@2004-01-02 | LEN | 0.277% | 114.0% | 338 |
| CIEN@2004-01-02 | CIEN | 0.269% | 110.8% | 582 |
| AIR@2004-01-02 | AIR | -0.215% | -88.5% | 468 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.04053 | 124.5% | 5.0450% | 207.8% |  |
| 2017-09-07 | RH@2012-11-02 | RH | 0.06406 | 44.8% | 2.8671% | 118.1% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.07169 | -27.5% | 1.9699% | 81.1% |  |
| 2018-12-13 | MW@2004-01-02 | TLRD | -0.05946 | -29.8% | 1.7743% | 73.1% |  |
| 2020-03-18 | GES@2004-01-02 | GES | 0.04176 | -38.1% | -1.5897% | -65.5% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | 0.04996 | 31.1% | 1.5533% | 64.0% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | -0.03896 | 37.8% | -1.4743% | -60.7% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.04530 | 31.6% | -1.4299% | -58.9% |  |
| 2016-06-16 | KFY@2004-01-02 | KFY | -0.07455 | -19.1% | 1.4251% | 58.7% |  |
| 2021-12-08 | SFIX@2017-11-17 | SFIX | 0.05953 | -23.9% | -1.4233% | -58.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.16 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **61,574**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
