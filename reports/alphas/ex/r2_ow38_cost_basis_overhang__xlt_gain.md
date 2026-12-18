# r2_ow38_cost_basis_overhang__xlt_gain

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xlt, gain side only.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.28 / 1.16 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.30 / 1.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 147% / 15% / 19% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.49 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 44% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.59 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.72 |
| Sharpe, net, traded one session later | 0.87 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 0.28% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 1.45 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.26 | 1.34 |
| residual Sharpe after momentum and reversal | 1.28 | 1.37 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 1.41 |
| rank IC x 100 | 0.20 | 0.30 |
| IC t-stat | 2.49 | 3.61 |
| P&L t-stat, gross, unsmoothed | 3.59 | 4.01 |
| Sharpe, gross, best-net half-life | 1.31 | 1.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.86 | 1.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.08 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.32 | **1.28** | -0.05 | 0.07 | 0.06 |
| unsmoothed (h0) | 1.26 | 1.16 | -0.05 | 0.12 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | 0.05 | 0.01 | -0.06 | -0.01 | -0.19 | -0.03 | -0.08 | -0.07 | -0.09 | -0.02 | -0.01 | 0.01 | -0.04 | 0.08 | 1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 1.26 | 0.40% | 1.30% | 10.3% |
| 2 | 0.72 | 1.32 | 1.06% | 0.63% | 5.0% |
| 5 | 0.82 | 1.32 | 1.16% | 0.46% | 3.6% |
| 10 | 0.86 | 1.31 | 1.19% | 0.38% | 3.0% |
| 20 | 0.85 | 1.28 | 1.16% | 0.33% | 2.6% |
| 40 | 0.78 | 1.18 | 1.04% | 0.29% | 2.3% |
| 60 | 0.72 | 1.12 | 0.96% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.22 | 0.23 | 0.23 | 0.23 | 0.23 | 0.24 | 0.23 | 0.23 | 0.23 | 0.22 | 0.23 | 0.23 | 0.25 | 0.26 | 0.27 | 0.27 | 0.27 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.52 | -0.15 | 0.68 | -0.41 | 0.54 | 0.04 |
| 2013 | 0.11 | 0.72 | -0.01 | 0.61 | -0.65 | 0.44 | -0.10 |
| 2014 | 0.55 | 2.44 | 1.65 | 2.21 | 0.82 | 2.46 | 1.92 |
| 2015 | 0.21 | 0.21 | -0.49 | 0.16 | -1.05 | 0.91 | 0.39 |
| 2016 | -0.25 | 2.06 | 1.47 | 1.85 | 0.82 | 2.00 | 1.57 |
| 2017 | -0.32 | 0.24 | -0.43 | -0.21 | -1.38 | 0.52 | 0.05 |
| 2018 | -0.05 | 0.34 | -0.38 | 0.26 | -0.98 | 0.54 | 0.02 |
| 2019 | 0.10 | 0.19 | -0.48 | 0.21 | -0.99 | 0.16 | -0.31 |
| 2020 | 0.45 | 2.87 | 2.43 | 3.09 | 2.43 | 2.17 | 1.79 |
| 2021 | 0.93 | 2.29 | 1.83 | 2.00 | 1.20 | 2.54 | 2.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.32

- Top 1% of name-days: 147% of the gross P&L (15% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 1.81% against 1.94%).
- Against the market: long side 1.74% a year (Sharpe 1.20), short side 0.20% (Sharpe 0.24; positive = its names lagged the market); long share 90%. Raw: long 9.61%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.35% | 0.34 | 0.33 |
| mid | 42% | 0.81% | 0.87 | 0.33 |
| high | 41% | 0.79% | 0.95 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.071% | 3.7% | 2517 |
| CWEI@2004-01-02 |  | 0.070% | 3.6% | 1340 |
| SPWRA@2008-09-30 | SPWR | 0.061% | 3.2% | 2331 |
| NFLX@2004-01-02 | NFLX | 0.059% | 3.1% | 2517 |
| GME@2004-01-02 | GME | 0.059% | 3.0% | 2285 |
| SVU@2004-01-02 |  | 0.051% | 2.7% | 1217 |
| SDRL@2010-04-15 | SDRL | -0.050% | -2.6% | 828 |
| WLT@2004-01-02 | WLT | -0.049% | -2.5% | 670 |
| SM@2004-01-02 | SM | 0.045% | 2.3% | 2307 |
| ATRO@2004-01-02 | ATRO | 0.045% | 2.3% | 1890 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00246 | 199.7% | 0.4920% | 2.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00256 | 130.0% | 0.3322% | 1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00214 | 146.0% | 0.3124% | 1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00233 | 112.2% | 0.2613% | 1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00233 | 108.0% | 0.2517% | 1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00244 | -89.9% | -0.2195% | -1.1% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00168 | 121.7% | 0.2040% | 1.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00202 | 95.9% | 0.1942% | 1.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00220 | 87.7% | 0.1932% | 1.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00252 | 73.9% | 0.1860% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.26

- Top 1% of name-days: 149% of the gross P&L (15% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 1.78% against 1.95%).
- Against the market: long side 1.83% a year (Sharpe 1.17), short side 0.12% (Sharpe 0.13; positive = its names lagged the market); long share 94%. Raw: long 9.72%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.35% | 0.34 | 0.33 |
| mid | 42% | 0.81% | 0.85 | 0.33 |
| high | 40% | 0.79% | 0.93 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.081% | 4.1% | 2517 |
| CWEI@2004-01-02 |  | 0.071% | 3.7% | 1337 |
| SPWRA@2008-09-30 | SPWR | 0.066% | 3.4% | 2331 |
| NFLX@2004-01-02 | NFLX | 0.059% | 3.0% | 2517 |
| GME@2004-01-02 | GME | 0.052% | 2.7% | 2285 |
| ADS@2004-01-02 | ADS | 0.052% | 2.7% | 2517 |
| MDP@2004-01-02 |  | 0.051% | 2.6% | 2498 |
| WLT@2004-01-02 | WLT | -0.050% | -2.6% | 670 |
| SDRL@2010-04-15 | SDRL | -0.049% | -2.5% | 828 |
| SVU@2004-01-02 |  | 0.049% | 2.5% | 1213 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00249 | 199.7% | 0.4977% | 2.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00248 | 130.0% | 0.3225% | 1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00196 | 146.0% | 0.2863% | 1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00232 | 112.2% | 0.2600% | 1.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00230 | 108.0% | 0.2484% | 1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00239 | -89.9% | -0.2150% | -1.1% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00168 | 121.7% | 0.2043% | 1.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00220 | 87.7% | 0.1927% | 1.0% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00270 | -69.4% | -0.1870% | -1.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00249 | 73.9% | 0.1840% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.09 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **37,018**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
