# r2_xs110_hf_pressure_in_funding_stress__main_vix

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (a) on OW46's main, S = z of the VIX level alone.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.51** |
| Sharpe, gross, unsmoothed | 1.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.71 / 1.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.52 / 1.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 17% / 12% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.24 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 4.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.68 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.85% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.51 | 1.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.51 | 1.49 |
| residual Sharpe after momentum and reversal | 1.71 | 1.60 |
| Sharpe, gross, returns clipped at ±30% | 1.52 | 1.48 |
| rank IC x 100 | 0.39 | 0.38 |
| IC t-stat | 4.24 | 3.80 |
| P&L t-stat, gross, unsmoothed | 4.57 | 4.69 |
| Sharpe, gross, best-net half-life | 0.80 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.51 | **1.71** | 0.05 | -0.14 | 0.06 |
| unsmoothed (h0) | 1.51 | 1.71 | 0.05 | -0.14 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | 0.28 | 0.03 | -0.08 | 0.18 | 0.43 | 0.03 | 0.34 | 0.00 | -0.35 | -0.31 | -0.45 | -0.31 | 0.33 | 0.43 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.68 | 1.51 | -3.90% | 7.14% | 56.6% |
| 2 | -0.28 | 1.20 | -0.62% | 3.10% | 24.6% |
| 5 | -0.09 | 0.92 | -0.19% | 2.02% | 16.1% |
| 10 | 0.03 | 0.78 | 0.08% | 1.43% | 11.4% |
| 20 | 0.24 | 0.81 | 0.54% | 1.00% | 8.0% |
| 40 | 0.38 | 0.81 | 0.85% | 0.72% | 5.7% |
| 60 | 0.43 | 0.80 | 1.00% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.26 | 0.15 | 0.15 | 0.13 | 0.11 | 0.12 | 0.12 | 0.08 | 0.07 | 0.12 | 0.10 | 0.18 | 0.21 | 0.03 | 0.02 | 0.11 | 0.05 | -0.08 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 3.03 | -1.95 | 3.03 | -1.95 | 0.08 | -0.57 |
| 2013 | -0.26 | -0.91 | -6.72 | -0.91 | -6.72 | -0.53 | -1.13 |
| 2014 | 0.41 | 2.79 | -1.29 | 2.79 | -1.29 | 2.15 | 1.70 |
| 2015 | 0.76 | 1.49 | -1.55 | 1.49 | -1.55 | 1.01 | 0.76 |
| 2016 | 0.34 | 2.44 | -0.56 | 2.44 | -0.56 | -0.72 | -1.16 |
| 2017 | 0.32 | 2.07 | -1.48 | 2.07 | -1.48 | 1.46 | 1.05 |
| 2018 | 0.62 | 1.41 | -2.62 | 1.41 | -2.62 | 0.96 | 0.58 |
| 2019 | 0.81 | 2.55 | -0.79 | 2.55 | -0.79 | 1.49 | 1.04 |
| 2020 | 0.39 | 0.49 | -1.19 | 0.49 | -1.19 | 1.57 | 1.31 |
| 2021 | 0.27 | 0.86 | -2.33 | 0.86 | -2.33 | -0.22 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.51

- Top 1% of name-days: 63% of the gross P&L (17% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.52 (return a year 3.41% against 3.49%).
- Against the market: long side 2.29% a year (Sharpe 1.02), short side 1.19% (Sharpe 0.82; positive = its names lagged the market); long share 66%. Raw: long 10.09%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.08% | 0.85 | 0.36 |
| mid | 41% | 1.43% | 1.19 | 0.34 |
| high | 28% | 0.98% | 0.91 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.077% | 2.2% | 1571 |
| PCG@2004-01-02 | PCG | -0.059% | -1.7% | 2516 |
| ICPT@2012-10-11 | ICPT | 0.056% | 1.6% | 2006 |
| AVII@2004-01-02 | SRPT | 0.053% | 1.5% | 2320 |
| INCY@2004-01-02 | INCY | 0.053% | 1.5% | 2516 |
| RUN@2015-08-05 | RUN | 0.051% | 1.5% | 1297 |
| EBIX@2004-01-02 | EBIX | 0.051% | 1.5% | 2516 |
| IMMU@2004-01-02 |  | 0.051% | 1.5% | 916 |
| AGIO@2013-07-24 | AGIO | 0.049% | 1.4% | 1867 |
| ITMN@2004-01-02 |  | 0.047% | 1.4% | 689 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00197 | 172.2% | 0.3385% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00221 | 151.2% | 0.3335% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00175 | 170.8% | 0.2989% | 0.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00298 | -89.9% | -0.2681% | -0.8% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00210 | 120.1% | -0.2517% | -0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00277 | -84.5% | -0.2338% | -0.7% | yes |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | 0.00512 | 45.1% | 0.2307% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00190 | 119.6% | 0.2269% | 0.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00207 | 106.0% | 0.2197% | 0.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00291 | 71.9% | 0.2094% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.39 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **73,117**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
