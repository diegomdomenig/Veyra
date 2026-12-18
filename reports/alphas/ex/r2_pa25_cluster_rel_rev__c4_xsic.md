# r2_pa25_cluster_rel_rev__c4_xsic

__c4 only for names whose cluster crosses sic2 lines (the catalogue's prediction: stronger there); flat otherwise.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.51** |
| Sharpe, gross, unsmoothed | 1.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.34 / 1.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.52 / 1.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.90 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.25 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 10.1% |
| cost-model cost a year | 2.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 1.04% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.51 | 1.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.51 | 1.07 |
| residual Sharpe after momentum and reversal | 1.34 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 1.52 | 1.08 |
| rank IC x 100 | 0.04 | 0.02 |
| IC t-stat | 0.66 | 0.25 |
| P&L t-stat, gross, unsmoothed | 3.90 | 3.11 |
| Sharpe, gross, best-net half-life | 1.28 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.23 |
| best-net half-life | 10 | 10 |
| style R² | 0.28 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.51 | **1.34** | -0.02 | 0.37 | 0.43 |
| unsmoothed (h0) | 1.51 | 1.34 | -0.02 | 0.37 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.30 | 0.03 | -0.08 | 0.05 | 0.20 | -0.26 | -0.29 | -0.04 | -0.30 | 0.14 | 0.22 | 0.13 | 0.12 | -0.05 | 0.28 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | 1.51 | -2.61% | 5.53% | 43.9% |
| 2 | -0.04 | 1.47 | -0.07% | 2.65% | 21.1% |
| 5 | 0.28 | 1.44 | 0.49% | 1.78% | 14.1% |
| 10 | 0.34 | 1.28 | 0.55% | 1.27% | 10.1% |
| 20 | 0.24 | 0.97 | 0.38% | 0.90% | 7.1% |
| 40 | 0.13 | 0.68 | 0.20% | 0.66% | 5.2% |
| 60 | 0.05 | 0.53 | 0.08% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.02 | 0.02 | 0.03 | 0.07 | 0.05 | 0.06 | 0.11 | 0.08 | 0.02 | -0.01 | 0.00 | -0.02 | -0.01 | 0.01 | 0.03 | 0.02 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 2.95 | -0.91 | 2.95 | -0.91 | 1.32 | 0.24 |
| 2013 | -0.01 | 0.15 | -4.67 | 0.15 | -4.67 | 0.40 | -1.10 |
| 2014 | 0.03 | -0.17 | -4.10 | -0.17 | -4.10 | 0.11 | -1.06 |
| 2015 | 0.14 | 1.50 | -2.01 | 1.50 | -2.01 | -0.15 | -1.18 |
| 2016 | 0.05 | 1.05 | -2.17 | 1.05 | -2.17 | 2.09 | 1.02 |
| 2017 | 0.09 | 1.75 | -1.98 | 1.75 | -1.98 | 1.54 | 0.27 |
| 2018 | -0.15 | 0.59 | -3.42 | 0.59 | -3.42 | -0.48 | -1.66 |
| 2019 | 0.08 | 1.78 | -2.06 | 1.78 | -2.06 | 1.77 | 0.62 |
| 2020 | 0.17 | 2.83 | 1.45 | 2.83 | 1.45 | 2.71 | 2.20 |
| 2021 | -0.08 | 1.76 | -0.43 | 1.76 | -0.43 | 2.07 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.51

- Top 1% of name-days: 71% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.52 (return a year 3.14% against 3.16%).
- Against the market: long side 1.64% a year (Sharpe 1.15), short side 1.52% (Sharpe 1.05; positive = its names lagged the market); long share 52%. Raw: long 9.53%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.91% | 0.86 | 0.30 |
| mid | 28% | 0.87% | 0.78 | 0.33 |
| high | 44% | 1.38% | 1.34 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | -0.053% | -1.7% | 52 |
| ARMK@2013-12-12 | ARMK | 0.053% | 1.7% | 339 |
| GEB@2004-01-02 | INO | -0.049% | -1.5% | 569 |
| HP@2004-01-02 | HP | 0.048% | 1.5% | 1394 |
| SPWRA@2008-09-30 | SPWR | 0.047% | 1.5% | 1602 |
| SEDG@2015-03-26 | SEDG | 0.044% | 1.4% | 1069 |
| PARR@2014-07-22 | PARR | -0.041% | -1.3% | 305 |
| WRLD@2004-01-02 | WRLD | 0.040% | 1.3% | 907 |
| PUMP@2017-03-17 | PUMP | 0.040% | 1.3% | 125 |
| BE@2018-07-25 | BE | 0.039% | 1.2% | 356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00352 | 95.1% | -0.3345% | -1.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00374 | 64.9% | 0.2428% | 0.8% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00321 | -73.9% | 0.2372% | 0.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00206 | 114.4% | 0.2361% | 0.7% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00270 | -81.4% | -0.2200% | -0.7% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00195 | 108.0% | -0.2102% | -0.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00225 | 92.5% | 0.2082% | 0.7% |  |
| 2021-07-23 | VNE@2018-07-02 | VNE | -0.00349 | 56.4% | -0.1966% | -0.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00211 | -89.9% | 0.1895% | 0.6% | yes |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00245 | 72.4% | -0.1772% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.05 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **48,302**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
