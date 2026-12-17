# r2_ps11_voltime_rev__1530_z5_lo

-Z_5 at 15:30 only after light volume (av_5 < -0.5: the volume clock is longer) (control).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.70 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.94 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 112% / 58% / 27% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.69 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 2.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.99 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -2.55 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 16.8% |
| cost-model cost a year | 13.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.55% / 0.91% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.93 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.89 | 0.71 |
| residual Sharpe after momentum and reversal | 0.70 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.84 |
| rank IC x 100 | 0.08 | 0.05 |
| IC t-stat | 1.69 | 1.02 |
| P&L t-stat, gross, unsmoothed | 2.99 | 2.28 |
| Sharpe, gross, best-net half-life | 0.86 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.37 |
| best-net half-life | 10 | 10 |
| style R² | 0.19 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.97 | **0.70** | -0.01 | 0.80 | 0.24 |
| unsmoothed (h0) | 0.89 | 0.65 | 0.03 | 0.81 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.21 | 0.14 | -0.10 | 0.04 | 0.11 | -0.06 | -0.40 | -0.03 | -0.11 | 0.05 | 0.08 | -0.01 | 0.03 | -0.02 | 0.19 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 0.89 | -9.00% | 15.93% | 126.4% |
| 2 | -0.09 | 0.97 | -0.57% | 6.32% | 50.2% |
| 5 | 0.22 | 0.97 | 1.07% | 3.44% | 27.3% |
| 10 | 0.27 | 0.86 | 1.08% | 2.12% | 16.8% |
| 20 | 0.11 | 0.58 | 0.36% | 1.36% | 10.8% |
| 40 | -0.11 | 0.30 | -0.32% | 0.99% | 7.8% |
| 60 | -0.19 | 0.18 | -0.58% | 0.88% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.02 | -0.09 | -0.09 | -0.03 | -0.03 | -0.09 | -0.06 | -0.07 | -0.06 | -0.07 | -0.07 | -0.05 | -0.04 | -0.04 | -0.07 | -0.02 | 0.01 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | 0.08 | -1.12 | -0.38 | -2.71 | -0.03 | -0.80 |
| 2013 | 0.16 | 0.29 | -1.80 | 0.66 | -3.30 | -1.54 | -2.57 |
| 2014 | 0.05 | 1.20 | -0.12 | 0.11 | -2.38 | 2.05 | 1.35 |
| 2015 | 0.23 | 0.67 | -0.59 | 0.30 | -1.89 | -0.31 | -0.98 |
| 2016 | 0.19 | 1.13 | 0.26 | 1.33 | -0.47 | 1.26 | 0.70 |
| 2017 | 0.33 | 1.11 | -0.52 | 2.50 | -0.24 | 0.38 | -0.44 |
| 2018 | 0.08 | 0.65 | -0.71 | 0.79 | -1.63 | 0.91 | 0.24 |
| 2019 | -0.09 | 0.41 | -0.61 | 0.60 | -1.34 | 1.34 | 0.73 |
| 2020 | 0.09 | 2.20 | 1.53 | 1.95 | 0.72 | 1.81 | 1.43 |
| 2021 | 0.07 | 1.19 | 0.31 | 0.68 | -1.07 | 1.11 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.97

- Top 1% of name-days: 112% of the gross P&L (58% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 5.13% against 6.00%).
- Against the market: long side 5.63% a year (Sharpe 0.90), short side 0.39% (Sharpe 0.08; positive = its names lagged the market); long share 94%. Raw: long 13.47%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.96% | 0.47 | 0.43 |
| mid | 46% | 2.74% | 0.76 | 0.36 |
| high | 22% | 1.30% | 0.46 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXFT@2013-06-26 |  | 0.407% | 6.8% | 1124 |
| HGSI@2004-01-02 |  | 0.350% | 5.8% | 170 |
| DFNS@2020-03-23 | IRNT | -0.281% | -4.7% | 36 |
| PTCT@2013-06-20 | PTCT | 0.260% | 4.3% | 1790 |
| PVTL@2018-04-20 |  | 0.259% | 4.3% | 167 |
| INSY@2013-05-02 | INSY | 0.221% | 3.7% | 1158 |
| LAKE@2004-01-02 | LAKE | -0.216% | -3.6% | 432 |
| BCEI@2011-12-15 |  | 0.215% | 3.6% | 1503 |
| HTWR@2009-02-25 |  | 0.208% | 3.5% | 1175 |
| PVAC@2016-12-28 | PVAC | 0.196% | 3.3% | 419 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.04972 | 82.0% | 4.0749% | 6.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.03777 | 97.6% | 3.6873% | 6.2% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.03995 | 78.6% | -3.1417% | -5.2% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.03439 | 68.7% | 2.3615% | 3.9% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | 0.04938 | 43.2% | 2.1322% | 3.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.01448 | 146.0% | 2.1147% | 3.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.02035 | 92.8% | 1.8874% | 3.1% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | 0.02200 | 55.9% | 1.2291% | 2.1% |  |
| 2021-12-16 | DFNS@2020-03-23 | IRNT | 0.03884 | -31.5% | -1.2225% | -2.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01601 | 67.6% | 1.0822% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.89

- Top 1% of name-days: 46% of the gross P&L (13% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 5.86% against 7.17%).
- Against the market: long side 7.43% a year (Sharpe 0.94), short side -0.25% (Sharpe -0.04; positive = its names lagged the market); long share 104%. Raw: long 15.04%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 3.71% | 0.66 | 0.42 |
| mid | 30% | 2.18% | 0.43 | 0.36 |
| high | 18% | 1.29% | 0.35 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXFT@2013-06-26 | LXFT | 0.529% | 7.4% | 76 |
| PTCT@2013-06-20 | PTCT | 0.420% | 5.9% | 103 |
| HTWR@2009-02-25 | HTWR | 0.399% | 5.6% | 70 |
| SSW@2005-08-09 | ATCO | 0.337% | 4.7% | 132 |
| PVAC@2016-12-28 | PVAC | 0.325% | 4.5% | 56 |
| TRUE@2014-05-16 | TRUE | -0.321% | -4.5% | 101 |
| PVTL@2018-04-20 |  | 0.301% | 4.2% | 43 |
| HGSI@2004-01-02 | HGSI | 0.300% | 4.2% | 16 |
| SGMO@2004-01-02 | SGMO | 0.278% | 3.9% | 103 |
| CLSK@2020-01-24 | CLSK | 0.267% | 3.7% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.06108 | 82.0% | 5.0060% | 7.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.02448 | 146.0% | 3.5752% | 5.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.03611 | 97.6% | 3.5250% | 4.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.03779 | 92.8% | 3.5057% | 4.9% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | 0.07490 | 43.2% | 3.2339% | 4.5% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.04571 | 68.7% | 3.1392% | 4.4% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.04912 | 59.9% | -2.9418% | -4.1% |  |
| 2015-01-13 | ECOM@2013-05-23 | ECOM | -0.04688 | -53.5% | 2.5094% | 3.5% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.03940 | 50.0% | -1.9717% | -2.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.02025 | 92.5% | 1.8727% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.07 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **4,006**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
