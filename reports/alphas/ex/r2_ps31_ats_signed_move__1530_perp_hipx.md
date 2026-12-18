# r2_ps31_ats_signed_move__1530_perp_hipx

__1530_perp within above-median price.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -46% / 11% / -20% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.14 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 2.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.93 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.72 |
| Sharpe, net, traded one session later | -0.96 |
| Sharpe, net of the cost model ($100M) | -1.51 |
| annual return, net of 5 bps | -1.31% |
| daily turnover | 10.4% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.25 |
| residual Sharpe after momentum and reversal | 0.29 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.24 |
| rank IC x 100 | 0.10 | 0.09 |
| IC t-stat | 2.14 | 1.92 |
| P&L t-stat, gross, unsmoothed | 0.92 | 0.89 |
| Sharpe, gross, best-net half-life | 0.17 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.93 | -0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.29** | 0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.28 | 0.29 | 0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.02 | 0.25 | 0.08 | -0.12 | 0.24 | 0.26 | -0.04 | 0.24 | 0.03 | -0.17 | -0.17 | -0.23 | -0.17 | 0.25 | 0.23 | -1.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.72 | 0.28 | -10.80% | 10.93% | 86.8% |
| 2 | -4.53 | -0.04 | -6.54% | 6.24% | 49.5% |
| 5 | -3.25 | -0.07 | -4.65% | 4.30% | 34.1% |
| 10 | -2.35 | 0.04 | -3.32% | 3.13% | 24.8% |
| 20 | -1.65 | 0.13 | -2.31% | 2.24% | 17.7% |
| 40 | -1.15 | 0.16 | -1.61% | 1.59% | 12.6% |
| 60 | -0.93 | 0.17 | -1.31% | 1.30% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.02 | -0.03 | -0.00 | 0.00 | 0.01 | 0.00 | 0.00 | -0.00 | 0.04 | 0.01 | 0.07 | 0.09 | 0.06 | 0.01 | -0.06 | 0.00 | 0.06 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.06 | -9.45 | 1.06 | -9.45 | 0.48 | -0.97 |
| 2013 | 0.07 | -0.64 | -12.35 | -0.64 | -12.35 | 1.18 | -0.43 |
| 2014 | 0.27 | 1.71 | -8.55 | 1.71 | -8.55 | -1.03 | -2.32 |
| 2015 | 0.03 | 0.12 | -9.29 | 0.12 | -9.29 | -0.56 | -1.80 |
| 2016 | 0.00 | 0.70 | -9.46 | 0.70 | -9.46 | -0.66 | -1.97 |
| 2017 | 0.10 | -0.07 | -13.20 | -0.07 | -13.20 | 0.89 | -0.64 |
| 2018 | 0.35 | 1.73 | -7.70 | 1.73 | -7.70 | -0.06 | -1.30 |
| 2019 | -0.05 | -1.40 | -11.49 | -1.40 | -11.49 | -0.54 | -1.61 |
| 2020 | 0.11 | 0.05 | -4.01 | 0.05 | -4.01 | 0.95 | 0.29 |
| 2021 | -0.02 | 0.00 | -6.87 | 0.00 | -6.87 | 0.65 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: -46% of the gross P&L (11% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.37% against 0.39%).
- Against the market: long side 0.02% a year (Sharpe 0.01), short side 0.36% (Sharpe 0.17; positive = its names lagged the market); long share 6%. Raw: long 7.91%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.30% | 0.51 | 0.20 |
| mid | 106% | 0.41% | 0.46 | 0.35 |
| high | -85% | -0.33% | -0.33 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RARE@2014-01-31 | RARE | -0.048% | -12.4% | 1633 |
| GME@2004-01-02 | GME | -0.045% | -11.7% | 661 |
| SNTA@2007-02-06 | MDGL | 0.045% | 11.6% | 950 |
| DOOR@2013-09-09 | DOOR | 0.039% | 10.2% | 1811 |
| COHR@2004-01-02 | COHR | 0.039% | 10.0% | 2517 |
| UBNT@2011-10-14 | UI | -0.038% | -9.8% | 1631 |
| CWEI@2004-01-02 |  | 0.037% | 9.5% | 1166 |
| ANK@2004-01-02 | ATNI | -0.037% | -9.5% | 2247 |
| HUBS@2014-10-09 | HUBS | -0.037% | -9.5% | 1535 |
| JBX@2004-01-02 | JACK | -0.034% | -8.9% | 2205 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00211 | 134.8% | -0.2840% | -7.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00168 | 145.0% | 0.2442% | 6.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00065 | 295.4% | 0.1926% | 5.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00161 | 108.0% | 0.1741% | 4.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00177 | 92.7% | -0.1641% | -4.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00181 | -89.9% | 0.1623% | 4.2% | yes |
| 2020-02-20 | STMP@2004-01-02 | STMP | 0.00230 | 65.5% | 0.1505% | 3.9% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00208 | 71.9% | 0.1494% | 3.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00231 | 57.0% | -0.1315% | -3.4% |  |
| 2016-06-01 | DWRE@2012-03-15 | DWRE | 0.00220 | 55.9% | 0.1227% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.12 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **30,214**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
