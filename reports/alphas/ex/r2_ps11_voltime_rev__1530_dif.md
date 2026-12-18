# r2_ps11_voltime_rev__1530_dif

__1530 only where the clocks differ (|av_5| > 0.5), neutral elsewhere.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.38 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.76 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 134% / 25% / -2% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.07 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -1.84 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 16.6% |
| cost-model cost a year | 7.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 1.48% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.55 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.11 | -0.07 |
| residual Sharpe after momentum and reversal | 0.38 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.52 |
| rank IC x 100 | 0.07 | 0.07 |
| IC t-stat | 1.07 | 1.09 |
| P&L t-stat, gross, unsmoothed | 0.33 | -0.25 |
| Sharpe, gross, best-net half-life | 0.75 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.51 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.77 | **0.38** | -0.11 | 0.66 | 0.54 |
| unsmoothed (h0) | 0.11 | -0.40 | -0.00 | 0.76 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | 0.11 | -0.10 | 0.05 | 0.22 | -0.21 | -0.60 | -0.02 | -0.34 | 0.12 | 0.19 | 0.08 | 0.12 | -0.02 | 0.51 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.48 | 0.11 | -12.67% | 12.96% | 102.9% |
| 2 | -0.86 | 0.58 | -3.65% | 5.83% | 46.3% |
| 5 | -0.27 | 0.77 | -0.93% | 3.32% | 26.3% |
| 10 | -0.05 | 0.75 | -0.16% | 2.09% | 16.6% |
| 20 | -0.08 | 0.52 | -0.22% | 1.37% | 10.9% |
| 40 | -0.20 | 0.26 | -0.53% | 1.00% | 7.9% |
| 60 | -0.28 | 0.12 | -0.80% | 0.89% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.10 | -0.08 | -0.07 | -0.04 | -0.01 | -0.05 | -0.03 | -0.11 | -0.12 | -0.11 | -0.01 | 0.01 | -0.03 | -0.02 | 0.02 | 0.08 | 0.05 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 1.31 | -0.24 | -0.21 | -4.25 | 1.18 | 0.08 |
| 2013 | -0.14 | -1.58 | -3.55 | -2.59 | -6.82 | -1.61 | -3.04 |
| 2014 | 0.17 | 1.10 | -0.43 | -0.30 | -4.05 | 1.05 | -0.10 |
| 2015 | -0.03 | -0.94 | -2.24 | -1.55 | -4.91 | -1.04 | -1.97 |
| 2016 | 0.03 | -0.07 | -1.39 | 1.07 | -1.95 | 0.02 | -0.95 |
| 2017 | -0.05 | 0.65 | -1.06 | -0.81 | -4.72 | 1.27 | 0.05 |
| 2018 | 0.47 | 1.83 | 0.29 | 1.88 | -1.59 | 1.23 | 0.08 |
| 2019 | 0.02 | 0.82 | -0.52 | -0.19 | -3.20 | 1.05 | 0.04 |
| 2020 | 0.36 | 1.84 | 1.32 | 1.09 | -0.27 | 1.82 | 1.41 |
| 2021 | 0.02 | 1.20 | 0.45 | 0.32 | -1.48 | 1.13 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.77

- Top 1% of name-days: 134% of the gross P&L (25% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.49% against 2.64%).
- Against the market: long side 0.95% a year (Sharpe 0.38), short side 1.70% (Sharpe 0.67; positive = its names lagged the market); long share 36%. Raw: long 8.81%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.44% | 0.25 | 0.37 |
| mid | 39% | 1.04% | 0.63 | 0.36 |
| high | 44% | 1.15% | 0.77 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.098% | -3.7% | 838 |
| DNJR@2018-03-20 | BTBT | 0.073% | 2.8% | 190 |
| DFNS@2020-03-23 | IRNT | -0.072% | -2.7% | 42 |
| SGMS@2004-01-02 | SGMS | -0.067% | -2.5% | 2517 |
| LJPC@2004-01-02 | LJPC | 0.065% | 2.5% | 652 |
| GME@2004-01-02 | GME | 0.065% | 2.5% | 2234 |
| NNBR@2004-02-06 | NNBR | -0.062% | -2.3% | 1146 |
| LEAP@2005-06-29 |  | -0.059% | -2.2% | 564 |
| HGSI@2004-01-02 |  | 0.056% | 2.1% | 170 |
| DPII@2004-01-02 | INFI | 0.054% | 2.1% | 962 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00498 | 121.7% | 0.6053% | 2.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00509 | 112.4% | -0.5718% | -2.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00569 | 97.6% | 0.5559% | 2.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00502 | 109.7% | 0.5502% | 2.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00589 | 92.5% | 0.5448% | 2.1% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00673 | 78.6% | -0.5293% | -2.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00467 | 96.0% | -0.4482% | -1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00428 | 95.2% | -0.4073% | -1.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00396 | 99.8% | 0.3955% | 1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00461 | -84.5% | 0.3898% | 1.5% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -73% of the gross P&L (13% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.46% against 0.54%).
- Against the market: long side -0.45% a year (Sharpe -0.12), short side 1.00% (Sharpe 0.25; positive = its names lagged the market); long share -83%. Raw: long 7.43%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -89% | -0.48% | -0.17 | 0.38 |
| mid | 157% | 0.85% | 0.31 | 0.36 |
| high | 32% | 0.18% | 0.08 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | -0.150% | -27.7% | 403 |
| CWEI@2004-01-02 |  | -0.137% | -25.4% | 383 |
| LXFT@2013-06-26 |  | 0.129% | 23.8% | 250 |
| GBX@2004-01-02 | GBX | -0.122% | -22.5% | 428 |
| RETA@2016-05-26 | RETA | -0.119% | -21.9% | 198 |
| PTCT@2013-06-20 | PTCT | 0.118% | 21.8% | 401 |
| ITCI@2014-01-31 | ITCI | 0.116% | 21.5% | 364 |
| AXK@2004-01-02 | AXDX | 0.110% | 20.4% | 297 |
| NVTL@2004-01-02 | INSG | -0.110% | -20.3% | 141 |
| ASPS@2009-08-10 | ASPS | -0.103% | -19.0% | 598 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.01543 | 82.0% | 1.2642% | 23.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00611 | 193.5% | 1.1825% | 21.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01468 | 73.9% | 1.0840% | 20.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00856 | 112.4% | -0.9619% | -17.8% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.01589 | -55.0% | -0.8738% | -16.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00713 | 121.7% | 0.8671% | 16.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00838 | 97.6% | 0.8180% | 15.1% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.01114 | 72.4% | -0.8061% | -14.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00810 | 92.8% | 0.7513% | 13.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00741 | 96.0% | -0.7110% | -13.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.15 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **7,142**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
