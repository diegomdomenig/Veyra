# r2_sh3_svr_band_decomposition__slow_small

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; slow band, traded in the less liquid half only (mirror).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.92 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.98 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 13% / 22% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.81 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.71 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.90 | 0.70 |
| residual Sharpe after momentum and reversal | 0.92 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.74 |
| rank IC x 100 | -0.02 | -0.01 |
| IC t-stat | -0.29 | -0.18 |
| P&L t-stat, gross, unsmoothed | 2.81 | 2.19 |
| Sharpe, gross, best-net half-life | 0.94 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.34 |
| best-net half-life | 40 | 20 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.95 | **0.92** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.90 | 0.86 | -0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.00 | 0.03 | 0.04 | -0.00 | 0.10 | -0.05 | -0.07 | -0.12 | 0.04 | -0.04 | 0.02 | -0.06 | 0.02 | 0.04 | 0.05 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.90 | 0.31% | 0.89% | 7.1% |
| 2 | 0.37 | 0.89 | 0.59% | 0.59% | 4.7% |
| 5 | 0.44 | 0.91 | 0.69% | 0.49% | 3.9% |
| 10 | 0.49 | 0.93 | 0.77% | 0.42% | 3.4% |
| 20 | 0.55 | 0.95 | 0.84% | 0.37% | 3.0% |
| 40 | 0.56 | 0.94 | 0.85% | 0.33% | 2.7% |
| 60 | 0.52 | 0.90 | 0.80% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.01 | -0.01 | 0.01 | 0.01 | 0.01 | -0.01 | 0.01 | 0.02 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.05 | 0.04 | 0.02 | 0.02 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.02 | 0.59 | 0.72 | -0.15 | 1.09 | 0.69 |
| 2013 | -0.12 | -0.70 | -1.20 | -0.52 | -1.54 | -0.76 | -1.22 |
| 2014 | 0.21 | 1.45 | 1.00 | 1.95 | 1.13 | 1.33 | 0.92 |
| 2015 | -0.24 | -1.17 | -1.65 | -0.99 | -1.82 | -1.14 | -1.58 |
| 2016 | 0.20 | 2.92 | 2.48 | 2.30 | 1.52 | 3.08 | 2.65 |
| 2017 | 0.03 | 1.63 | 1.20 | 1.55 | 0.79 | 2.05 | 1.65 |
| 2018 | 0.03 | 0.14 | -0.28 | 0.44 | -0.28 | 0.02 | -0.37 |
| 2019 | -0.17 | 1.26 | 0.88 | 0.72 | 0.07 | 1.18 | 0.83 |
| 2020 | 0.12 | 1.54 | 1.21 | 1.46 | 0.99 | 1.34 | 1.01 |
| 2021 | -0.18 | 0.87 | 0.50 | 0.87 | 0.25 | 0.86 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.95

- Top 1% of name-days: 55% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.45% against 1.46%).
- Against the market: long side 0.90% a year (Sharpe 0.51), short side 0.58% (Sharpe 0.31; positive = its names lagged the market); long share 61%. Raw: long 8.76%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.34% | 0.26 | 0.66 |
| mid | 76% | 1.11% | 1.23 | 0.34 |
| high | 1% | 0.01% | 0.15 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.081% | 5.6% | 1340 |
| MGNX@2013-10-10 | MGNX | 0.061% | 4.2% | 1741 |
| SSTK@2012-10-11 | SSTK | 0.051% | 3.5% | 2054 |
| DDS@2004-01-02 | DDS | 0.048% | 3.3% | 722 |
| PAMT@2012-03-22 | HEAR | 0.041% | 2.8% | 786 |
| CDIS@2004-01-02 | HLX | -0.040% | -2.8% | 1967 |
| TSEM@2004-01-02 | TSEM | 0.038% | 2.6% | 1761 |
| SSYS@2004-01-02 | SSYS | 0.037% | 2.6% | 2517 |
| ALLK@2018-07-19 | ALLK | -0.037% | -2.5% | 609 |
| NTGR@2004-01-02 | NTGR | 0.036% | 2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00211 | 230.9% | 0.4869% | 3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00139 | 193.5% | -0.2688% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00177 | 145.0% | -0.2559% | -1.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00219 | 109.7% | -0.2401% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00136 | 170.8% | 0.2317% | 1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2219% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00171 | 130.0% | 0.2219% | 1.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00241 | -89.9% | -0.2162% | -1.5% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00170 | 121.7% | -0.2073% | -1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00157 | 124.5% | -0.1953% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: 52% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.59% against 1.45%).
- Against the market: long side 0.90% a year (Sharpe 0.50), short side 0.55% (Sharpe 0.29; positive = its names lagged the market); long share 62%. Raw: long 8.77%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.11% | 0.08 | 0.66 |
| mid | 92% | 1.34% | 1.44 | 0.34 |
| high | 0% | 0.01% | 0.16 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.055% | 3.8% | 1197 |
| ALLK@2018-07-19 | ALLK | -0.049% | -3.4% | 485 |
| SSTK@2012-10-11 | SSTK | 0.048% | 3.3% | 2031 |
| MGNX@2013-10-10 | MGNX | 0.048% | 3.3% | 1658 |
| DDS@2004-01-02 | DDS | 0.044% | 3.1% | 520 |
| PAMT@2012-03-22 | HEAR | 0.044% | 3.0% | 786 |
| ZGNX@2010-11-23 | ZGNX | -0.044% | -3.0% | 1335 |
| OMI@2004-01-02 | OMI | 0.041% | 2.8% | 2172 |
| VVI@2004-01-02 | VVI | -0.039% | -2.7% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.038% | 2.6% | 1203 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00173 | 230.9% | 0.3986% | 2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00182 | 193.5% | -0.3515% | -2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00184 | 170.8% | 0.3142% | 2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00097 | 281.1% | -0.2724% | -1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00224 | 121.7% | -0.2723% | -1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00186 | 145.0% | -0.2695% | -1.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00228 | 109.7% | -0.2505% | -1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00180 | 130.0% | 0.2341% | 1.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00197 | 110.5% | -0.2180% | -1.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00166 | 124.5% | -0.2060% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.10 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **25,426**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
