# r2_ps6_rev_ex_jump__jmp21

Heavy-volume jumps of the last 21 days carried with linear decay, + z (drift over weeks, as after news), neutral elsewhere.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.08** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.20 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.08 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -258% / 15% / 191% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.05% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | 0.12 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.02 | 0.12 |
| residual Sharpe after momentum and reversal | -0.20 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.03 |
| rank IC x 100 | -0.04 | -0.00 |
| IC t-stat | -0.52 | -0.05 |
| P&L t-stat, gross, unsmoothed | -0.06 | 0.37 |
| Sharpe, gross, best-net half-life | 0.08 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.08 | **-0.20** | 0.33 | -0.04 | 0.51 |
| unsmoothed (h0) | -0.02 | 0.27 | 0.13 | -0.38 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.19 | 0.12 | 0.02 | 0.00 | -0.09 | 0.66 | 0.03 | 0.19 | 0.23 | -0.26 | -0.28 | -0.22 | -0.23 | 0.14 | 0.53 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.02 | -3.30% | 2.98% | 23.6% |
| 2 | -1.06 | -0.33 | -3.21% | 1.96% | 15.5% |
| 5 | -1.14 | -0.49 | -2.94% | 1.43% | 11.3% |
| 10 | -1.08 | -0.51 | -2.42% | 1.01% | 8.1% |
| 20 | -0.78 | -0.32 | -1.62% | 0.71% | 5.6% |
| 40 | -0.42 | -0.05 | -0.87% | 0.52% | 4.1% |
| 60 | -0.26 | 0.08 | -0.55% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.04 | -0.03 | -0.07 | -0.03 | -0.06 | -0.04 | -0.03 | -0.02 | 0.02 | 0.01 | 0.00 | 0.01 | 0.01 | -0.01 | -0.01 | 0.00 | 0.02 | 0.03 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.52 | -0.54 | -0.95 | -1.83 | -3.13 | -0.54 | -0.95 |
| 2013 | 0.33 | 1.21 | 0.76 | 3.22 | 1.75 | 1.21 | 0.76 |
| 2014 | -0.06 | 0.21 | -0.16 | 0.72 | -0.27 | 0.21 | -0.16 |
| 2015 | 0.26 | 0.78 | 0.47 | 1.27 | 0.15 | 0.78 | 0.47 |
| 2016 | -0.11 | -1.32 | -1.69 | 0.47 | -0.62 | -1.32 | -1.69 |
| 2017 | 0.18 | 0.58 | 0.23 | 0.85 | -0.40 | 0.58 | 0.23 |
| 2018 | 0.07 | 1.22 | 0.87 | -0.37 | -1.56 | 1.22 | 0.87 |
| 2019 | -0.13 | -1.21 | -1.55 | -0.26 | -1.32 | -1.21 | -1.55 |
| 2020 | -0.33 | -1.05 | -1.34 | -0.57 | -1.13 | -1.05 | -1.34 |
| 2021 | -0.05 | 1.12 | 0.84 | -1.55 | -2.26 | 1.12 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.08

- Top 1% of name-days: -258% of the gross P&L (15% of the absolute contributions); top 10 names: 191%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.16% against 0.16%).
- Against the market: long side 0.14% a year (Sharpe 0.09), short side 0.05% (Sharpe 0.04; positive = its names lagged the market); long share 72%. Raw: long 7.98%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 186% | 0.29% | 0.33 | 0.34 |
| mid | 27% | 0.04% | 0.04 | 0.35 |
| high | -113% | -0.18% | -0.17 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.109% | 68.8% | 2235 |
| PBYI@2012-10-19 | PBYI | -0.068% | -43.0% | 1885 |
| IRTC@2016-10-20 | IRTC | 0.053% | 33.4% | 1038 |
| MSTR@2004-01-02 | MSTR | 0.050% | 31.5% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.049% | 31.1% | 1729 |
| FTCH@2018-09-21 | FTCH | 0.038% | 23.9% | 534 |
| CCw@2015-06-19 | CC | -0.037% | -23.3% | 1382 |
| NVDA@2004-01-02 | NVDA | 0.037% | 23.3% | 2517 |
| SOLR@2008-07-24 |  | 0.036% | 22.8% | 471 |
| ACAD@2004-05-27 | ACAD | 0.035% | 22.2% | 2211 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00230 | 295.4% | -0.6804% | -43.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00430 | 103.9% | 0.4468% | 28.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00156 | 170.8% | -0.2669% | -16.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00190 | 134.8% | 0.2559% | 16.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00166 | 119.6% | -0.1991% | -12.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00209 | -92.8% | 0.1940% | 12.3% | yes |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00284 | -60.0% | -0.1703% | -10.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00171 | 92.7% | 0.1587% | 10.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00229 | 67.9% | 0.1551% | 9.8% |  |
| 2018-11-06 | ASTM@2004-01-02 | VCEL | 0.00347 | 44.3% | 0.1536% | 9.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: -1404% of the gross P&L (15% of the absolute contributions); top 10 names: -207%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.46% against -0.07%).
- Against the market: long side -0.76% a year (Sharpe -0.24), short side 0.67% (Sharpe 0.25; positive = its names lagged the market); long share 858%. Raw: long 7.12%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -420% | 0.30% | 0.16 | 0.33 |
| mid | -409% | 0.29% | 0.14 | 0.35 |
| high | 930% | -0.66% | -0.36 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.187% | -263.9% | 673 |
| WVE@2015-11-11 | WVE | 0.155% | -219.4% | 168 |
| RETA@2016-05-26 | RETA | 0.144% | -202.6% | 208 |
| HRTX@2014-01-23 | HRTX | -0.112% | 157.8% | 344 |
| MNTA@2004-06-22 | MNTA | -0.110% | 155.2% | 514 |
| TLRY@2018-07-19 | TLRY | -0.110% | 155.0% | 230 |
| ARCT@2017-11-16 | ARCT | -0.103% | 145.9% | 73 |
| IMMU@2004-01-02 | IMMU | -0.102% | 144.3% | 275 |
| OSTK@2004-01-02 | OSTK | 0.099% | -139.7% | 563 |
| BLDP@2004-01-02 | BLDP | 0.099% | -139.4% | 108 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00937 | 134.8% | 1.2628% | -178.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.01086 | 92.7% | 1.0068% | -142.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00434 | 193.5% | 0.8405% | -118.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00770 | 99.8% | -0.7686% | 108.6% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01330 | 57.0% | 0.7578% | -107.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00774 | 96.0% | -0.7426% | 104.9% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.01101 | 65.4% | 0.7198% | -101.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00796 | -87.3% | 0.6955% | -98.3% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00347 | 172.2% | 0.5979% | -84.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00698 | 85.3% | 0.5957% | -84.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.00 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **9,200**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
