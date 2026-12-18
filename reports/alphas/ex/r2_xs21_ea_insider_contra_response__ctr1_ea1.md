# r2_xs21_ea_insider_contra_response__ctr1_ea1

As __ctr1 with EA1's release table and consensus surprise sz in place of the SEC events and S.

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 26% / 23% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0039 / -1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.52% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.57 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.57 |
| residual Sharpe after momentum and reversal | 0.56 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.50 |
| rank IC x 100 | 0.35 | 0.10 |
| IC t-stat | 1.96 | 0.68 |
| P&L t-stat, gross, unsmoothed | 1.82 | 1.84 |
| Sharpe, gross, best-net half-life | 0.56 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.56** | 0.09 | -0.04 | 0.05 |
| unsmoothed (h0) | 0.56 | 0.60 | 0.05 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | 0.13 | -0.02 | -0.02 | 0.01 | 0.20 | 0.07 | 0.14 | -0.04 | -0.14 | -0.16 | -0.23 | -0.14 | 0.15 | 0.10 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.56 | -0.51% | 1.63% | 12.9% |
| 2 | -0.04 | 0.52 | -0.09% | 1.10% | 8.7% |
| 5 | 0.06 | 0.50 | 0.14% | 0.82% | 6.5% |
| 10 | 0.14 | 0.49 | 0.32% | 0.60% | 4.7% |
| 20 | 0.16 | 0.49 | 0.35% | 0.48% | 3.8% |
| 40 | 0.20 | 0.53 | 0.39% | 0.40% | 3.1% |
| 60 | 0.24 | 0.56 | 0.45% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.30 | 0.33 | 0.33 | 0.31 | 0.29 | 0.31 | 0.34 | 0.40 | 0.36 | 0.37 | 0.47 | 0.57 | 0.51 | 0.54 | 0.50 | 0.53 | 0.55 | 0.60 | 0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.92 | 1.23 | 0.94 | 0.76 | 0.10 | 1.23 | 0.94 |
| 2013 | -0.07 | 0.11 | -0.25 | -0.29 | -1.20 | 0.11 | -0.25 |
| 2014 | 1.03 | 0.82 | 0.44 | 0.06 | -0.91 | 0.82 | 0.44 |
| 2015 | 0.96 | 0.20 | -0.12 | 0.95 | 0.11 | 0.20 | -0.12 |
| 2016 | -0.42 | -0.69 | -1.06 | -0.67 | -1.49 | -0.69 | -1.06 |
| 2017 | 0.68 | 0.58 | 0.26 | 0.08 | -0.68 | 0.58 | 0.26 |
| 2018 | -0.05 | 0.68 | 0.33 | 0.78 | -0.12 | 0.68 | 0.33 |
| 2019 | 0.50 | 1.55 | 1.21 | 2.13 | 1.15 | 1.55 | 1.21 |
| 2020 | -0.06 | 1.42 | 1.13 | 1.82 | 1.22 | 1.42 | 1.13 |
| 2021 | 1.48 | -0.39 | -0.67 | -0.22 | -0.81 | -0.39 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: 90% of the gross P&L (26% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.09% against 1.05%).
- Against the market: long side 0.53% a year (Sharpe 0.31), short side 0.52% (Sharpe 0.26; positive = its names lagged the market); long share 50%. Raw: long 7.99%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 0.70% | 0.42 | 0.33 |
| mid | 8% | 0.09% | 0.05 | 0.29 |
| high | 25% | 0.27% | 0.24 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.160% | 15.2% | 336 |
| CAS@2004-01-02 | CAS | -0.096% | -9.2% | 708 |
| CWH@2016-10-07 | CWH | 0.087% | 8.3% | 1070 |
| AXSM@2015-11-19 | AXSM | 0.084% | 8.0% | 695 |
| WFR@2004-01-02 | SUNE | 0.078% | 7.4% | 671 |
| TRUE@2014-05-16 | TRUE | -0.076% | -7.3% | 1092 |
| AMRX@2018-05-07 | AMRX | 0.075% | 7.1% | 42 |
| UPWK@2018-10-03 | UPWK | 0.073% | 6.9% | 568 |
| GMRK@2004-01-02 | GLF | -0.071% | -6.7% | 921 |
| ACV@2004-01-02 | SBH | -0.071% | -6.7% | 2431 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00741 | 87.7% | 0.6500% | 6.2% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.01133 | -49.8% | -0.5638% | -5.4% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | -0.01044 | -36.0% | 0.3756% | 3.6% |  |
| 2012-11-02 | ACTV@2011-05-25 | ACTV | 0.00842 | -41.7% | -0.3507% | -3.3% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00722 | 48.3% | 0.3489% | 3.3% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00423 | 78.7% | -0.3326% | -3.2% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00492 | 66.2% | -0.3255% | -3.1% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.00504 | -64.0% | 0.3224% | 3.1% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00396 | 80.4% | -0.3182% | -3.0% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | -0.00660 | 47.2% | -0.3117% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 26% of the gross P&L (40% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.22% against 1.34%).
- Against the market: long side 0.43% a year (Sharpe 0.19), short side 0.91% (Sharpe 0.35; positive = its names lagged the market); long share 32%. Raw: long 7.39%, short -6.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 1.27% | 0.69 | 0.30 |
| mid | 8% | 0.10% | 0.06 | 0.27 |
| high | -3% | -0.04% | -0.03 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.170% | 12.8% | 466 |
| MAXR@2017-10-10 | MAXR | -0.121% | -9.1% | 685 |
| CRR@2004-01-02 | CRR | 0.118% | 8.8% | 1496 |
| FCEL@2004-01-02 | FCEL | 0.106% | 7.9% | 226 |
| GME@2004-01-02 | GME | 0.104% | 7.8% | 2003 |
| MTSC@2004-01-02 |  | 0.097% | 7.2% | 2084 |
| HTI@2004-11-01 | HALO | 0.090% | 6.8% | 2223 |
| CCL@2004-01-02 | CCL | -0.089% | -6.6% | 2223 |
| PLCE@2004-01-02 | PLCE | 0.088% | 6.6% | 2223 |
| FOSL@2004-01-02 | FOSL | 0.087% | 6.5% | 1818 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.01109 | 95.1% | 1.0537% | 7.9% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.01120 | 62.1% | -0.6959% | -5.2% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.01034 | -58.3% | 0.6029% | 4.5% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01399 | 39.3% | -0.5498% | -4.1% |  |
| 2019-07-19 | DDS@2004-01-02 | DDS | -0.01939 | 24.0% | -0.4651% | -3.5% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | -0.01601 | 28.4% | -0.4546% | -3.4% |  |
| 2018-10-18 | MJES@2005-01-26 | PTE | 0.02616 | -17.1% | -0.4461% | -3.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00373 | 114.4% | 0.4268% | 3.2% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.01014 | -42.0% | -0.4263% | -3.2% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00953 | -44.1% | -0.4200% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.30 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **44,900**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
