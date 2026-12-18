# r2_ps11_voltime_rev__dif

PS11 main only where the clocks differ (|av_5| > 0.5), neutral elsewhere: the sharp test.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.58 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.87 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 130% / 26% / -1% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0024 / -1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.02 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -2.03 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 17.0% |
| cost-model cost a year | 7.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 1.57% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.71 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.36 | 0.27 |
| residual Sharpe after momentum and reversal | 0.58 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.68 |
| rank IC x 100 | -0.07 | -0.05 |
| IC t-stat | -1.11 | -0.74 |
| P&L t-stat, gross, unsmoothed | 1.02 | 0.81 |
| Sharpe, gross, best-net half-life | 0.77 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.02 |
| best-net half-life | 10 | 10 |
| style R² | 0.42 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.88 | **0.58** | -0.12 | 0.59 | 0.47 |
| unsmoothed (h0) | 0.36 | -0.19 | -0.03 | 0.86 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.33 | 0.13 | -0.11 | 0.04 | 0.22 | -0.22 | -0.50 | -0.02 | -0.35 | 0.12 | 0.19 | 0.08 | 0.11 | -0.02 | 0.42 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.35 | 0.36 | -11.51% | 13.03% | 103.4% |
| 2 | -0.75 | 0.78 | -3.05% | 5.94% | 47.2% |
| 5 | -0.22 | 0.88 | -0.71% | 3.39% | 26.9% |
| 10 | -0.06 | 0.77 | -0.18% | 2.14% | 17.0% |
| 20 | -0.15 | 0.47 | -0.40% | 1.40% | 11.1% |
| 40 | -0.30 | 0.17 | -0.81% | 1.03% | 8.2% |
| 60 | -0.37 | 0.04 | -1.06% | 0.92% | 7.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.10 | -0.06 | -0.05 | -0.05 | -0.03 | -0.02 | -0.08 | -0.15 | -0.08 | 0.00 | 0.03 | -0.00 | -0.02 | 0.02 | 0.06 | 0.03 | 0.04 | 0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 1.81 | 0.19 | 1.67 | -2.37 | 1.48 | 0.36 |
| 2013 | -0.07 | -0.92 | -2.92 | -1.02 | -5.99 | -1.28 | -2.73 |
| 2014 | -0.08 | 1.29 | -0.26 | -0.70 | -4.62 | 1.05 | -0.11 |
| 2015 | -0.20 | -0.69 | -2.00 | -0.73 | -4.42 | -0.91 | -1.86 |
| 2016 | -0.20 | -0.61 | -1.95 | -0.84 | -4.34 | -0.42 | -1.40 |
| 2017 | -0.18 | 1.06 | -0.61 | -1.72 | -5.36 | 1.56 | 0.36 |
| 2018 | 0.28 | 1.54 | -0.07 | 2.26 | -1.48 | 1.00 | -0.17 |
| 2019 | -0.09 | 1.04 | -0.26 | 0.98 | -2.23 | 1.15 | 0.14 |
| 2020 | 0.20 | 1.91 | 1.33 | 1.58 | 0.20 | 1.75 | 1.28 |
| 2021 | -0.24 | 1.37 | 0.58 | 0.26 | -1.75 | 1.22 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.88

- Top 1% of name-days: 130% of the gross P&L (26% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.74% against 2.92%).
- Against the market: long side 1.03% a year (Sharpe 0.40), short side 1.89% (Sharpe 0.76; positive = its names lagged the market); long share 35%. Raw: long 8.89%, short -5.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.50% | 0.28 | 0.38 |
| mid | 39% | 1.15% | 0.71 | 0.35 |
| high | 43% | 1.27% | 0.84 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.077% | -2.6% | 838 |
| GME@2004-01-02 | GME | 0.076% | 2.6% | 2265 |
| DFNS@2020-03-23 | IRNT | -0.076% | -2.6% | 42 |
| DNJR@2018-03-20 | BTBT | 0.071% | 2.4% | 190 |
| NNBR@2004-02-06 | NNBR | -0.069% | -2.4% | 1145 |
| MOXC@2016-11-15 | MOXC | 0.067% | 2.3% | 85 |
| SGMS@2004-01-02 | SGMS | -0.064% | -2.2% | 2517 |
| MVIS@2004-01-02 | MVIS | -0.062% | -2.1% | 232 |
| RAD@2004-01-02 | RAD | 0.059% | 2.0% | 1455 |
| OCN@2004-01-02 | OCN | 0.057% | 2.0% | 1085 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00631 | 109.7% | 0.6925% | 2.4% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00878 | 78.6% | -0.6905% | -2.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00538 | 92.5% | 0.4971% | 1.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00437 | 112.4% | -0.4911% | -1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00400 | 121.7% | 0.4871% | 1.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00485 | 97.6% | 0.4735% | 1.6% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.01204 | -35.6% | 0.4292% | 1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00293 | 140.1% | 0.4106% | 1.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00541 | -75.9% | 0.4104% | 1.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00490 | 83.0% | 0.4069% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 91% of the gross P&L (13% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.63% against 1.77%).
- Against the market: long side 1.05% a year (Sharpe 0.29), short side 0.73% (Sharpe 0.19; positive = its names lagged the market); long share 59%. Raw: long 8.93%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.17% | -0.06 | 0.38 |
| mid | 42% | 0.74% | 0.28 | 0.36 |
| high | 68% | 1.20% | 0.55 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXFT@2013-06-26 |  | 0.220% | 12.4% | 233 |
| ZGNX@2010-11-23 | ZGNX | -0.154% | -8.7% | 353 |
| OSTK@2004-01-02 | OSTK | -0.144% | -8.1% | 780 |
| OMI@2004-01-02 | OMI | -0.122% | -6.9% | 274 |
| ITCI@2014-01-31 | ITCI | 0.114% | 6.4% | 359 |
| SGMS@2004-01-02 | SGMS | -0.102% | -5.8% | 545 |
| LEAP@2005-06-29 |  | -0.089% | -5.0% | 152 |
| BETR@2015-08-05 | BETR | -0.088% | -5.0% | 85 |
| BPA@2004-01-02 | ANIP | -0.087% | -4.9% | 231 |
| SRNE@2013-10-25 | SRNE | 0.086% | 4.8% | 289 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.02382 | 82.0% | 1.9524% | 11.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00704 | 172.2% | -1.2124% | -6.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00591 | 193.5% | 1.1442% | 6.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00840 | 112.4% | -0.9442% | -5.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00626 | 146.0% | 0.9144% | 5.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00979 | -84.5% | 0.8275% | 4.7% | yes |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.01628 | -50.2% | -0.8172% | -4.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00661 | 121.7% | 0.8041% | 4.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00797 | 99.8% | 0.7949% | 4.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00725 | 96.0% | -0.6953% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.00 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **8,472**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
