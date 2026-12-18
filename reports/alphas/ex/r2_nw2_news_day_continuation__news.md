# r2_nw2_news_day_continuation__news

As main on any NEWS day (a non-LIST article), not earnings (variant b).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.87 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.20 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 156% / 30% / 115% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.45 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 5.9% |
| cost-model cost a year | 2.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 0.34% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.07 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | -0.08 |
| residual Sharpe after momentum and reversal | 0.87 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.03 |
| rank IC x 100 | -0.02 | -0.08 |
| IC t-stat | -0.30 | -1.31 |
| P&L t-stat, gross, unsmoothed | -0.36 | -0.27 |
| Sharpe, gross, best-net half-life | 0.14 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.17 | **0.87** | 0.05 | -0.54 | 0.44 |
| unsmoothed (h0) | -0.12 | 0.41 | 0.02 | -0.62 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.30 | -0.32 | 0.01 | 0.11 | -0.04 | -0.14 | 0.55 | 0.21 | 0.25 | 0.26 | -0.27 | -0.31 | -0.22 | -0.24 | 0.19 | 0.49 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.60 | -0.12 | -10.32% | 9.60% | 76.2% |
| 2 | -1.45 | 0.17 | -4.41% | 4.67% | 37.1% |
| 5 | -1.14 | 0.07 | -2.89% | 2.82% | 22.4% |
| 10 | -0.96 | -0.04 | -2.17% | 1.83% | 14.5% |
| 20 | -0.70 | -0.01 | -1.47% | 1.20% | 9.5% |
| 40 | -0.43 | 0.10 | -0.90% | 0.85% | 6.8% |
| 60 | -0.32 | 0.14 | -0.69% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.05 | 0.06 | 0.03 | 0.03 | 0.03 | 0.01 | -0.03 | 0.00 | -0.01 | -0.00 | 0.01 | 0.10 | 0.08 | 0.05 | 0.04 | -0.00 | 0.01 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.12 | -2.62 | -1.08 | -4.63 | 0.10 | -0.43 |
| 2013 | -0.01 | 0.31 | -2.39 | -0.01 | -4.09 | 0.78 | 0.16 |
| 2014 | -0.10 | 0.28 | -2.10 | 1.83 | -1.97 | -0.28 | -0.88 |
| 2015 | 0.11 | 0.51 | -1.39 | -0.47 | -3.15 | 1.54 | 1.08 |
| 2016 | -0.10 | -0.24 | -2.26 | -1.30 | -4.29 | -2.05 | -2.58 |
| 2017 | -0.03 | 1.22 | -0.92 | 1.03 | -1.98 | 2.30 | 1.75 |
| 2018 | 0.05 | 0.00 | -2.03 | 0.00 | -3.27 | 0.69 | 0.20 |
| 2019 | 0.05 | 0.55 | -1.22 | -0.02 | -2.73 | -0.27 | -0.79 |
| 2020 | -0.15 | -0.63 | -1.44 | -1.21 | -2.49 | -1.03 | -1.32 |
| 2021 | 0.04 | 0.81 | -0.56 | 1.24 | -0.96 | 0.83 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.17

- Top 1% of name-days: 156% of the gross P&L (30% of the absolute contributions); top 10 names: 115%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.56% against 0.51%).
- Against the market: long side 0.17% a year (Sharpe 0.08), short side 0.36% (Sharpe 0.16; positive = its names lagged the market); long share 31%. Raw: long 8.03%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | 0.53% | 0.40 | 0.20 |
| mid | 86% | 0.44% | 0.27 | 0.30 |
| high | -91% | -0.46% | -0.26 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.119% | 23.2% | 822 |
| FB@2012-05-18 | FB | -0.083% | -16.2% | 2162 |
| MDCO@2004-01-02 |  | 0.072% | 14.2% | 2034 |
| PLUG@2004-01-02 | PLUG | 0.071% | 13.9% | 442 |
| AMC@2013-12-18 | AMC | 0.070% | 13.7% | 1485 |
| WFR@2004-01-02 | SUNE | 0.070% | 13.6% | 650 |
| CLVS@2011-11-16 | CLVS | 0.068% | 13.3% | 1852 |
| IPOA@2017-09-29 | SPCE | 0.067% | 13.1% | 545 |
| NKTR@2004-01-02 | NKTR | 0.067% | 13.1% | 2517 |
| HTI@2004-11-01 | HALO | 0.065% | 12.8% | 2495 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00750 | 95.2% | 0.7145% | 14.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00549 | 96.0% | -0.5265% | -10.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00258 | 171.6% | -0.4425% | -8.7% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.01146 | 37.5% | -0.4302% | -8.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00346 | 121.7% | 0.4207% | 8.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00561 | 71.9% | -0.4039% | -7.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00476 | -84.5% | -0.4021% | -7.9% | yes |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00699 | 57.0% | 0.3983% | 7.8% |  |
| 2015-12-01 | TERP@2014-07-18 | TERP | -0.01219 | 32.6% | -0.3976% | -7.8% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | -0.00624 | 63.2% | -0.3948% | -7.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: -7% of the gross P&L (15% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.16% against -0.46%).
- Against the market: long side -0.22% a year (Sharpe -0.08), short side -0.22% (Sharpe -0.07; positive = its names lagged the market); long share 50%. Raw: long 7.63%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | -0.24% | -0.13 | 0.19 |
| mid | -66% | 0.31% | 0.14 | 0.29 |
| high | 114% | -0.53% | -0.22 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.152% | -32.9% | 85 |
| AIMT@2015-08-06 | AIMT | -0.136% | 29.2% | 152 |
| AMC@2013-12-18 | AMC | 0.132% | -28.5% | 451 |
| SQ@2015-11-19 | SQ | 0.129% | -27.7% | 680 |
| FB@2012-05-18 | FB | -0.127% | 27.3% | 1917 |
| TLRY@2018-07-19 | TLRY | -0.122% | 26.2% | 194 |
| VRX@2004-01-02 | BHC | -0.120% | 26.0% | 1246 |
| INSY@2013-05-02 | INSY | 0.114% | -24.5% | 337 |
| TWTR@2013-11-07 | TWTR | 0.113% | -24.4% | 1312 |
| GBT@2015-08-12 | GBT | -0.103% | 22.2% | 323 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00794 | 171.6% | -1.3631% | 29.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.01076 | 95.2% | 1.0244% | -22.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01293 | 77.5% | -1.0027% | 21.7% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.01886 | 52.9% | -0.9978% | 21.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00922 | 73.9% | -0.6811% | 14.7% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.01763 | -38.4% | -0.6769% | 14.6% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.01283 | -50.7% | -0.6506% | 14.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01102 | 57.0% | 0.6279% | -13.6% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | 0.03320 | 18.7% | 0.6193% | -13.4% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.01086 | 57.0% | -0.6190% | 13.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.13 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **23,592**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
