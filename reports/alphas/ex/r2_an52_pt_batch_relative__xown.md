# r2_an52_pt_batch_relative__xown

As main with the stock's own 42-session log return through t-1 regressed out per session over the live names.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.38 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.54 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 31% / -16% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 2.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.67 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.31 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.23 | 0.15 |
| residual Sharpe after momentum and reversal | 0.38 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.39 |
| rank IC x 100 | 0.09 | 0.04 |
| IC t-stat | 1.59 | 0.71 |
| P&L t-stat, gross, unsmoothed | 0.67 | 0.49 |
| Sharpe, gross, best-net half-life | 0.43 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.16 |
| best-net half-life | 20 | 20 |
| style R² | 0.09 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.44 | **0.38** | 0.20 | -0.02 | 0.06 |
| unsmoothed (h0) | 0.23 | 0.13 | 0.18 | 0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.02 | 0.03 | -0.02 | -0.05 | 0.26 | 0.03 | 0.16 | 0.05 | -0.15 | -0.15 | -0.12 | -0.09 | 0.09 | 0.09 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.23 | -0.51% | 1.14% | 9.1% |
| 2 | 0.06 | 0.31 | 0.23% | 0.79% | 6.2% |
| 5 | 0.21 | 0.42 | 0.79% | 0.64% | 5.1% |
| 10 | 0.25 | 0.44 | 0.92% | 0.53% | 4.2% |
| 20 | 0.26 | 0.43 | 0.86% | 0.42% | 3.3% |
| 40 | 0.21 | 0.37 | 0.68% | 0.35% | 2.8% |
| 60 | 0.25 | 0.41 | 0.80% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.10 | 0.09 | 0.10 | 0.10 | 0.08 | 0.06 | 0.06 | 0.08 | 0.10 | 0.07 | 0.09 | 0.09 | 0.07 | 0.09 | 0.09 | 0.07 | 0.14 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.50 | 0.21 | 0.37 | -0.20 | 0.37 | 0.11 |
| 2013 | -0.06 | -0.54 | -0.73 | -0.37 | -0.86 | -0.24 | -0.45 |
| 2014 | 0.33 | 0.84 | 0.75 | 0.14 | -0.03 | 0.59 | 0.50 |
| 2015 | -0.98 | 1.44 | 1.37 | -1.14 | -1.21 | 1.15 | 1.07 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.14 | -0.11 | -0.39 | -0.13 | -0.57 | 0.27 | 0.03 |
| 2019 | -0.01 | 0.42 | 0.14 | 0.93 | 0.43 | 0.25 | 0.01 |
| 2020 | 0.23 | 1.57 | 1.22 | 1.66 | 1.03 | 1.26 | 0.96 |
| 2021 | 0.26 | -0.13 | -0.52 | 0.02 | -0.69 | 0.02 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.44

- Top 1% of name-days: 56% of the gross P&L (31% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.78% against 1.60%).
- Against the market: long side 0.97% a year (Sharpe 0.20), short side 0.59% (Sharpe 0.11; positive = its names lagged the market); long share 62%. Raw: long 7.31%, short -5.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.19% | 0.08 | 0.05 |
| mid | 35% | 0.56% | 0.22 | 0.15 |
| high | 53% | 0.85% | 0.37 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LEAP@2005-06-29 |  | -0.558% | -34.9% | 363 |
| NOG@2008-03-26 | NOG | -0.487% | -30.5% | 92 |
| SYRG@2011-07-27 | SYRG | 0.459% | 28.7% | 92 |
| TWTR@2013-11-07 | TWTR | 0.332% | 20.8% | 517 |
| CXO@2007-08-03 |  | -0.250% | -15.6% | 1099 |
| BLUE@2013-06-19 | BLUE | -0.235% | -14.7% | 634 |
| KOG@2006-06-21 |  | 0.234% | 14.7% | 49 |
| CWEI@2004-01-02 | CWEI | 0.231% | 14.5% | 92 |
| BBG@2004-12-10 | BBG | 0.221% | 13.8% | 560 |
| MUR@2004-01-02 | MUR | -0.209% | -13.1% | 744 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.03924 | 112.4% | -4.4109% | -27.7% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.15719 | -18.5% | -2.9115% | -18.3% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.17626 | 14.7% | 2.5915% | 16.2% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.16558 | 14.8% | 2.4440% | 15.3% |  |
| 2014-11-28 | NOG@2008-03-26 | NOG | 0.12311 | -19.4% | -2.3867% | -15.0% |  |
| 2014-12-16 | SYRG@2011-07-27 | SYRG | 0.18594 | 11.8% | 2.1948% | 13.8% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.16712 | -11.6% | -1.9354% | -12.1% |  |
| 2014-11-28 | CWEI@2004-01-02 | CWEI | -0.06923 | -25.6% | 1.7706% | 11.1% |  |
| 2014-11-28 | PETD@2004-01-02 | PDCE | -0.07410 | -23.4% | 1.7347% | 10.9% |  |
| 2014-12-19 | PVA@2004-01-02 | PVA | -0.08749 | 19.2% | -1.6756% | -10.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 13% of the gross P&L (21% of the absolute contributions); top 10 names: -164%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.87% against 0.78%).
- Against the market: long side -0.25% a year (Sharpe -0.05), short side 1.00% (Sharpe 0.18; positive = its names lagged the market); long share -33%. Raw: long 5.34%, short -4.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.19% | -0.08 | 0.05 |
| mid | 41% | 0.32% | 0.10 | 0.13 |
| high | 83% | 0.65% | 0.25 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOG@2008-03-26 | NOG | -0.649% | -83.7% | 51 |
| PVA@2004-01-02 | PVA | -0.641% | -82.6% | 131 |
| BBG@2004-12-10 | BBG | 0.405% | 52.3% | 177 |
| LEAP@2005-06-29 | LEAP | -0.401% | -51.7% | 92 |
| OAS@2010-06-17 | OAS | -0.353% | -45.5% | 167 |
| WLL@2004-01-02 | WLL | 0.325% | 41.9% | 361 |
| SAGE@2014-07-18 | SAGE | 0.223% | 28.8% | 387 |
| KOG@2006-06-21 |  | 0.222% | 28.6% | 39 |
| BLUE@2013-06-19 | BLUE | -0.214% | -27.6% | 333 |
| PCG@2004-01-02 | PCG | -0.193% | -24.9% | 586 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-19 | PVA@2004-01-02 | PVA | -0.19732 | 19.2% | -3.7793% | -48.8% |  |
| 2014-12-17 | PVA@2004-01-02 | PVA | -0.22276 | 15.1% | -3.3553% | -43.3% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.17394 | -18.5% | -3.2216% | -41.6% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.21784 | 14.7% | 3.2028% | 41.3% |  |
| 2014-12-09 | PVA@2004-01-02 | PVA | -0.18467 | 14.4% | -2.6562% | -34.3% |  |
| 2014-11-28 | NOG@2008-03-26 | NOG | 0.12643 | -19.4% | -2.4513% | -31.6% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.16503 | 14.8% | 2.4360% | 31.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01885 | 112.4% | -2.1191% | -27.4% |  |
| 2014-11-28 | CWEI@2004-01-02 | CWEI | -0.08225 | -25.6% | 2.1036% | 27.2% |  |
| 2014-11-28 | PETD@2004-01-02 | PDCE | -0.08234 | -23.4% | 1.9275% | 24.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.22 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **93,095**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
