# r2_an78_sr_defended_drop__small

As main, ranks 1,001-2,000 only.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.20** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.10 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 26% / 102% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.05 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / -0.73% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.30 | -0.14 |
| residual Sharpe after momentum and reversal | 0.16 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.06 |
| rank IC x 100 | 0.00 | 0.04 |
| IC t-stat | 0.05 | 0.64 |
| P&L t-stat, gross, unsmoothed | -1.01 | -0.50 |
| Sharpe, gross, best-net half-life | 0.20 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.20 | **0.16** | 0.20 | -0.04 | 0.05 |
| unsmoothed (h0) | -0.30 | -0.30 | 0.10 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | 0.10 | -0.00 | -0.01 | 0.00 | 0.21 | 0.01 | 0.09 | 0.04 | -0.10 | -0.12 | -0.14 | -0.13 | 0.07 | 0.06 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | -0.30 | -6.54% | 3.72% | 29.5% |
| 2 | -0.44 | -0.19 | -4.51% | 2.37% | 18.8% |
| 5 | -0.31 | -0.10 | -2.74% | 1.68% | 13.4% |
| 10 | -0.32 | -0.12 | -2.27% | 1.15% | 9.1% |
| 20 | -0.28 | -0.10 | -1.62% | 0.79% | 6.2% |
| 40 | -0.07 | 0.11 | -0.31% | 0.58% | 4.6% |
| 60 | 0.02 | 0.20 | 0.09% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.03 | 0.03 | 0.01 | 0.01 | -0.02 | 0.01 | -0.01 | 0.01 | 0.01 | -0.02 | -0.02 | 0.02 | -0.05 | -0.06 | -0.03 | -0.02 | 0.11 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -1.31 | -1.52 | -0.80 | -1.35 | -1.31 | -1.52 |
| 2013 | 0.12 | 0.45 | 0.21 | -0.17 | -0.71 | 0.45 | 0.21 |
| 2014 | -0.13 | 2.32 | 2.12 | 0.14 | -0.36 | 2.32 | 2.12 |
| 2015 | 0.24 | 0.23 | 0.05 | 0.47 | 0.09 | 0.23 | 0.05 |
| 2016 | -0.04 | 0.33 | 0.17 | -0.50 | -0.97 | 0.33 | 0.17 |
| 2017 | -0.04 | 1.44 | 1.26 | -1.21 | -1.63 | 1.44 | 1.26 |
| 2018 | -0.15 | 0.68 | 0.51 | -1.07 | -1.43 | 0.68 | 0.51 |
| 2019 | 0.14 | -0.25 | -0.42 | 1.11 | 0.54 | -0.25 | -0.42 |
| 2020 | -0.22 | -0.64 | -0.81 | -0.16 | -0.47 | -0.64 | -0.81 |
| 2021 | 0.10 | -1.01 | -1.18 | -0.63 | -0.94 | -1.01 | -1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.20

- Top 1% of name-days: 98% of the gross P&L (26% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.39% against 0.85%).
- Against the market: long side 1.56% a year (Sharpe 0.37), short side -0.73% (Sharpe -0.18; positive = its names lagged the market); long share 187%. Raw: long 9.44%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 0.88% | 0.31 | 0.47 |
| mid | 111% | 0.95% | 0.32 | 0.45 |
| high | -115% | -0.98% | -0.58 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RLYP@2013-11-15 |  | 0.240% | 28.1% | 235 |
| FOSL@2004-01-02 | FOSL | 0.239% | 28.0% | 761 |
| SOLR@2008-07-24 |  | 0.230% | 26.9% | 170 |
| PTCT@2013-06-20 | PTCT | -0.220% | -25.8% | 1473 |
| HRIw@2016-06-20 | HRI | 0.209% | 24.5% | 929 |
| ETSY@2015-04-16 | ETSY | 0.187% | 21.9% | 1296 |
| EPZM@2013-05-31 | EPZM | -0.183% | -21.5% | 885 |
| ITCI@2014-01-31 | ITCI | 0.177% | 20.7% | 1174 |
| GLUU@2007-03-22 |  | -0.174% | -20.4% | 518 |
| DEPO@2004-01-02 | ASRT | 0.168% | 19.7% | 833 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.01099 | 193.5% | 2.1266% | 24.9% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.02751 | 67.6% | 1.8599% | 21.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.01476 | 114.4% | -1.6876% | -19.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.01667 | 87.7% | 1.4621% | 17.1% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.02774 | 49.0% | 1.3580% | 15.9% |  |
| 2019-08-02 | GLUU@2007-03-22 | GLUU | 0.03577 | -36.5% | -1.3053% | -15.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01343 | -92.8% | 1.2454% | 14.6% | yes |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.01509 | 78.6% | 1.1865% | 13.9% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.02168 | 52.5% | 1.1381% | 13.3% |  |
| 2021-11-05 | BIGC@2020-08-05 | BIGC | 0.03907 | 28.3% | 1.1044% | 12.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.30

- Top 1% of name-days: 97% of the gross P&L (14% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -2.72% against -2.65%).
- Against the market: long side 1.04% a year (Sharpe 0.14), short side -3.69% (Sharpe -0.47; positive = its names lagged the market); long share -39%. Raw: long 6.65%, short -9.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | -1.76% | -0.30 | 0.31 |
| mid | -5% | 0.13% | 0.02 | 0.31 |
| high | 39% | -1.03% | -0.26 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EB@2018-09-20 | EB | 0.698% | -26.3% | 38 |
| TGTX@2013-05-30 | TGTX | 0.569% | -21.5% | 125 |
| ZFGN@2014-06-19 | ZFGN | -0.560% | 21.1% | 23 |
| BBG@2004-12-10 | BBG | 0.422% | -15.9% | 96 |
| DNR@2004-01-02 | DNR | 0.380% | -14.3% | 15 |
| JOYG@2004-01-02 | JOY | 0.373% | -14.0% | 30 |
| CLVS@2011-11-16 | CLVS | -0.364% | 13.7% | 91 |
| LJPC@2004-01-02 | LJPC | -0.364% | 13.7% | 46 |
| TNGO@2011-07-27 | TNGO | -0.330% | 12.4% | 81 |
| ICPT@2012-10-11 | ICPT | 0.304% | -11.4% | 125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.11933 | -50.7% | -6.0519% | 22.8% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.10780 | -40.7% | 4.3840% | -16.5% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.08908 | -44.4% | 3.9592% | -14.9% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.10873 | 35.7% | -3.8825% | 14.6% |  |
| 2018-07-24 | NVRO@2014-11-06 | NVRO | -0.14102 | -26.3% | 3.7089% | -14.0% |  |
| 2015-10-22 | LRW@2004-01-02 | TBI | -0.14642 | 20.9% | -3.0581% | 11.5% |  |
| 2018-10-31 | CLVS@2011-11-16 | CLVS | 0.09984 | -30.0% | -2.9934% | 11.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.03288 | 87.0% | 2.8604% | -10.8% |  |
| 2015-01-23 | FXCM@2010-12-02 | FXCM | -0.10886 | -23.5% | 2.5635% | -9.7% |  |
| 2014-12-10 | OAS@2010-06-17 | OAS | 0.20009 | -12.0% | -2.4023% | 9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.03 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **94,047**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
