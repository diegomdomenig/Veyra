# r2_an78_sr_defended_drop__resp_post

As ctrl_resp on responses only (items published before the open of d left out): shocks with a defending or capitulating broker at +1, ungated.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.86 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.70 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 209% / 20% / 2% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.43 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.46 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.48 | 0.34 |
| residual Sharpe after momentum and reversal | 0.86 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.45 |
| rank IC x 100 | 0.24 | -0.09 |
| IC t-stat | 1.43 | -0.59 |
| P&L t-stat, gross, unsmoothed | 1.57 | 1.13 |
| Sharpe, gross, best-net half-life | 0.64 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.10 |
| best-net half-life | 20 | 20 |
| style R² | 0.28 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.64 | **0.86** | -0.19 | 0.02 | 0.20 |
| unsmoothed (h0) | 0.48 | 0.43 | -0.09 | 0.11 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.04 | -0.31 | 0.05 | 0.00 | 0.04 | -0.45 | -0.02 | -0.12 | -0.01 | 0.20 | 0.20 | 0.26 | 0.20 | -0.14 | 0.28 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.48 | -0.74% | 1.80% | 14.3% |
| 2 | -0.13 | 0.48 | -0.34% | 1.32% | 10.5% |
| 5 | -0.03 | 0.53 | -0.07% | 1.05% | 8.3% |
| 10 | 0.12 | 0.62 | 0.25% | 0.81% | 6.4% |
| 20 | 0.21 | 0.64 | 0.41% | 0.59% | 4.7% |
| 40 | 0.15 | 0.52 | 0.28% | 0.45% | 3.6% |
| 60 | 0.10 | 0.45 | 0.19% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.27 | 0.25 | 0.24 | 0.24 | 0.22 | 0.20 | 0.11 | 0.15 | 0.13 | 0.12 | 0.14 | 0.14 | 0.11 | 0.04 | 0.06 | 0.10 | 0.03 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.47 | 0.94 | 0.46 | 1.39 | 0.55 | 0.94 | 0.46 |
| 2013 | 0.60 | -0.03 | -0.58 | -0.34 | -1.17 | -0.03 | -0.58 |
| 2014 | 0.84 | 1.17 | 0.74 | 1.60 | 0.92 | 1.17 | 0.74 |
| 2015 | 0.18 | -0.33 | -0.77 | -0.70 | -1.42 | -0.33 | -0.77 |
| 2016 | 0.10 | 2.02 | 1.53 | 0.76 | -0.13 | 2.02 | 1.53 |
| 2017 | -0.50 | -1.07 | -1.53 | -1.96 | -2.76 | -1.07 | -1.53 |
| 2018 | -0.73 | 0.29 | -0.20 | 1.72 | 0.82 | 0.29 | -0.20 |
| 2019 | -0.53 | 1.05 | 0.57 | 0.05 | -0.68 | 1.05 | 0.57 |
| 2020 | 0.55 | 0.93 | 0.60 | 0.39 | -0.21 | 0.93 | 0.60 |
| 2021 | 0.50 | 1.08 | 0.75 | 1.81 | 1.15 | 1.08 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.64

- Top 1% of name-days: 209% of the gross P&L (20% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.32% against 1.26%).
- Against the market: long side 0.88% a year (Sharpe 0.48), short side 0.37% (Sharpe 0.29; positive = its names lagged the market); long share 70%. Raw: long 8.74%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.14% | -0.13 | 0.24 |
| mid | 42% | 0.52% | 0.46 | 0.32 |
| high | 70% | 0.87% | 0.62 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.131% | -10.5% | 2285 |
| SOLR@2008-07-24 |  | -0.094% | -7.5% | 506 |
| PBYI@2012-10-19 | PBYI | 0.093% | 7.4% | 1951 |
| OIS@2004-01-02 | OIS | -0.072% | -5.7% | 2075 |
| KBH@2004-01-02 | KBH | 0.061% | 4.9% | 2517 |
| CREE@2004-01-02 | WOLF | 0.060% | 4.8% | 2517 |
| MWK@2019-06-12 | ATER | 0.059% | 4.7% | 169 |
| NSM@2012-03-08 |  | -0.054% | -4.3% | 1365 |
| SFIX@2017-11-17 | SFIX | 0.054% | 4.3% | 796 |
| EXPI@2018-05-21 | EXPI | 0.053% | 4.2% | 293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00348 | 295.4% | 1.0277% | 8.2% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00602 | 78.6% | 0.4733% | 3.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00505 | -92.8% | -0.4682% | -3.7% | yes |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.00590 | -51.9% | -0.3057% | -2.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.00534 | -55.0% | -0.2937% | -2.3% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.00536 | 51.2% | 0.2748% | 2.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00255 | 103.9% | -0.2646% | -2.1% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00388 | 67.6% | 0.2622% | 2.1% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00486 | 52.1% | 0.2533% | 2.0% |  |
| 2016-10-27 | CYH@2004-01-02 | CYH | 0.00490 | -49.7% | -0.2430% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 415% of the gross P&L (34% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.42% against 1.31%).
- Against the market: long side 0.70% a year (Sharpe 0.23), short side 0.60% (Sharpe 0.39; positive = its names lagged the market); long share 54%. Raw: long 7.70%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.04% | -0.02 | 0.23 |
| mid | -1% | -0.01% | -0.01 | 0.31 |
| high | 104% | 1.36% | 0.69 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | 0.144% | 11.1% | 2466 |
| P@2011-06-15 |  | 0.124% | 9.5% | 1627 |
| SOLR@2008-07-24 |  | -0.122% | -9.3% | 506 |
| MWK@2019-06-12 | ATER | 0.112% | 8.6% | 169 |
| VRX@2004-01-02 | BHC | -0.107% | -8.2% | 2466 |
| ZONA@2004-01-02 | RPRX | -0.103% | -7.9% | 674 |
| ORCL@2004-01-02 | ORCL | 0.103% | 7.9% | 2466 |
| AVII@2004-01-02 | SRPT | 0.101% | 7.7% | 2277 |
| ACIA@2016-05-13 |  | 0.100% | 7.7% | 941 |
| FXCM@2010-12-02 | FXCM | 0.094% | 7.2% | 356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.01254 | -92.8% | -1.1632% | -8.9% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01208 | 74.6% | 0.9009% | 6.9% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | 0.01833 | 45.6% | 0.8361% | 6.4% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.02394 | 31.5% | 0.7530% | 5.8% |  |
| 2015-01-13 | OCN@2004-01-02 | OCN | 0.02030 | -36.2% | -0.7343% | -5.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01000 | 71.9% | 0.7191% | 5.5% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.01442 | -49.5% | -0.7133% | -5.5% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | 0.01829 | 35.7% | 0.6529% | 5.0% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.01238 | 51.2% | 0.6345% | 4.9% |  |
| 2018-07-24 | NVRO@2014-11-06 | NVRO | 0.02154 | -26.3% | -0.5665% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.30 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **94,229**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
