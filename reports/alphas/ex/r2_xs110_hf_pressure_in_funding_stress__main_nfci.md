# r2_xs110_hf_pressure_in_funding_stress__main_nfci

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (a) on OW46's main, S = z of the first-print NFCI.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.50** |
| Sharpe, gross, unsmoothed | 1.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.68 / 1.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.52 / 1.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 17% / 13% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 4.06 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 4.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.67 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 1.12% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 0.87% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.50 | 1.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.50 | 1.44 |
| residual Sharpe after momentum and reversal | 1.68 | 1.52 |
| Sharpe, gross, returns clipped at ±30% | 1.52 | 1.43 |
| rank IC x 100 | 0.39 | 0.36 |
| IC t-stat | 4.06 | 3.50 |
| P&L t-stat, gross, unsmoothed | 4.47 | 4.42 |
| Sharpe, gross, best-net half-life | 0.82 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.50 | **1.68** | 0.04 | -0.14 | 0.05 |
| unsmoothed (h0) | 1.50 | 1.68 | 0.04 | -0.14 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.02 | 0.29 | 0.01 | -0.06 | 0.22 | 0.44 | -0.04 | 0.35 | -0.00 | -0.36 | -0.30 | -0.45 | -0.31 | 0.34 | 0.45 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.67 | 1.50 | -3.94% | 7.23% | 57.4% |
| 2 | -0.34 | 1.14 | -0.77% | 3.11% | 24.7% |
| 5 | -0.20 | 0.82 | -0.44% | 2.01% | 16.0% |
| 10 | -0.07 | 0.69 | -0.15% | 1.42% | 11.3% |
| 20 | 0.17 | 0.73 | 0.37% | 1.00% | 7.9% |
| 40 | 0.39 | 0.81 | 0.91% | 0.72% | 5.7% |
| 60 | 0.46 | 0.82 | 1.12% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.24 | 0.13 | 0.09 | 0.05 | 0.05 | 0.09 | 0.06 | 0.07 | 0.03 | 0.12 | 0.07 | 0.18 | 0.23 | 0.07 | -0.01 | 0.09 | 0.06 | -0.06 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 3.03 | -1.95 | 3.03 | -1.95 | 0.50 | -0.14 |
| 2013 | -0.28 | -0.87 | -6.62 | -0.87 | -6.62 | -0.32 | -0.90 |
| 2014 | 0.39 | 2.92 | -1.10 | 2.92 | -1.10 | 2.15 | 1.72 |
| 2015 | 0.92 | 1.85 | -1.24 | 1.85 | -1.24 | 0.88 | 0.64 |
| 2016 | 0.42 | 2.41 | -0.53 | 2.41 | -0.53 | -0.69 | -1.11 |
| 2017 | 0.35 | 2.10 | -1.44 | 2.10 | -1.44 | 1.39 | 0.99 |
| 2018 | 0.64 | 1.93 | -2.16 | 1.93 | -2.16 | 0.98 | 0.63 |
| 2019 | 0.80 | 2.49 | -0.74 | 2.49 | -0.74 | 1.54 | 1.09 |
| 2020 | 0.20 | -0.01 | -1.74 | -0.01 | -1.74 | 1.54 | 1.30 |
| 2021 | 0.25 | 0.83 | -2.32 | 0.83 | -2.32 | -0.22 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.50

- Top 1% of name-days: 64% of the gross P&L (17% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.52 (return a year 3.45% against 3.54%).
- Against the market: long side 2.48% a year (Sharpe 1.08), short side 1.05% (Sharpe 0.71; positive = its names lagged the market); long share 70%. Raw: long 10.06%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.13% | 0.89 | 0.36 |
| mid | 40% | 1.41% | 1.14 | 0.34 |
| high | 28% | 0.99% | 0.89 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.083% | 2.3% | 1573 |
| ANAC@2010-11-24 |  | 0.080% | 2.3% | 557 |
| PCG@2004-01-02 | PCG | -0.063% | -1.8% | 2513 |
| INCY@2004-01-02 | INCY | 0.058% | 1.6% | 2513 |
| RUN@2015-08-05 | RUN | 0.055% | 1.6% | 1294 |
| IMMU@2004-01-02 |  | 0.052% | 1.5% | 915 |
| ICPT@2012-10-11 | ICPT | 0.052% | 1.5% | 2003 |
| EBIX@2004-01-02 | EBIX | 0.049% | 1.4% | 2513 |
| TRGP@2010-12-07 | TRGP | 0.048% | 1.4% | 2513 |
| AERI@2013-10-25 | AERI | 0.048% | 1.3% | 1720 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.01054 | 55.9% | 0.5893% | 1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00197 | 172.2% | 0.3385% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00221 | 151.2% | 0.3335% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00175 | 170.8% | 0.2989% | 0.8% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | 0.00582 | 45.1% | 0.2620% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00210 | 120.1% | -0.2517% | -0.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00269 | -89.9% | -0.2414% | -0.7% | yes |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00434 | 55.3% | 0.2398% | 0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00277 | -84.5% | -0.2338% | -0.7% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00190 | 119.6% | 0.2269% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.37 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **73,005**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
