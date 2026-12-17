# r2_ps11_voltime_rev__1530_z5_dif

-Z_5 at 15:30 only where the clocks differ (|av_5| > 0.5) (control).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.39 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.80 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 99% / 26% / -11% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 14.7% |
| cost-model cost a year | 6.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 1.43% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.60 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.43 | 0.24 |
| residual Sharpe after momentum and reversal | 0.39 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.64 |
| rank IC x 100 | 0.14 | 0.15 |
| IC t-stat | 1.96 | 1.93 |
| P&L t-stat, gross, unsmoothed | 1.16 | 0.70 |
| Sharpe, gross, best-net half-life | 0.70 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.08 |
| best-net half-life | 10 | 10 |
| style R² | 0.48 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.74 | **0.39** | -0.13 | 0.71 | 0.53 |
| unsmoothed (h0) | 0.43 | -0.14 | -0.00 | 1.07 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.33 | 0.01 | -0.08 | 0.03 | 0.16 | -0.24 | -0.56 | -0.02 | -0.31 | 0.11 | 0.22 | 0.14 | 0.07 | -0.04 | 0.48 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.52 | 0.43 | -8.69% | 10.88% | 86.3% |
| 2 | -0.48 | 0.66 | -2.22% | 5.04% | 40.0% |
| 5 | -0.11 | 0.74 | -0.42% | 2.94% | 23.3% |
| 10 | 0.04 | 0.70 | 0.13% | 1.86% | 14.7% |
| 20 | -0.00 | 0.50 | -0.00% | 1.21% | 9.6% |
| 40 | -0.18 | 0.20 | -0.54% | 0.88% | 7.0% |
| 60 | -0.27 | 0.07 | -0.83% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.02 | 0.01 | -0.04 | 0.01 | 0.01 | -0.06 | -0.01 | 0.02 | -0.03 | -0.01 | 0.00 | 0.04 | -0.09 | -0.02 | 0.07 | 0.16 | 0.02 | -0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.86 | 0.52 | 0.89 | -2.47 | 1.64 | 0.70 |
| 2013 | 0.02 | -1.94 | -3.64 | -2.07 | -5.77 | -1.95 | -3.15 |
| 2014 | 0.25 | 0.77 | -0.49 | -0.01 | -2.95 | 0.56 | -0.40 |
| 2015 | 0.06 | -1.03 | -2.15 | -0.57 | -3.09 | -1.21 | -2.04 |
| 2016 | 0.11 | 0.47 | -0.65 | 1.51 | -1.05 | 0.65 | -0.19 |
| 2017 | 0.04 | 1.20 | -0.18 | -0.98 | -4.15 | 1.33 | 0.35 |
| 2018 | 0.49 | 1.27 | 0.00 | 2.88 | -0.06 | 0.60 | -0.32 |
| 2019 | -0.09 | 0.16 | -0.96 | -0.84 | -3.34 | 0.60 | -0.26 |
| 2020 | 0.22 | 1.59 | 1.18 | 1.03 | 0.02 | 1.64 | 1.30 |
| 2021 | 0.17 | 1.43 | 0.81 | 0.90 | -0.35 | 1.41 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.74

- Top 1% of name-days: 99% of the gross P&L (26% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.88% against 2.77%).
- Against the market: long side 1.08% a year (Sharpe 0.45), short side 1.68% (Sharpe 0.56; positive = its names lagged the market); long share 39%. Raw: long 8.92%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.76% | 0.43 | 0.37 |
| mid | 29% | 0.79% | 0.46 | 0.36 |
| high | 44% | 1.21% | 0.72 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.113% | -4.1% | 838 |
| EROS@2013-11-13 | EROS | -0.088% | -3.2% | 947 |
| GPRO@2014-06-26 | GPRO | 0.078% | 2.8% | 1189 |
| SGMS@2004-01-02 | SGMS | -0.076% | -2.7% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.067% | -2.4% | 1592 |
| LXFT@2013-06-26 |  | 0.064% | 2.3% | 1124 |
| AMC@2013-12-18 | AMC | -0.059% | -2.1% | 1410 |
| INHX@2004-06-04 |  | 0.058% | 2.1% | 38 |
| MRTX@2013-07-15 | MRTX | -0.055% | -2.0% | 1070 |
| SOLR@2008-07-24 |  | -0.055% | -2.0% | 485 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00672 | 95.2% | -0.6402% | -2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00314 | 193.5% | -0.6069% | -2.2% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00717 | 82.0% | 0.5874% | 2.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00409 | 140.1% | 0.5737% | 2.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00436 | 121.7% | 0.5300% | 1.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00464 | 112.4% | -0.5213% | -1.9% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00646 | 78.6% | -0.5078% | -1.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00663 | 74.6% | 0.4944% | 1.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00456 | 97.6% | 0.4454% | 1.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00722 | -60.0% | 0.4335% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: 4% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 2.54% against 2.44%).
- Against the market: long side 0.88% a year (Sharpe 0.24), short side 1.56% (Sharpe 0.35; positive = its names lagged the market); long share 36%. Raw: long 8.74%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.15% | 0.41 | 0.38 |
| mid | 35% | 0.85% | 0.29 | 0.36 |
| high | 18% | 0.44% | 0.18 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KRYS@2017-09-20 | KRYS | 0.154% | 6.3% | 99 |
| ITCI@2014-01-31 | ITCI | 0.144% | 5.9% | 364 |
| HTWR@2009-02-25 | HTWR | 0.121% | 5.0% | 235 |
| RAD@2004-01-02 | RAD | -0.119% | -4.9% | 382 |
| AER@2006-11-21 | AER | -0.111% | -4.6% | 391 |
| GME@2004-01-02 | GME | -0.108% | -4.4% | 444 |
| AXK@2004-01-02 | AXDX | 0.104% | 4.3% | 298 |
| EROS@2013-11-13 | EROS | -0.100% | -4.1% | 303 |
| SGMS@2004-01-02 | SGMS | -0.100% | -4.1% | 558 |
| OSTK@2004-01-02 | OSTK | -0.094% | -3.9% | 792 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00801 | 193.5% | 1.5492% | 6.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01045 | 121.7% | 1.2716% | 5.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01169 | 95.2% | -1.1131% | -4.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.01083 | 96.0% | -1.0389% | -4.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00922 | 112.4% | -1.0359% | -4.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.01202 | -84.5% | 1.0160% | 4.2% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00909 | 99.8% | 0.9070% | 3.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01112 | 67.9% | -0.7548% | -3.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00662 | 97.6% | 0.6467% | 2.7% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.01098 | 57.0% | -0.6258% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.11 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **3,950**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
