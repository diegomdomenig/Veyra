# r2_an79_sr_confirmed_move__z2_s2

As main with |z[d]| >= 2 and the start at d+2 (DECAY(x, d+2, 21)).

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 3.58 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 3.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.80 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.29% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.65 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | 0.88 | 0.62 |
| residual Sharpe after momentum and reversal | 0.50 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.68 |
| rank IC x 100 | 0.22 | 0.26 |
| IC t-stat | 3.58 | 3.45 |
| P&L t-stat, gross, unsmoothed | 2.80 | 2.05 |
| Sharpe, gross, best-net half-life | 0.67 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.31 |
| best-net half-life | 40 | 40 |
| style R² | 0.11 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.50** | 0.15 | 0.33 | 0.28 |
| unsmoothed (h0) | 0.88 | 0.50 | 0.15 | 0.33 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.10 | 0.09 | -0.03 | 0.01 | 0.09 | 0.19 | -0.18 | 0.16 | -0.03 | -0.10 | -0.02 | 0.03 | -0.01 | 0.17 | 0.11 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.88 | -1.00% | 3.08% | 24.4% |
| 2 | -0.21 | 0.68 | -0.52% | 1.94% | 15.4% |
| 5 | -0.09 | 0.66 | -0.21% | 1.43% | 11.4% |
| 10 | 0.07 | 0.71 | 0.14% | 1.07% | 8.5% |
| 20 | 0.21 | 0.74 | 0.40% | 0.77% | 6.1% |
| 40 | 0.22 | 0.67 | 0.40% | 0.58% | 4.6% |
| 60 | 0.16 | 0.58 | 0.28% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.21 | 0.22 | 0.21 | 0.23 | 0.19 | 0.19 | 0.18 | 0.16 | 0.17 | 0.15 | 0.16 | 0.15 | 0.19 | 0.17 | 0.16 | 0.12 | 0.11 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.45 | -1.23 | 0.45 | -1.23 | 1.11 | 0.61 |
| 2013 | 0.40 | 1.82 | -0.20 | 1.82 | -0.20 | 2.29 | 1.58 |
| 2014 | 0.22 | -0.25 | -1.75 | -0.25 | -1.75 | -0.41 | -0.81 |
| 2015 | -0.15 | -0.28 | -1.59 | -0.28 | -1.59 | 0.26 | -0.16 |
| 2016 | 0.42 | 1.67 | 0.37 | 1.67 | 0.37 | -0.02 | -0.50 |
| 2017 | 0.17 | 0.70 | -0.82 | 0.70 | -0.82 | 0.69 | 0.22 |
| 2018 | -0.11 | -0.61 | -2.29 | -0.61 | -2.29 | 1.98 | 1.42 |
| 2019 | 0.34 | 2.67 | 1.19 | 2.67 | 1.19 | -0.70 | -1.20 |
| 2020 | 0.16 | 0.80 | 0.07 | 0.80 | 0.07 | 1.07 | 0.65 |
| 2021 | 0.54 | 2.11 | 1.02 | 2.11 | 1.02 | 1.24 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: -7% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.37% against 2.33%).
- Against the market: long side 1.10% a year (Sharpe 0.44), short side 1.25% (Sharpe 0.63; positive = its names lagged the market); long share 47%. Raw: long 8.96%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.54% | 0.50 | 0.14 |
| mid | 34% | 0.79% | 0.55 | 0.33 |
| high | 43% | 1.00% | 0.58 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.111% | -4.8% | 954 |
| TSLA@2010-06-29 | TSLA | 0.100% | 4.3% | 695 |
| SOLR@2008-07-24 |  | 0.066% | 2.8% | 223 |
| SPLK@2012-04-19 | SPLK | -0.060% | -2.6% | 1005 |
| EAT@2004-01-02 | EAT | 0.057% | 2.5% | 1170 |
| MTDR@2012-02-02 | MTDR | -0.057% | -2.5% | 1183 |
| WDC@2004-01-02 | WDC | 0.056% | 2.4% | 1230 |
| MYOK@2015-10-29 | MYOK | -0.056% | -2.4% | 312 |
| FTNT@2009-11-18 | FTNT | 0.054% | 2.3% | 1245 |
| SHOP@2015-05-21 | SHOP | -0.052% | -2.2% | 766 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00633 | -87.3% | 0.5525% | 2.4% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00511 | -92.8% | 0.4737% | 2.0% | yes |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.01558 | 26.3% | -0.4095% | -1.8% |  |
| 2016-04-29 | STX@2004-01-02 | STX | -0.01829 | -19.1% | 0.3488% | 1.5% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00621 | -51.5% | 0.3197% | 1.4% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00468 | -62.2% | -0.2911% | -1.3% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.00610 | 45.6% | -0.2783% | -1.2% |  |
| 2019-01-07 | SAGE@2014-07-18 | SAGE | 0.00641 | 42.7% | 0.2736% | 1.2% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | 0.00655 | 41.7% | 0.2733% | 1.2% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.00761 | 35.7% | -0.2717% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.20 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **94,705**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
