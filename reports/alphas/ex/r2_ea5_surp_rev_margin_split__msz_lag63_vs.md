# r2_ea5_surp_rev_margin_split__msz_lag63_vs

EA5 own-scaled margin surprise in percent (msz) of the release 63 sessions earlier, held 63 sessions from then (fixed delay, not anchored at the next release), inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.82 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.78 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 12% / 28% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 4.48 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 4.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.68 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.68 |
| residual Sharpe after momentum and reversal | 0.82 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.68 |
| rank IC x 100 | 0.24 | 0.27 |
| IC t-stat | 4.48 | 4.23 |
| P&L t-stat, gross, unsmoothed | 2.33 | 2.08 |
| Sharpe, gross, best-net half-life | 0.82 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.15 |
| best-net half-life | 60 | 40 |
| style R² | 0.25 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.82 | **0.82** | 0.11 | -0.03 | 0.25 |
| unsmoothed (h0) | 0.78 | 0.73 | 0.08 | -0.01 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | 0.04 | 0.03 | 0.02 | -0.04 | 0.44 | 0.07 | 0.22 | 0.10 | -0.28 | -0.23 | -0.15 | -0.18 | 0.15 | 0.25 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.78 | -0.20% | 0.68% | 5.4% |
| 2 | -0.04 | 0.77 | -0.03% | 0.51% | 4.1% |
| 5 | -0.00 | 0.72 | -0.00% | 0.45% | 3.6% |
| 10 | 0.05 | 0.72 | 0.05% | 0.41% | 3.2% |
| 20 | 0.15 | 0.76 | 0.14% | 0.37% | 2.9% |
| 40 | 0.26 | 0.82 | 0.25% | 0.33% | 2.7% |
| 60 | 0.29 | 0.82 | 0.29% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.25 | 0.24 | 0.24 | 0.23 | 0.22 | 0.21 | 0.22 | 0.21 | 0.21 | 0.20 | 0.20 | 0.19 | 0.20 | 0.21 | 0.21 | 0.20 | 0.20 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.15 | 1.41 | 1.03 | 1.30 | 0.66 | 1.41 | 1.03 |
| 2014 | 0.06 | -0.14 | -0.82 | 0.26 | -0.98 | -0.14 | -0.82 |
| 2015 | 0.19 | 1.12 | 0.55 | 0.27 | -0.90 | 1.12 | 0.55 |
| 2016 | 0.07 | -0.37 | -0.97 | -0.26 | -1.38 | -0.37 | -0.97 |
| 2017 | 0.42 | 1.76 | 1.05 | 1.55 | 0.16 | 1.76 | 1.05 |
| 2018 | 0.46 | 1.66 | 1.06 | 1.64 | 0.47 | 1.66 | 1.06 |
| 2019 | 0.20 | 0.30 | -0.26 | -0.27 | -1.39 | 0.30 | -0.26 |
| 2020 | 0.24 | 0.90 | 0.42 | 0.92 | 0.07 | 0.90 | 0.42 |
| 2021 | 0.37 | 1.27 | 0.73 | 2.08 | 0.97 | 1.27 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.82

