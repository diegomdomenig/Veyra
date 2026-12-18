# r2_xs110_hf_pressure_in_funding_stress__main_t05

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (a) on OW46's main, the crowding term from S > 0.5.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.48** |
| Sharpe, gross, unsmoothed | 1.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.68 / 1.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.49 / 1.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 16% / 13% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 4.19 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 4.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.72 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.92% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.48 | 1.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.48 | 1.45 |
| residual Sharpe after momentum and reversal | 1.68 | 1.55 |
| Sharpe, gross, returns clipped at ±30% | 1.49 | 1.44 |
| rank IC x 100 | 0.37 | 0.36 |
| IC t-stat | 4.19 | 3.69 |
| P&L t-stat, gross, unsmoothed | 4.48 | 4.52 |
| Sharpe, gross, best-net half-life | 0.83 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.48 | **1.68** | 0.05 | -0.14 | 0.06 |
| unsmoothed (h0) | 1.48 | 1.68 | 0.05 | -0.14 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | 0.27 | 0.02 | -0.08 | 0.18 | 0.43 | 0.04 | 0.34 | -0.00 | -0.34 | -0.31 | -0.45 | -0.31 | 0.33 | 0.42 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.72 | 1.48 | -3.94% | 7.07% | 56.1% |
| 2 | -0.30 | 1.18 | -0.67% | 3.09% | 24.5% |
| 5 | -0.09 | 0.92 | -0.20% | 2.02% | 16.0% |
| 10 | 0.04 | 0.79 | 0.10% | 1.43% | 11.4% |
| 20 | 0.24 | 0.81 | 0.54% | 1.00% | 7.9% |
| 40 | 0.40 | 0.83 | 0.90% | 0.72% | 5.7% |
| 60 | 0.46 | 0.83 | 1.06% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.27 | 0.16 | 0.17 | 0.11 | 0.11 | 0.14 | 0.10 | 0.12 | 0.08 | 0.13 | 0.12 | 0.20 | 0.20 | 0.04 | 0.03 | 0.11 | 0.05 | -0.07 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 3.04 | -1.94 | 3.04 | -1.94 | 0.22 | -0.44 |
| 2013 | -0.31 | -1.01 | -6.93 | -1.01 | -6.93 | -0.57 | -1.17 |
| 2014 | 0.48 | 2.86 | -1.26 | 2.86 | -1.26 | 2.20 | 1.75 |
| 2015 | 0.66 | 1.31 | -1.69 | 1.31 | -1.69 | 1.02 | 0.77 |
| 2016 | 0.36 | 2.43 | -0.56 | 2.43 | -0.56 | -0.68 | -1.11 |
| 2017 | 0.30 | 2.03 | -1.52 | 2.03 | -1.52 | 1.50 | 1.09 |
| 2018 | 0.49 | 1.42 | -2.50 | 1.42 | -2.50 | 0.97 | 0.58 |
| 2019 | 0.81 | 2.44 | -1.08 | 2.44 | -1.08 | 1.59 | 1.13 |
| 2020 | 0.41 | 0.53 | -1.15 | 0.53 | -1.15 | 1.58 | 1.32 |
| 2021 | 0.30 | 0.87 | -2.30 | 0.87 | -2.30 | -0.20 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.48

- Top 1% of name-days: 62% of the gross P&L (16% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.49 (return a year 3.30% against 3.38%).
- Against the market: long side 2.20% a year (Sharpe 0.99), short side 1.17% (Sharpe 0.81; positive = its names lagged the market); long share 65%. Raw: long 10.00%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.02% | 0.80 | 0.36 |
| mid | 42% | 1.41% | 1.19 | 0.34 |
| high | 28% | 0.95% | 0.89 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.076% | 2.3% | 1574 |
| PCG@2004-01-02 | PCG | -0.057% | -1.7% | 2516 |
| ICPT@2012-10-11 | ICPT | 0.054% | 1.6% | 2006 |
| INCY@2004-01-02 | INCY | 0.052% | 1.5% | 2516 |
| AVII@2004-01-02 | SRPT | 0.052% | 1.5% | 2320 |
| EBIX@2004-01-02 | EBIX | 0.051% | 1.5% | 2516 |
| RUN@2015-08-05 | RUN | 0.050% | 1.5% | 1299 |
| IMMU@2004-01-02 |  | 0.049% | 1.5% | 916 |
| AERI@2013-10-25 | AERI | 0.048% | 1.4% | 1718 |
| AGIO@2013-07-24 | AGIO | 0.048% | 1.4% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00197 | 172.2% | 0.3385% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00221 | 151.2% | 0.3335% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00173 | 170.8% | 0.2947% | 0.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00281 | -89.9% | -0.2524% | -0.7% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00210 | 120.1% | -0.2517% | -0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00275 | -84.5% | -0.2325% | -0.7% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00190 | 119.6% | 0.2269% | 0.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00207 | 106.0% | 0.2197% | 0.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00291 | 71.9% | 0.2094% | 0.6% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00288 | 71.6% | 0.2064% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.37 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **73,019**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
