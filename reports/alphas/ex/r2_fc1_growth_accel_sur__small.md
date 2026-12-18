# r2_fc1_growth_accel_sur__small

The main score in the less liquid half (63-session dollar volume, previous session) only.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 11% / -7% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 3.15 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / -0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.56 |
| residual Sharpe after momentum and reversal | 0.76 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.58 |
| rank IC x 100 | 0.18 | 0.20 |
| IC t-stat | 3.15 | 3.26 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.65 |
| Sharpe, gross, best-net half-life | 0.49 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.76** | 0.10 | -0.05 | 0.07 |
| unsmoothed (h0) | 0.75 | 0.76 | 0.10 | -0.05 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | 0.03 | -0.03 | 0.04 | -0.06 | 0.46 | 0.01 | 0.05 | 0.14 | -0.14 | -0.19 | -0.11 | -0.08 | 0.13 | 0.27 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.75 | -0.11% | 1.20% | 9.5% |
| 2 | -0.04 | 0.56 | -0.08% | 0.81% | 6.4% |
| 5 | -0.01 | 0.48 | -0.02% | 0.65% | 5.2% |
| 10 | 0.04 | 0.46 | 0.08% | 0.56% | 4.4% |
| 20 | 0.12 | 0.49 | 0.25% | 0.49% | 3.9% |
| 40 | 0.18 | 0.50 | 0.39% | 0.44% | 3.5% |
| 60 | 0.20 | 0.49 | 0.44% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.16 | 0.14 | 0.15 | 0.13 | 0.14 | 0.14 | 0.13 | 0.13 | 0.11 | 0.13 | 0.12 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.13 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.39 | -0.54 | 0.39 | -0.54 | 2.10 | 1.78 |
| 2013 | 0.19 | 0.73 | -0.23 | 0.73 | -0.23 | 0.96 | 0.54 |
| 2014 | -0.05 | 0.05 | -0.94 | 0.05 | -0.94 | 0.26 | -0.14 |
| 2015 | 0.27 | 1.19 | 0.39 | 1.19 | 0.39 | 0.29 | 0.01 |
| 2016 | 0.23 | 0.10 | -0.76 | 0.10 | -0.76 | -1.15 | -1.49 |
| 2017 | 0.11 | 1.02 | 0.11 | 1.02 | 0.11 | 0.67 | 0.33 |
| 2018 | 0.10 | 0.01 | -0.88 | 0.01 | -0.88 | -1.05 | -1.41 |
| 2019 | 0.15 | 1.31 | 0.44 | 1.31 | 0.44 | -0.20 | -0.49 |
| 2020 | 0.36 | 0.94 | 0.39 | 0.94 | 0.39 | 0.42 | 0.21 |
| 2021 | 0.56 | 1.59 | 0.77 | 1.59 | 0.77 | 2.76 | 2.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: -3% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.27% against 1.34%).
- Against the market: long side 1.53% a year (Sharpe 0.76), short side -0.17% (Sharpe -0.08; positive = its names lagged the market); long share 113%. Raw: long 9.39%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 1.13% | 0.74 | 0.64 |
| mid | 15% | 0.20% | 0.18 | 0.36 |
| high | -0% | -0.00% | -0.29 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.091% | 6.8% | 114 |
| AIR@2004-01-02 | AIR | -0.077% | -5.8% | 2280 |
| OSUR@2004-01-02 | OSUR | 0.061% | 4.6% | 1208 |
| PLXS@2004-01-02 | PLXS | -0.061% | -4.6% | 2366 |
| CCXI@2012-02-08 | CCXI | -0.059% | -4.4% | 234 |
| MDCA@2004-01-02 | MDCA | 0.058% | 4.3% | 622 |
| INSY@2013-05-02 | INSY | -0.056% | -4.2% | 889 |
| ATRO@2004-01-02 | ATRO | -0.054% | -4.1% | 1748 |
| WNC@2004-01-02 | WNC | -0.054% | -4.1% | 2156 |
| SSP@2004-01-02 | SSP | 0.053% | 4.0% | 1863 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00267 | 151.2% | 0.4031% | 3.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00307 | 114.4% | 0.3515% | 2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00203 | 168.1% | -0.3409% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00123 | 230.9% | 0.2846% | 2.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00325 | 83.0% | -0.2694% | -2.0% |  |
| 2012-08-03 | NILE@2004-05-20 | NILE | 0.00738 | 34.7% | 0.2563% | 1.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00268 | 95.1% | -0.2548% | -1.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00210 | 120.1% | -0.2527% | -1.9% |  |
| 2016-11-03 | DPLO@2014-10-10 | DPLO | -0.00560 | -42.1% | 0.2360% | 1.8% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00274 | 85.2% | -0.2333% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.23 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **57,542**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