- Top 1% of name-days: 10% of the gross P&L (12% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 0.77% against 0.81%).
- Against the market: long side 0.98% a year (Sharpe 0.53), short side -0.17% (Sharpe -0.10; positive = its names lagged the market); long share 122%. Raw: long 6.78%, short -5.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.21% | 0.38 | 0.22 |
| mid | 46% | 0.37% | 0.55 | 0.27 |
| high | 28% | 0.23% | 0.36 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALOG@2004-01-02 |  | 0.084% | 10.4% | 1201 |
| CONN@2004-01-02 | CONN | 0.064% | 7.9% | 1639 |
| FO@2004-01-02 |  | 0.044% | 5.4% | 172 |
| CMTL@2004-01-02 | CMTL | 0.040% | 4.9% | 2082 |
| STZ@2004-01-02 | STZ | -0.039% | -4.9% | 2078 |
| APOL@2004-01-02 |  | 0.039% | 4.8% | 863 |
| SHLM@2004-01-02 |  | -0.032% | -4.0% | 1236 |
| TSS@2004-01-02 |  | -0.032% | -4.0% | 1495 |
| CRL@2004-01-02 | CRL | 0.032% | 3.9% | 2057 |
| STMP@2004-01-02 |  | 0.030% | 3.7% | 2015 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-23 | APOL@2004-01-02 | APOL | 0.01266 | 28.0% | 0.3544% | 4.4% |  |
| 2013-10-10 | CONN@2004-01-02 | CONN | 0.02951 | 8.8% | 0.2601% | 3.2% |  |
| 2013-10-10 | SJM@2004-01-02 | SJM | 0.10421 | 2.0% | 0.2127% | 2.6% |  |
| 2013-10-10 | ADBE@2004-01-02 | ADBE | 0.06017 | 3.5% | 0.2087% | 2.6% |  |
| 2013-10-04 | VRNT@2004-01-02 | VRNT | -0.08410 | 2.4% | -0.1995% | -2.5% |  |
| 2013-10-08 | VRNT@2004-01-02 | VRNT | -0.08136 | -2.4% | 0.1987% | 2.5% |  |
| 2013-10-10 | GIS@2004-01-02 | GIS | -0.11670 | 1.6% | -0.1885% | -2.3% |  |
| 2013-10-04 | CMTL@2004-01-02 | CMTL | 0.02670 | 7.0% | 0.1862% | 2.3% |  |
| 2013-10-15 | ESL@2004-01-02 | ESL | -0.06058 | -3.0% | 0.1807% | 2.2% |  |
| 2013-10-16 | GIS@2004-01-02 | GIS | -0.09784 | 1.8% | -0.1756% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: -0% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 0.67% against 0.69%).
- Against the market: long side 0.77% a year (Sharpe 0.41), short side -0.09% (Sharpe -0.05; positive = its names lagged the market); long share 114%. Raw: long 6.58%, short -5.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.33% | 0.62 | 0.22 |
| mid | 52% | 0.36% | 0.53 | 0.27 |
| high | -0% | -0.00% | -0.00 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.069% | 9.9% | 1104 |
| ALOG@2004-01-02 |  | 0.058% | 8.4% | 1097 |
| ALGN@2004-01-02 | ALGN | 0.049% | 7.1% | 1960 |
| STZ@2004-01-02 | STZ | -0.049% | -7.1% | 1849 |
| FO@2004-01-02 |  | 0.041% | 5.8% | 165 |
| SHLM@2004-01-02 |  | -0.038% | -5.5% | 1088 |
| SCH@2004-01-02 | SCHW | -0.034% | -4.9% | 2051 |
| WDFC@2004-01-02 | WDFC | 0.031% | 4.5% | 1941 |
| CRL@2004-01-02 | CRL | 0.029% | 4.2% | 1995 |
| LULU@2007-07-30 | LULU | -0.029% | -4.1% | 1952 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | ALGN@2004-01-02 | ALGN | 0.01708 | 26.2% | 0.4482% | 6.5% |  |
| 2013-10-10 | CONN@2004-01-02 | CONN | 0.03184 | 8.8% | 0.2806% | 4.0% |  |
| 2013-10-03 | STZ@2004-01-02 | STZ | -0.08451 | 3.2% | -0.2741% | -4.0% |  |
| 2013-10-04 | STZ@2004-01-02 | STZ | -0.08613 | 3.0% | -0.2606% | -3.8% |  |
| 2013-10-18 | GOOG@2004-08-19 | GOOG | -0.01617 | 13.8% | -0.2231% | -3.2% |  |
| 2013-10-04 | CONN@2004-01-02 | CONN | 0.03232 | 6.1% | 0.1985% | 2.9% |  |
| 2013-10-04 | VRNT@2004-01-02 | VRNT | -0.07514 | 2.4% | -0.1782% | -2.6% |  |
| 2013-10-08 | VRNT@2004-01-02 | VRNT | -0.06492 | -2.4% | 0.1585% | 2.3% |  |
| 2013-10-10 | ADBE@2004-01-02 | ADBE | 0.04517 | 3.5% | 0.1566% | 2.3% |  |
| 2013-10-04 | CMTL@2004-01-02 | CMTL | 0.02186 | 7.0% | 0.1524% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.25 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **41,134**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
