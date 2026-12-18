# r2_pr58_liq_shock__to126

ln(mean turnover over 126 sessions / over the 252 before).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.89 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.78 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.53% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.71 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.71 |
| residual Sharpe after momentum and reversal | 0.89 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.63 |
| rank IC x 100 | 0.04 | -0.11 |
| IC t-stat | 0.57 | -1.29 |
| P&L t-stat, gross, unsmoothed | 2.28 | 2.11 |
| Sharpe, gross, best-net half-life | 0.80 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.43 |
| best-net half-life | 60 | 40 |
| style R² | 0.18 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.80 | **0.89** | -0.06 | -0.00 | 0.04 |
| unsmoothed (h0) | 0.71 | 0.88 | -0.08 | -0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.15 | 0.08 | -0.01 | -0.04 | 0.26 | -0.14 | 0.03 | -0.10 | 0.03 | 0.21 | 0.13 | 0.06 | 0.07 | -0.12 | 0.18 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.71 | 0.24% | 0.52% | 4.1% |
| 2 | 0.22 | 0.68 | 0.31% | 0.40% | 3.2% |
| 5 | 0.24 | 0.68 | 0.34% | 0.36% | 2.9% |
| 10 | 0.26 | 0.68 | 0.36% | 0.34% | 2.7% |
| 20 | 0.31 | 0.72 | 0.43% | 0.32% | 2.6% |
| 40 | 0.38 | 0.78 | 0.53% | 0.31% | 2.5% |
| 60 | 0.40 | 0.80 | 0.56% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.04 | 0.05 | 0.04 | 0.04 | 0.05 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 | 0.06 | 0.05 | 0.06 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.64 | 0.13 | 0.79 | 0.02 | 0.64 | 0.13 |
| 2013 | 0.06 | 0.41 | -0.04 | 0.33 | -0.37 | 0.41 | -0.04 |
| 2014 | 0.29 | 1.07 | 0.65 | 1.26 | 0.62 | 1.07 | 0.65 |
| 2015 | -0.22 | -0.82 | -1.19 | -0.45 | -0.91 | -0.82 | -1.19 |
| 2016 | 0.25 | 2.95 | 2.53 | 2.38 | 1.73 | 2.95 | 2.53 |
| 2017 | 0.13 | -0.51 | -0.90 | 0.08 | -0.58 | -0.51 | -0.90 |
| 2018 | -0.22 | 0.45 | -0.02 | 0.05 | -0.60 | 0.45 | -0.02 |
| 2019 | 0.10 | 1.54 | 1.10 | 0.74 | 0.08 | 1.54 | 1.10 |
| 2020 | -0.18 | 1.13 | 0.79 | 0.72 | 0.34 | 1.13 | 0.79 |
| 2021 | 0.25 | 1.12 | 0.80 | 1.46 | 1.05 | 1.12 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.80

- Top 1% of name-days: 38% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.05% against 1.12%).
- Against the market: long side 0.62% a year (Sharpe 0.64), short side 0.53% (Sharpe 0.53; positive = its names lagged the market); long share 54%. Raw: long 8.46%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | -0.29% | -0.23 | 0.35 |
| mid | 77% | 0.86% | 0.81 | 0.34 |
| high | 49% | 0.55% | 0.60 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.060% | -5.4% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.046% | 4.1% | 1947 |
| UBNT@2011-10-14 | UI | -0.043% | -3.9% | 2244 |
| STRP@2013-08-01 |  | -0.039% | -3.5% | 565 |
| AXSM@2015-11-19 | AXSM | 0.039% | 3.5% | 695 |
| MGNX@2013-10-10 | MGNX | -0.038% | -3.4% | 1742 |
| FLGT@2016-09-29 | FLGT | 0.037% | 3.3% | 442 |
| WRLD@2004-01-02 | WRLD | -0.034% | -3.1% | 2316 |
| IMGN@2004-01-02 | IMGN | 0.033% | 2.9% | 1245 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 2.9% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00220 | 168.1% | -0.3703% | -3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00128 | 230.9% | -0.2966% | -2.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00192 | 151.2% | -0.2910% | -2.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00082 | 295.4% | 0.2419% | 2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00131 | 170.8% | -0.2243% | -2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00118 | 171.6% | 0.2028% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00135 | 145.0% | 0.1961% | 1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00129 | 146.0% | -0.1879% | -1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00137 | 130.0% | -0.1783% | -1.6% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00173 | 72.7% | 0.1261% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: 42% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 0.97% against 1.02%).
- Against the market: long side 0.69% a year (Sharpe 0.81), short side 0.37% (Sharpe 0.36; positive = its names lagged the market); long share 65%. Raw: long 8.52%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.27% | -0.18 | 0.34 |
| mid | 57% | 0.58% | 0.61 | 0.34 |
| high | 69% | 0.71% | 0.69 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.042% | -4.2% | 2517 |
| WRLD@2004-01-02 | WRLD | -0.042% | -4.2% | 2316 |
| MGNX@2013-10-10 | MGNX | -0.035% | -3.5% | 1742 |
| IMGN@2004-01-02 | IMGN | 0.035% | 3.4% | 1245 |
| CCXI@2012-02-08 | CCXI | 0.034% | 3.4% | 483 |
| ESI@2004-01-02 | ESI | 0.032% | 3.2% | 686 |
| MDP@2004-01-02 |  | -0.032% | -3.2% | 2509 |
| PBYI@2012-10-19 | PBYI | 0.032% | 3.1% | 1947 |
| GME@2004-01-02 | GME | 0.031% | 3.1% | 2285 |
| SAM@2004-01-02 | SAM | -0.031% | -3.0% | 2317 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00182 | 168.1% | -0.3055% | -3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00121 | 230.9% | -0.2796% | -2.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00174 | 146.0% | -0.2539% | -2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00157 | 151.2% | -0.2371% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00121 | 170.8% | -0.2074% | -2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00122 | 145.0% | 0.1766% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00089 | 193.5% | 0.1717% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1600% | 1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00088 | 172.2% | 0.1520% | 1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00130 | 112.4% | -0.1466% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | -0.05 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **37,522**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
