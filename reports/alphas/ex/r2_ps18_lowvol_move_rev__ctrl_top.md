# r2_ps18_lowvol_move_rev__ctrl_top

Plain control within the more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.01** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.75 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.04 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 14% / -4% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 23.1% |
| cost-model cost a year | 4.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.78% / 1.77% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.76 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.86 | 0.65 |
| residual Sharpe after momentum and reversal | 0.75 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.78 |
| rank IC x 100 | 0.18 | 0.28 |
| IC t-stat | 1.63 | 2.01 |
| P&L t-stat, gross, unsmoothed | 2.27 | 2.00 |
| Sharpe, gross, best-net half-life | 0.87 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.00 |
| best-net half-life | 10 | 20 |
| style R² | 0.56 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.01 | **0.75** | -0.05 | 0.91 | 0.81 |
| unsmoothed (h0) | 0.86 | 0.40 | -0.02 | 0.77 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.35 | 0.01 | -0.09 | 0.08 | 0.22 | -0.27 | -0.62 | -0.07 | -0.27 | 0.16 | 0.26 | 0.19 | 0.18 | -0.04 | 0.56 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.95 | 0.86 | -6.91% | 9.71% | 77.1% |
| 2 | -0.56 | 1.01 | -2.12% | 5.70% | 45.2% |
| 5 | -0.08 | 0.98 | -0.33% | 3.96% | 31.5% |
| 10 | 0.10 | 0.87 | 0.39% | 2.91% | 23.1% |
| 20 | 0.07 | 0.62 | 0.29% | 2.10% | 16.7% |
| 40 | -0.06 | 0.33 | -0.28% | 1.52% | 12.0% |
| 60 | -0.16 | 0.16 | -0.76% | 1.26% | 10.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.19 | 0.12 | 0.11 | 0.14 | 0.13 | -0.03 | -0.06 | -0.04 | 0.08 | 0.09 | -0.01 | -0.10 | -0.08 | -0.06 | 0.07 | -0.00 | 0.01 | -0.12 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 2.10 | -0.86 | 2.82 | -2.59 | 2.34 | 1.12 |
| 2013 | 0.43 | 2.96 | -0.49 | 2.46 | -4.05 | 1.79 | 0.36 |
| 2014 | 0.08 | 0.10 | -2.18 | -0.41 | -4.86 | -0.60 | -1.59 |
| 2015 | 0.24 | 0.50 | -1.52 | 0.94 | -2.94 | -0.58 | -1.46 |
| 2016 | -0.05 | 0.45 | -1.75 | 0.44 | -3.35 | 1.52 | 0.38 |
| 2017 | 0.29 | 1.97 | -0.91 | 1.40 | -3.89 | 1.44 | 0.06 |
| 2018 | -0.04 | 0.90 | -1.57 | 0.79 | -3.51 | 0.40 | -0.76 |
| 2019 | -0.23 | 0.29 | -1.81 | -0.55 | -4.54 | 1.90 | 0.81 |
| 2020 | 0.54 | 1.72 | 0.98 | 2.05 | 0.75 | 0.95 | 0.58 |
| 2021 | -0.12 | 0.90 | -0.20 | -0.03 | -2.01 | 1.32 | 0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.01

- Top 1% of name-days: 58% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 3.87% against 3.83%).
- Against the market: long side 1.97% a year (Sharpe 0.76), short side 1.86% (Sharpe 0.73; positive = its names lagged the market); long share 51%. Raw: long 9.84%, short -6.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.33 | 0.00 |
| mid | 40% | 1.53% | 1.05 | 0.34 |
| high | 60% | 2.29% | 0.83 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.084% | -2.2% | 2283 |
| IPOA@2017-09-29 | SPCE | -0.052% | -1.4% | 518 |
| PLNT@2015-08-06 | PLNT | 0.051% | 1.3% | 1158 |
| TDSC@2004-01-02 | DDD | -0.048% | -1.3% | 2271 |
| DXC@2017-04-03 | DXC | -0.046% | -1.2% | 945 |
| SCTY@2012-12-13 |  | -0.045% | -1.2% | 755 |
| AVII@2004-01-02 | SRPT | -0.044% | -1.2% | 2327 |
| INHX@2004-06-04 |  | 0.039% | 1.0% | 39 |
| SPN@2004-01-02 | SPN | 0.039% | 1.0% | 1761 |
| MOH@2004-01-02 | MOH | 0.038% | 1.0% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00295 | 134.8% | -0.3973% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00269 | 140.1% | 0.3766% | 1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00114 | 295.4% | 0.3380% | 0.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00369 | -84.5% | 0.3123% | 0.8% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00328 | 95.2% | -0.3119% | -0.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00471 | -60.0% | 0.2826% | 0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00261 | 108.0% | -0.2816% | -0.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00270 | 92.7% | -0.2500% | -0.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00350 | 67.9% | -0.2377% | -0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00112 | 199.7% | -0.2233% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.10% against 3.05%).
- Against the market: long side 1.49% a year (Sharpe 0.61), short side 1.56% (Sharpe 0.63; positive = its names lagged the market); long share 49%. Raw: long 9.37%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 46% | 1.41% | 0.98 | 0.34 |
| high | 54% | 1.64% | 0.65 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.112% | -3.7% | 2249 |
| AVII@2004-01-02 | SRPT | -0.051% | -1.7% | 2224 |
| VRX@2004-01-02 | BHC | 0.050% | 1.6% | 2517 |
| PBCT@2007-05-14 | PBCT | 0.049% | 1.6% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.049% | 1.6% | 2006 |
| PTEN@2004-01-02 | PTEN | 0.046% | 1.5% | 2062 |
| CRZO@2004-01-02 |  | 0.046% | 1.5% | 2008 |
| AEOS@2004-01-02 | AEO | 0.046% | 1.5% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.045% | 1.5% | 2445 |
| TDSC@2004-01-02 | DDD | -0.044% | -1.4% | 1798 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00181 | 295.4% | 0.5359% | 1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00218 | 134.8% | -0.2940% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00294 | 95.2% | -0.2801% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00193 | 140.1% | 0.2707% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00111 | 199.7% | -0.2224% | -0.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00224 | 92.7% | -0.2081% | -0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00243 | -84.5% | 0.2051% | 0.7% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00179 | 108.0% | -0.1933% | -0.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00309 | -60.0% | 0.1854% | 0.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00209 | -86.4% | -0.1804% | -0.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.23 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **17,880**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
