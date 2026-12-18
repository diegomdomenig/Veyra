# r2_ps11_voltime_rev__1530_z5_lo

-Z_5 at 15:30 only after light volume (av_5 < -0.5: the volume clock is longer) (control).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.63 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.90 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 117% / 54% / 29% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.28 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 2.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.86 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -2.57 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 16.7% |
| cost-model cost a year | 13.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.52% / 0.70% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.88 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.85 | 0.71 |
| residual Sharpe after momentum and reversal | 0.63 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.80 |
| rank IC x 100 | 0.11 | 0.07 |
| IC t-stat | 2.28 | 1.29 |
| P&L t-stat, gross, unsmoothed | 2.86 | 2.29 |
| Sharpe, gross, best-net half-life | 0.79 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.29 |
| best-net half-life | 10 | 10 |
| style R² | 0.18 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.93 | **0.63** | -0.01 | 0.80 | 0.23 |
| unsmoothed (h0) | 0.85 | 0.60 | 0.05 | 0.78 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.19 | 0.14 | -0.09 | 0.05 | 0.11 | -0.05 | -0.39 | -0.03 | -0.11 | 0.06 | 0.07 | -0.00 | 0.04 | -0.01 | 0.18 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.14 | 0.85 | -9.25% | 15.96% | 126.7% |
| 2 | -0.12 | 0.93 | -0.76% | 6.32% | 50.2% |
| 5 | 0.17 | 0.91 | 0.87% | 3.44% | 27.3% |
| 10 | 0.21 | 0.79 | 0.85% | 2.11% | 16.7% |
| 20 | 0.06 | 0.53 | 0.19% | 1.35% | 10.7% |
| 40 | -0.14 | 0.26 | -0.42% | 0.98% | 7.7% |
| 60 | -0.23 | 0.15 | -0.68% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.00 | -0.10 | -0.08 | -0.01 | -0.03 | -0.06 | -0.07 | -0.09 | -0.03 | -0.04 | -0.07 | -0.07 | -0.05 | -0.07 | -0.04 | 0.02 | 0.04 | 0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.15 | -1.07 | -0.46 | -2.75 | 0.43 | -0.36 |
| 2013 | 0.13 | -0.27 | -2.32 | 0.27 | -3.64 | -1.75 | -2.78 |
| 2014 | 0.03 | 1.40 | 0.08 | -0.28 | -2.69 | 2.34 | 1.61 |
| 2015 | 0.26 | 0.77 | -0.45 | 0.67 | -1.39 | -0.42 | -1.07 |
| 2016 | 0.21 | 1.12 | 0.29 | 1.57 | -0.23 | 1.09 | 0.56 |
| 2017 | 0.36 | 1.07 | -0.51 | 2.42 | -0.20 | 0.45 | -0.35 |
| 2018 | 0.03 | 0.54 | -0.78 | 0.75 | -1.61 | 0.89 | 0.22 |
| 2019 | 0.05 | 0.37 | -0.63 | 0.66 | -1.26 | 1.10 | 0.50 |
| 2020 | 0.17 | 1.94 | 1.29 | 1.67 | 0.44 | 1.36 | 0.99 |
| 2021 | 0.04 | 1.25 | 0.35 | 0.73 | -1.06 | 1.14 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.93

- Top 1% of name-days: 117% of the gross P&L (54% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 5.01% against 5.81%).
- Against the market: long side 5.29% a year (Sharpe 0.83), short side 0.54% (Sharpe 0.11; positive = its names lagged the market); long share 91%. Raw: long 13.16%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 2.16% | 0.51 | 0.42 |
| mid | 45% | 2.64% | 0.71 | 0.36 |
| high | 17% | 1.01% | 0.35 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXFT@2013-06-26 |  | 0.400% | 6.9% | 700 |
| HGSI@2004-01-02 |  | 0.340% | 5.8% | 170 |
| PTCT@2013-06-20 | PTCT | 0.296% | 5.1% | 1790 |
| DFNS@2020-03-23 | IRNT | -0.284% | -4.9% | 36 |
| PVTL@2018-04-20 |  | 0.268% | 4.6% | 167 |
| LAKE@2004-01-02 | LAKE | -0.237% | -4.1% | 453 |
| BCEI@2011-12-15 |  | 0.236% | 4.1% | 1267 |
| INSY@2013-05-02 | INSY | 0.230% | 4.0% | 1115 |
| HTWR@2009-02-25 |  | 0.213% | 3.7% | 1175 |
| OCN@2004-01-02 | OCN | 0.201% | 3.5% | 838 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.04942 | 82.0% | 4.0504% | 7.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.03653 | 97.6% | 3.5663% | 6.1% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.04141 | 78.6% | -3.2565% | -5.6% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.03594 | 68.7% | 2.4685% | 4.3% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | 0.05442 | 43.2% | 2.3499% | 4.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.01472 | 146.0% | 2.1494% | 3.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.02059 | 92.8% | 1.9096% | 3.3% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | 0.02389 | 55.9% | 1.3348% | 2.3% |  |
| 2021-12-16 | DFNS@2020-03-23 | IRNT | 0.03891 | -31.5% | -1.2245% | -2.1% |  |
| 2020-06-10 | LAKE@2004-01-02 | LAKE | -0.05500 | 20.4% | -1.1227% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 45% of the gross P&L (13% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 5.73% against 6.96%).
- Against the market: long side 7.42% a year (Sharpe 0.93), short side -0.46% (Sharpe -0.07; positive = its names lagged the market); long share 107%. Raw: long 15.05%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 3.89% | 0.68 | 0.42 |
| mid | 30% | 2.09% | 0.41 | 0.36 |
| high | 14% | 0.98% | 0.26 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXFT@2013-06-26 | LXFT | 0.505% | 7.3% | 72 |
| PTCT@2013-06-20 | PTCT | 0.423% | 6.1% | 105 |
| HTWR@2009-02-25 | HTWR | 0.413% | 5.9% | 70 |
| SGMO@2004-01-02 | SGMO | 0.322% | 4.6% | 103 |
| HGSI@2004-01-02 | HGSI | 0.313% | 4.5% | 16 |
| TRUE@2014-05-16 | TRUE | -0.308% | -4.4% | 102 |
| PVTL@2018-04-20 |  | 0.303% | 4.4% | 43 |
| LTHM@2018-10-11 | LTHM | 0.287% | 4.1% | 55 |
| CLSK@2020-01-24 | CLSK | 0.283% | 4.1% | 40 |
| MJES@2005-01-26 | PTE | -0.282% | -4.1% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.05764 | 82.0% | 4.7243% | 6.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.03699 | 97.6% | 3.6117% | 5.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.03845 | 92.8% | 3.5668% | 5.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.02359 | 146.0% | 3.4439% | 5.0% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.04607 | 68.7% | 3.1637% | 4.6% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | 0.06912 | 43.2% | 2.9844% | 4.3% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.04433 | 59.9% | -2.6554% | -3.8% |  |
| 2015-01-13 | ECOM@2013-05-23 | ECOM | -0.04284 | -53.5% | 2.2931% | 3.3% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.03947 | 50.0% | -1.9751% | -2.8% |  |
| 2020-05-18 | TCBI@2004-01-02 | TCBI | -0.12246 | 15.8% | -1.9344% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.06 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **8,318**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
