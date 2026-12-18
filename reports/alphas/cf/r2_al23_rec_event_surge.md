# r2_al23_rec_event_surge

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months (catalogue main).

Family AL, catalogue idea AL23; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.98 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.95 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 16% / 135% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 0.88 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.76 |
| Sharpe, net, traded one session later | 0.77 |
| Sharpe, net of the cost model ($100M) | 0.54 |
| annual return, net of 5 bps | 2.40% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.43% / 4.60% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 1.10 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.84 | 1.06 |
| residual Sharpe after momentum and reversal | 0.98 | 1.20 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 1.01 |
| rank IC x 100 | 0.38 | 0.08 |
| IC t-stat | 0.88 | 0.24 |
| P&L t-stat, gross, unsmoothed | 1.37 | 1.72 |
| Sharpe, gross, best-net half-life | 0.99 | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 | 0.91 |
| best-net half-life | 5 | 2 |
| style R² | 0.08 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.99 | **0.98** | 0.11 | -0.05 | 0.04 |
| unsmoothed (h0) | 0.84 | 0.82 | 0.10 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.05 | -0.05 | 0.04 | -0.05 | 0.20 | 0.06 | -0.06 | 0.03 | 0.03 | 0.01 | -0.13 | -0.02 | 0.04 | 0.08 | 0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.58 | 0.84 | 1.82% | 0.53% | 4.2% |
| 2 | 0.72 | 0.96 | 2.24% | 0.50% | 3.9% |
| 5 | 0.76 | 0.99 | 2.40% | 0.46% | 3.7% |
| 10 | 0.64 | 0.85 | 2.03% | 0.43% | 3.4% |
| 20 | 0.46 | 0.66 | 1.48% | 0.39% | 3.1% |
| 40 | 0.45 | 0.63 | 1.44% | 0.36% | 2.8% |
| 60 | 0.53 | 0.71 | 1.71% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.45 | 0.55 | 0.59 | 0.47 | 0.47 | 0.50 | 0.40 | 0.38 | 0.52 | 0.50 | 0.47 | 0.47 | 0.40 | 0.54 | 0.56 | 0.52 | 0.55 | 0.61 | 0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.94 | 0.93 | 0.69 | 1.13 | 0.86 | 0.93 | 0.69 |
| 2023 | -0.17 | 1.04 | 0.83 | 0.58 | 0.34 | 1.04 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.99

