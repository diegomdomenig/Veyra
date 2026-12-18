# r2_xs19_ea_drift_short_response__disagree_small

As __disagree, small half only (market-cap rank > 1,000 at a+3).

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.53 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.68 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 23% / -16% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 3.09 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 2.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 1.53% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.69% / 0.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.63 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.23 | 0.12 |
| residual Sharpe after momentum and reversal | 0.53 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.63 |
| rank IC x 100 | 0.16 | 0.16 |
| IC t-stat | 3.09 | 2.82 |
| P&L t-stat, gross, unsmoothed | 0.68 | 0.35 |
| Sharpe, gross, best-net half-life | 0.70 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.70 | **0.53** | 0.40 | 0.06 | 0.30 |
| unsmoothed (h0) | 0.23 | 0.08 | 0.36 | 0.06 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | 0.18 | -0.00 | 0.00 | 0.08 | 0.50 | -0.08 | 0.35 | 0.04 | -0.34 | -0.31 | -0.18 | -0.22 | 0.44 | 0.43 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.23 | -2.34% | 3.31% | 26.3% |
| 2 | -0.29 | 0.11 | -1.59% | 1.96% | 15.5% |
| 5 | 0.03 | 0.38 | 0.11% | 1.26% | 10.0% |
| 10 | 0.32 | 0.62 | 1.15% | 0.84% | 6.7% |
| 20 | 0.44 | 0.70 | 1.49% | 0.61% | 4.8% |
| 40 | 0.46 | 0.68 | 1.47% | 0.48% | 3.8% |
| 60 | 0.48 | 0.70 | 1.53% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.14 | 0.19 | 0.23 | 0.18 | 0.15 | 0.13 | 0.13 | 0.10 | 0.12 | 0.11 | 0.09 | 0.08 | 0.09 | 0.08 | 0.09 | 0.10 | 0.11 | 0.10 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 1.07 | 0.77 | -0.89 | -1.79 | 0.60 | 0.34 |
| 2013 | 0.01 | -0.21 | -0.62 | -1.18 | -2.33 | -0.50 | -0.85 |
| 2014 | 0.03 | 2.10 | 1.72 | -0.29 | -1.24 | 2.77 | 2.47 |
| 2015 | 0.31 | 1.04 | 0.77 | 1.41 | 0.71 | 1.05 | 0.83 |
| 2016 | -0.04 | -1.29 | -1.53 | -1.85 | -2.58 | -1.18 | -1.38 |
| 2017 | 0.50 | 2.70 | 2.41 | 3.64 | 2.91 | 1.77 | 1.53 |
| 2018 | 0.26 | 1.71 | 1.36 | 0.64 | -0.08 | 2.29 | 2.02 |
| 2019 | 0.18 | -0.82 | -1.11 | 0.74 | 0.15 | -0.48 | -0.73 |
| 2020 | 0.07 | 0.68 | 0.51 | 0.13 | -0.39 | 0.83 | 0.68 |
| 2021 | 0.35 | 0.96 | 0.74 | -0.54 | -1.01 | 0.61 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.70

- Top 1% of name-days: 16% of the gross P&L (23% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 2.19% against 2.35%).
- Against the market: long side 1.77% a year (Sharpe 0.60), short side 0.56% (Sharpe 0.18; positive = its names lagged the market); long share 76%. Raw: long 9.64%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.60% | 0.73 | 0.59 |
| mid | 53% | 1.25% | 0.57 | 0.37 |
| high | -21% | -0.49% | -0.48 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.219% | -9.3% | 853 |
| CLVS@2011-11-16 | CLVS | -0.149% | -6.3% | 1472 |
| ESPR@2013-06-26 | ESPR | -0.120% | -5.1% | 1716 |
| NVAX@2004-01-02 | NVAX | -0.118% | -5.0% | 830 |
| DVAX@2004-02-19 | DVAX | 0.115% | 4.9% | 947 |
| SKUL@2011-07-20 | SKUL | -0.115% | -4.9% | 813 |
| PTCT@2013-06-20 | PTCT | 0.113% | 4.8% | 1675 |
| FLGT@2016-09-29 | FLGT | 0.112% | 4.8% | 416 |
| EXXI@2007-08-01 | EXXI | 0.102% | 4.3% | 270 |
| NMBL@2013-12-13 |  | -0.099% | -4.2% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00642 | 134.8% | -0.8653% | -3.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00963 | -84.5% | 0.8137% | 3.5% | yes |
| 2012-03-09 | QSFT@2004-01-02 | QSFT | 0.03072 | 24.1% | 0.7394% | 3.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00756 | -89.9% | 0.6796% | 2.9% | yes |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00969 | -69.4% | -0.6724% | -2.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00758 | 85.3% | 0.6471% | 2.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00647 | 92.7% | -0.5994% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00308 | 193.5% | 0.5967% | 2.5% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.01307 | 42.9% | -0.5609% | -2.4% |  |
| 2016-10-27 | CYH@2004-01-02 | CYH | -0.00997 | -49.7% | 0.4952% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: -35% of the gross P&L (22% of the absolute contributions); top 10 names: -77%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 1.15% against 1.21%).
- Against the market: long side 1.75% a year (Sharpe 0.38), short side -0.56% (Sharpe -0.11; positive = its names lagged the market); long share 147%. Raw: long 8.81%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 1.47% | 0.38 | 0.57 |
| mid | -23% | -0.28% | -0.08 | 0.35 |
| high | 2% | 0.02% | 0.01 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FIZ@2004-01-02 | FIZZ | -0.585% | -48.3% | 54 |
| GME@2004-01-02 | GME | -0.454% | -37.4% | 217 |
| FRED@2004-01-02 | FRED | 0.372% | 30.7% | 170 |
| HOME@2016-08-04 | HOME | 0.364% | 30.1% | 123 |
| NMBL@2013-12-13 | NMBL | -0.312% | -25.7% | 120 |
| CVM@2004-01-02 | CVM | -0.312% | -25.7% | 149 |
| JOYG@2004-01-02 | JOY | 0.253% | 20.9% | 114 |
| AXSM@2015-11-19 | AXSM | -0.251% | -20.8% | 90 |
| SGH@2017-05-24 | SGH | -0.224% | -18.5% | 159 |
| DBRN@2004-01-02 | ASNA | 0.214% | 17.7% | 146 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.05300 | 72.5% | -3.8444% | -31.8% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.08340 | 24.8% | -2.0693% | -17.1% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.03227 | 57.4% | -1.8519% | -15.3% |  |
| 2018-10-12 | SGH@2017-05-24 | SGH | 0.22561 | 8.2% | 1.8421% | 15.2% |  |
| 2021-01-25 | FIZ@2004-01-02 | FIZZ | -0.13918 | 13.2% | -1.8338% | -15.2% |  |
| 2018-10-19 | SGH@2017-05-24 | SGH | 0.31784 | -4.6% | -1.4779% | -12.2% |  |
| 2020-04-27 | FCBP@2004-01-02 | PACW | -0.12050 | 12.0% | -1.4483% | -12.0% |  |
| 2013-01-08 | CENTA@2007-02-06 | CENTA | 0.16533 | -8.6% | -1.4189% | -11.7% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.06190 | -22.8% | 1.4118% | 11.7% |  |
| 2021-01-28 | CVM@2004-01-02 | CVM | -0.05801 | -22.4% | 1.2995% | 10.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.16 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **35,730**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
