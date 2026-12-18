# r2_xs110_hf_pressure_in_funding_stress__main

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (a) with OW46's main as P (all HF advisers, winning holders, w = 10).

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.44** |
| Sharpe, gross, unsmoothed | 1.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.64 / 1.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.45 / 1.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 17% / 13% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 4.06 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 4.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.75 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.86% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.44 | 1.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.44 | 1.41 |
| residual Sharpe after momentum and reversal | 1.64 | 1.51 |
| Sharpe, gross, returns clipped at ±30% | 1.45 | 1.39 |
| rank IC x 100 | 0.36 | 0.33 |
| IC t-stat | 4.06 | 3.37 |
| P&L t-stat, gross, unsmoothed | 4.37 | 4.38 |
| Sharpe, gross, best-net half-life | 0.81 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.44 | **1.64** | 0.05 | -0.14 | 0.06 |
| unsmoothed (h0) | 1.44 | 1.64 | 0.05 | -0.14 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | 0.28 | 0.03 | -0.08 | 0.18 | 0.44 | 0.03 | 0.35 | -0.00 | -0.35 | -0.31 | -0.46 | -0.31 | 0.34 | 0.44 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.75 | 1.44 | -4.08% | 7.17% | 56.9% |
| 2 | -0.30 | 1.18 | -0.68% | 3.11% | 24.7% |
| 5 | -0.11 | 0.90 | -0.24% | 2.03% | 16.1% |
| 10 | 0.01 | 0.76 | 0.03% | 1.44% | 11.4% |
| 20 | 0.23 | 0.79 | 0.52% | 1.01% | 8.0% |
| 40 | 0.38 | 0.81 | 0.87% | 0.72% | 5.7% |
| 60 | 0.44 | 0.81 | 1.05% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.26 | 0.17 | 0.16 | 0.12 | 0.09 | 0.11 | 0.09 | 0.09 | 0.06 | 0.12 | 0.12 | 0.18 | 0.20 | 0.03 | 0.00 | 0.10 | 0.05 | -0.08 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 3.03 | -1.95 | 3.03 | -1.95 | 0.30 | -0.35 |
| 2013 | -0.28 | -0.90 | -6.74 | -0.90 | -6.74 | -0.45 | -1.05 |
| 2014 | 0.39 | 2.87 | -1.19 | 2.87 | -1.19 | 2.23 | 1.79 |
| 2015 | 0.64 | 1.12 | -1.90 | 1.12 | -1.90 | 1.02 | 0.78 |
| 2016 | 0.34 | 2.36 | -0.66 | 2.36 | -0.66 | -0.84 | -1.27 |
| 2017 | 0.33 | 2.08 | -1.47 | 2.08 | -1.47 | 1.51 | 1.10 |
| 2018 | 0.60 | 1.41 | -2.60 | 1.41 | -2.60 | 0.95 | 0.57 |
| 2019 | 0.70 | 2.33 | -1.10 | 2.33 | -1.10 | 1.53 | 1.08 |
| 2020 | 0.40 | 0.50 | -1.18 | 0.50 | -1.18 | 1.52 | 1.27 |
| 2021 | 0.29 | 0.83 | -2.35 | 0.83 | -2.35 | -0.22 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.44

- Top 1% of name-days: 66% of the gross P&L (17% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.45 (return a year 3.26% against 3.34%).
- Against the market: long side 2.21% a year (Sharpe 0.98), short side 1.13% (Sharpe 0.77; positive = its names lagged the market); long share 66%. Raw: long 10.01%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.08% | 0.84 | 0.36 |
| mid | 41% | 1.36% | 1.13 | 0.34 |
| high | 27% | 0.90% | 0.84 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.077% | 2.3% | 1570 |
| PCG@2004-01-02 | PCG | -0.062% | -1.8% | 2516 |
| ICPT@2012-10-11 | ICPT | 0.056% | 1.7% | 2006 |
| AVII@2004-01-02 | SRPT | 0.054% | 1.6% | 2320 |
| INCY@2004-01-02 | INCY | 0.053% | 1.6% | 2516 |
| EBIX@2004-01-02 | EBIX | 0.052% | 1.6% | 2516 |
| IMMU@2004-01-02 |  | 0.052% | 1.6% | 916 |
| RUN@2015-08-05 | RUN | 0.052% | 1.5% | 1297 |
| AGIO@2013-07-24 | AGIO | 0.050% | 1.5% | 1867 |
| ITMN@2004-01-02 |  | 0.047% | 1.4% | 689 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00197 | 172.2% | 0.3385% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00221 | 151.2% | 0.3335% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00175 | 170.8% | 0.2989% | 0.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00296 | -89.9% | -0.2659% | -0.8% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00210 | 120.1% | -0.2517% | -0.8% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | 0.00521 | 45.1% | 0.2346% | 0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00277 | -84.5% | -0.2338% | -0.7% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00190 | 119.6% | 0.2269% | 0.7% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00409 | 55.3% | 0.2262% | 0.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00207 | 106.0% | 0.2197% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.36 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **71,962**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