- Top 1% of name-days: 90% of the gross P&L (16% of the absolute contributions); top 10 names: 135%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 2.94% against 3.11%).
- Against the market: long side -1.43% a year (Sharpe -0.25), short side 4.60% (Sharpe 0.76; positive = its names lagged the market); long share -45%. Raw: long -0.51%, short 3.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.56% | 0.30 | 0.18 |
| mid | 39% | 1.22% | 0.69 | 0.23 |
| high | 43% | 1.33% | 0.65 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OM@2020-09-15 | OM | 1.119% | 35.9% | 147 |
| BIO@2004-01-02 | BIO | 0.772% | 24.8% | 501 |
| BAX@2004-01-02 | BAX | 0.626% | 20.1% | 501 |
| CAH@2004-01-02 | CAH | 0.626% | 20.1% | 501 |
| ICUI@2004-01-02 | ICUI | 0.625% | 20.1% | 501 |
| TFX@2004-01-02 | TFX | -0.480% | -15.4% | 501 |
| DG@2009-11-13 | DG | 0.471% | 15.1% | 501 |
| MMSI@2004-01-02 | MMSI | 0.462% | 14.8% | 501 |
| LMAT@2006-10-19 | LMAT | -0.426% | -13.7% | 501 |
| BSX@2004-01-02 | BSX | 0.419% | 13.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-10-13 | OM@2020-09-15 | OM | -0.01647 | -49.9% | 0.8223% | 13.3% |  |
| 2022-11-03 | TNDM@2013-11-14 | TNDM | -0.01712 | -28.4% | 0.4859% | 7.9% |  |
| 2023-05-23 | IART@2004-01-02 | IART | 0.02330 | -20.2% | -0.4704% | -7.6% |  |
| 2022-02-28 | VTRS@2020-11-17 | VTRS | -0.01903 | -24.3% | 0.4620% | 7.5% |  |
| 2023-03-08 | UNFI@2004-01-02 | UNFI | -0.01543 | -28.1% | 0.4327% | 7.0% |  |
| 2023-12-14 | APLS@2017-11-09 | APLS | -0.02185 | -17.0% | 0.3718% | 6.0% |  |
| 2023-11-07 | ICUI@2004-01-02 | ICUI | -0.02105 | -17.3% | 0.3644% | 5.9% |  |
| 2023-10-11 | OM@2020-09-15 | OM | -0.01660 | -21.2% | 0.3521% | 5.7% |  |
| 2023-05-09 | ICUI@2004-01-02 | ICUI | 0.02369 | 13.6% | 0.3232% | 5.2% |  |
| 2022-05-04 | RDYN@2006-06-28 | CSII | -0.02114 | -14.3% | 0.3013% | 4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 107% of the gross P&L (16% of the absolute contributions); top 10 names: 145%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.42% against 2.60%).
- Against the market: long side -1.68% a year (Sharpe -0.29), short side 4.38% (Sharpe 0.73; positive = its names lagged the market); long share -62%. Raw: long -0.80%, short 3.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.04% | 0.02 | 0.18 |
| mid | 51% | 1.33% | 0.74 | 0.23 |
| high | 47% | 1.23% | 0.60 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BIO@2004-01-02 | BIO | 1.037% | 39.9% | 501 |
| OM@2020-09-15 | OM | 1.010% | 38.9% | 147 |
| ICUI@2004-01-02 | ICUI | 0.761% | 29.3% | 501 |
| CAH@2004-01-02 | CAH | 0.677% | 26.1% | 501 |
| BAX@2004-01-02 | BAX | 0.613% | 23.6% | 501 |
| DG@2009-11-13 | DG | 0.527% | 20.3% | 501 |
| GE@2004-01-02 | GE | -0.430% | -16.6% | 501 |
| CNMD@2004-01-02 | CNMD | -0.420% | -16.2% | 501 |
| TFX@2004-01-02 | TFX | -0.408% | -15.7% | 501 |
| BSX@2004-01-02 | BSX | 0.406% | 15.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-10-13 | OM@2020-09-15 | OM | -0.01601 | -49.9% | 0.7991% | 15.5% |  |
| 2022-11-03 | TNDM@2013-11-14 | TNDM | -0.01725 | -28.4% | 0.4894% | 9.5% |  |
| 2023-05-23 | IART@2004-01-02 | IART | 0.02249 | -20.2% | -0.4541% | -8.8% |  |
| 2022-02-28 | VTRS@2020-11-17 | VTRS | -0.01843 | -24.3% | 0.4473% | 8.7% |  |
| 2023-11-07 | ICUI@2004-01-02 | ICUI | -0.02115 | -17.3% | 0.3662% | 7.1% |  |
| 2023-12-14 | APLS@2017-11-09 | APLS | -0.02037 | -17.0% | 0.3465% | 6.7% |  |
| 2023-10-11 | OM@2020-09-15 | OM | -0.01589 | -21.2% | 0.3369% | 6.5% |  |
| 2023-07-18 | MASI@2007-08-08 | MASI | -0.01628 | -20.0% | 0.3256% | 6.3% |  |
| 2023-05-09 | ICUI@2004-01-02 | ICUI | 0.02237 | 13.6% | 0.3052% | 5.9% |  |
| 2023-12-01 | APLS@2017-11-09 | APLS | -0.02077 | 14.3% | -0.2973% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.78 | 0.94 |

## Trials

Trials in this window, every evaluation counted: **1,828**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
