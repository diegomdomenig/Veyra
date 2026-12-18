# r2_fc1_growth_accel_sur__small

The main score in the less liquid half (63-session dollar volume, previous session) only.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 11% / -8% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.21 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0031 / 3.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / -0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.54 |
| residual Sharpe after momentum and reversal | 0.73 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.55 |
| rank IC x 100 | 0.19 | 0.21 |
| IC t-stat | 3.21 | 3.37 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.58 |
| Sharpe, gross, best-net half-life | 0.46 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.73** | 0.10 | -0.05 | 0.07 |
| unsmoothed (h0) | 0.71 | 0.73 | 0.10 | -0.05 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | 0.04 | -0.03 | 0.04 | -0.05 | 0.46 | 0.00 | 0.05 | 0.15 | -0.14 | -0.19 | -0.11 | -0.07 | 0.13 | 0.27 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.71 | -0.17% | 1.19% | 9.5% |
| 2 | -0.07 | 0.53 | -0.13% | 0.81% | 6.4% |
| 5 | -0.03 | 0.46 | -0.05% | 0.65% | 5.2% |
| 10 | 0.02 | 0.44 | 0.04% | 0.56% | 4.4% |
| 20 | 0.10 | 0.46 | 0.19% | 0.49% | 3.9% |
| 40 | 0.16 | 0.48 | 0.33% | 0.44% | 3.5% |
| 60 | 0.16 | 0.46 | 0.36% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.16 | 0.14 | 0.15 | 0.13 | 0.12 | 0.14 | 0.12 | 0.13 | 0.11 | 0.13 | 0.12 | 0.13 | 0.13 | 0.12 | 0.11 | 0.11 | 0.12 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.04 | -0.97 | -0.04 | -0.97 | 2.20 | 1.88 |
| 2013 | 0.22 | 0.60 | -0.36 | 0.60 | -0.36 | 0.83 | 0.41 |
| 2014 | -0.04 | -0.03 | -1.02 | -0.03 | -1.02 | -0.16 | -0.55 |
| 2015 | 0.27 | 1.09 | 0.29 | 1.09 | 0.29 | 0.26 | -0.03 |
| 2016 | 0.23 | 0.18 | -0.68 | 0.18 | -0.68 | -1.12 | -1.47 |
| 2017 | 0.11 | 1.07 | 0.16 | 1.07 | 0.16 | 0.67 | 0.32 |
| 2018 | 0.14 | 0.23 | -0.67 | 0.23 | -0.67 | -0.97 | -1.33 |
| 2019 | 0.17 | 1.25 | 0.40 | 1.25 | 0.40 | -0.17 | -0.46 |
| 2020 | 0.35 | 0.97 | 0.42 | 0.97 | 0.42 | 0.38 | 0.18 |
| 2021 | 0.55 | 1.57 | 0.75 | 1.57 | 0.75 | 2.74 | 2.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: -0% of the gross P&L (11% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.22% against 1.27%).
- Against the market: long side 1.43% a year (Sharpe 0.71), short side -0.13% (Sharpe -0.07; positive = its names lagged the market); long share 110%. Raw: long 9.29%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 1.09% | 0.71 | 0.65 |
| mid | 15% | 0.19% | 0.17 | 0.35 |
| high | -0% | -0.00% | -0.29 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.089% | 7.0% | 114 |
| AIR@2004-01-02 | AIR | -0.077% | -6.0% | 2280 |
| PLXS@2004-01-02 | PLXS | -0.061% | -4.8% | 2366 |
| OSUR@2004-01-02 | OSUR | 0.061% | 4.8% | 1208 |
| CCXI@2012-02-08 | CCXI | -0.059% | -4.6% | 234 |
| MDCA@2004-01-02 | MDCA | 0.058% | 4.6% | 622 |
| INSY@2013-05-02 | INSY | -0.055% | -4.3% | 873 |
| SSP@2004-01-02 | SSP | 0.054% | 4.2% | 1863 |
| WNC@2004-01-02 | WNC | -0.053% | -4.2% | 2096 |
| ATRO@2004-01-02 | ATRO | -0.053% | -4.1% | 1724 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00267 | 151.2% | 0.4037% | 3.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00305 | 114.4% | 0.3490% | 2.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00204 | 168.1% | -0.3422% | -2.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 230.9% | 0.2895% | 2.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00324 | 83.0% | -0.2688% | -2.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00271 | 95.1% | -0.2575% | -2.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00210 | 120.1% | -0.2524% | -2.0% |  |
| 2016-11-03 | DPLO@2014-10-10 | DPLO | -0.00566 | -42.1% | 0.2384% | 1.9% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00276 | 85.2% | -0.2350% | -1.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00231 | 92.8% | -0.2145% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.24 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **11,594**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
