# r2_xs110_hf_pressure_in_funding_stress__main_baa

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (a) on OW46's main, S = z of the 21-session change in BAA10Y alone.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.49** |
| Sharpe, gross, unsmoothed | 1.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.68 / 1.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.50 / 1.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 17% / 10% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 4.13 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 4.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.72 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.81% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.49 | 1.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.49 | 1.44 |
| residual Sharpe after momentum and reversal | 1.68 | 1.54 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.43 |
| rank IC x 100 | 0.37 | 0.34 |
| IC t-stat | 4.13 | 3.41 |
| P&L t-stat, gross, unsmoothed | 4.50 | 4.56 |
| Sharpe, gross, best-net half-life | 0.77 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.49 | **1.68** | 0.05 | -0.14 | 0.06 |
| unsmoothed (h0) | 1.49 | 1.68 | 0.05 | -0.14 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.00 | 0.28 | 0.03 | -0.08 | 0.19 | 0.45 | 0.02 | 0.36 | -0.01 | -0.36 | -0.32 | -0.46 | -0.32 | 0.34 | 0.46 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.72 | 1.49 | -4.03% | 7.26% | 57.6% |
| 2 | -0.36 | 1.12 | -0.82% | 3.14% | 24.9% |
| 5 | -0.23 | 0.78 | -0.52% | 2.04% | 16.2% |
| 10 | -0.12 | 0.62 | -0.27% | 1.44% | 11.4% |
| 20 | 0.12 | 0.67 | 0.28% | 1.00% | 8.0% |
| 40 | 0.33 | 0.75 | 0.78% | 0.72% | 5.7% |
| 60 | 0.42 | 0.77 | 1.00% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.23 | 0.14 | 0.11 | 0.07 | 0.05 | 0.08 | 0.03 | 0.08 | 0.04 | 0.10 | 0.10 | 0.17 | 0.16 | 0.01 | -0.03 | 0.06 | 0.05 | -0.07 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 3.07 | -1.93 | 3.07 | -1.93 | 0.48 | -0.18 |
| 2013 | -0.28 | -0.90 | -6.69 | -0.90 | -6.69 | -0.35 | -0.95 |
| 2014 | 0.45 | 2.92 | -1.17 | 2.92 | -1.17 | 2.42 | 2.00 |
| 2015 | 0.76 | 1.62 | -1.29 | 1.62 | -1.29 | 1.00 | 0.77 |
| 2016 | 0.27 | 2.06 | -1.04 | 2.06 | -1.04 | -1.38 | -1.75 |
| 2017 | 0.34 | 2.11 | -1.43 | 2.11 | -1.43 | 1.55 | 1.15 |
| 2018 | 0.54 | 1.65 | -2.53 | 1.65 | -2.53 | 0.90 | 0.54 |
| 2019 | 0.72 | 2.28 | -1.17 | 2.28 | -1.17 | 1.57 | 1.13 |
| 2020 | 0.40 | 0.51 | -1.17 | 0.51 | -1.17 | 1.56 | 1.30 |
| 2021 | 0.27 | 0.78 | -2.37 | 0.78 | -2.37 | -0.28 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.49

- Top 1% of name-days: 73% of the gross P&L (17% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 3.39% against 3.48%).
- Against the market: long side 2.34% a year (Sharpe 1.02), short side 1.13% (Sharpe 0.76; positive = its names lagged the market); long share 67%. Raw: long 10.66%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.11% | 0.85 | 0.36 |
| mid | 39% | 1.36% | 1.13 | 0.34 |
| high | 29% | 1.01% | 0.93 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.079% | 2.3% | 1565 |
| PCG@2004-01-02 | PCG | -0.058% | -1.7% | 2510 |
| RUN@2015-08-05 | RUN | 0.056% | 1.6% | 1294 |
| AVII@2004-01-02 | SRPT | 0.054% | 1.6% | 2314 |
| IMMU@2004-01-02 |  | 0.053% | 1.5% | 915 |
| INCY@2004-01-02 | INCY | 0.052% | 1.5% | 2510 |
| ICPT@2012-10-11 | ICPT | 0.051% | 1.5% | 2000 |
| EBIX@2004-01-02 | EBIX | 0.051% | 1.5% | 2510 |
| TRGP@2010-12-07 | TRGP | 0.050% | 1.4% | 2510 |
| AEGR@2010-10-22 | AEGR | -0.050% | -1.4% | 807 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00197 | 172.2% | 0.3385% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00221 | 151.2% | 0.3335% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00175 | 170.8% | 0.2989% | 0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00210 | 120.1% | -0.2517% | -0.7% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00453 | 55.3% | 0.2504% | 0.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00273 | -89.9% | -0.2453% | -0.7% | yes |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | 0.00525 | 45.1% | 0.2366% | 0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00277 | -84.5% | -0.2338% | -0.7% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00187 | 119.6% | 0.2242% | 0.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00207 | 106.0% | 0.2197% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.36 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **73,131**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
