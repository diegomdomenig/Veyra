# r2_an52_pt_batch_relative__mkt

As main, market + style neutralisation.

Family AN, catalogue idea AN52; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 29% / 54% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0084 / 2.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 1.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 56% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.87.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.06 | -0.00 |
| residual Sharpe after momentum and reversal | 0.28 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.32 |
| rank IC x 100 | 0.11 | 0.07 |
| IC t-stat | 1.75 | 1.09 |
| P&L t-stat, gross, unsmoothed | 0.18 | -0.00 |
| Sharpe, gross, best-net half-life | 0.41 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.28** | 0.22 | -0.01 | 0.12 |
| unsmoothed (h0) | 0.06 | -0.02 | 0.18 | -0.05 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.05 | 0.02 | -0.02 | -0.05 | 0.34 | 0.00 | 0.18 | 0.08 | -0.17 | -0.16 | -0.15 | -0.13 | 0.13 | 0.14 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.06 | -0.84% | 0.95% | 7.5% |
| 2 | -0.05 | 0.16 | -0.22% | 0.73% | 5.8% |
| 5 | 0.00 | 0.18 | 0.02% | 0.61% | 4.9% |
| 10 | 0.12 | 0.28 | 0.50% | 0.50% | 4.0% |
| 20 | 0.18 | 0.33 | 0.68% | 0.40% | 3.2% |
| 40 | 0.21 | 0.35 | 0.75% | 0.34% | 2.7% |
| 60 | 0.27 | 0.41 | 0.98% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.12 | 0.12 | 0.12 | 0.14 | 0.13 | 0.11 | 0.12 | 0.11 | 0.08 | 0.15 | 0.15 | 0.16 | 0.16 | 0.11 | 0.05 | 0.07 | 0.04 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.22 | -0.01 | 0.49 | 0.01 | 0.22 | -0.01 |
| 2013 | -0.02 | 0.64 | 0.40 | -0.06 | -0.47 | 0.64 | 0.40 |
| 2014 | 0.10 | 0.78 | 0.68 | -0.01 | -0.13 | 0.78 | 0.68 |
| 2015 | -1.40 | 1.32 | 1.23 | -1.38 | -1.43 | 1.32 | 1.23 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.09 | -0.03 | -0.21 | -0.83 | -1.18 | -0.03 | -0.21 |
| 2019 | 0.04 | -0.12 | -0.30 | 0.96 | 0.59 | -0.12 | -0.30 |
| 2020 | 0.21 | -0.19 | -0.40 | 0.90 | 0.49 | -0.19 | -0.40 |
| 2021 | 0.29 | 0.45 | 0.25 | -0.60 | -1.08 | 0.45 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: 4% of the gross P&L (29% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.65% against 1.48%).
- Against the market: long side 0.27% a year (Sharpe 0.05), short side 1.18% (Sharpe 0.21; positive = its names lagged the market); long share 19%. Raw: long 6.98%, short -5.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.40% | 0.18 | 0.06 |
| mid | 17% | 0.25% | 0.10 | 0.18 |
| high | 56% | 0.83% | 0.32 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOG@2008-03-26 | NOG | -0.532% | -36.0% | 192 |
| SYRG@2011-07-27 | SYRG | 0.387% | 26.2% | 192 |
| TWTR@2013-11-07 | TWTR | 0.295% | 19.9% | 926 |
| BBG@2004-12-10 | BBG | 0.266% | 18.0% | 760 |
| CXO@2007-08-03 |  | -0.245% | -16.6% | 1365 |
| KOG@2006-06-21 |  | 0.227% | 15.4% | 49 |
| BCEI@2011-12-15 |  | 0.202% | 13.7% | 833 |
| OAS@2010-06-17 | OAS | 0.194% | 13.1% | 727 |
| DHI@2004-01-02 | DHI | 0.186% | 12.6% | 1219 |
| LEAP@2005-06-29 |  | -0.182% | -12.3% | 363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.16915 | -18.5% | -3.1329% | -21.2% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.18320 | 14.8% | 2.7042% | 18.3% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.18204 | 14.7% | 2.6765% | 18.1% |  |
| 2014-12-16 | SYRG@2011-07-27 | SYRG | 0.18742 | 11.8% | 2.2123% | 15.0% |  |
| 2014-11-28 | NOG@2008-03-26 | NOG | 0.11326 | -19.4% | -2.1959% | -14.9% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.18377 | -11.6% | -2.1282% | -14.4% |  |
| 2014-11-28 | BBG@2004-12-10 | BBG | -0.07153 | -24.1% | 1.7212% | 11.7% |  |
| 2014-12-19 | SYRG@2011-07-27 | SYRG | 0.19746 | 8.5% | 1.6851% | 11.4% |  |
| 2014-12-04 | SYRG@2011-07-27 | SYRG | 0.16816 | -9.5% | -1.6015% | -10.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01295 | 112.4% | -1.4554% | -9.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -162% of the gross P&L (21% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.27% against 0.25%).
- Against the market: long side -0.58% a year (Sharpe -0.12), short side 0.79% (Sharpe 0.14; positive = its names lagged the market); long share -276%. Raw: long 5.01%, short -4.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -124% | -0.31% | -0.13 | 0.05 |
| mid | -100% | -0.25% | -0.07 | 0.13 |
| high | 324% | 0.80% | 0.29 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOG@2008-03-26 | NOG | -0.803% | -324.6% | 51 |
| PVA@2004-01-02 | PVA | -0.548% | -221.6% | 131 |
| BBG@2004-12-10 | BBG | 0.420% | 169.9% | 177 |
| LEAP@2005-06-29 | LEAP | -0.408% | -164.8% | 92 |
| KOG@2006-06-21 |  | 0.256% | 103.6% | 39 |
| WLL@2004-01-02 | WLL | 0.226% | 91.3% | 361 |
| SAGE@2014-07-18 | SAGE | 0.225% | 91.1% | 387 |
| SM@2004-01-02 | SM | 0.191% | 77.3% | 471 |
| SYRG@2011-07-27 | SYRG | 0.191% | 77.1% | 51 |
| CRZO@2004-01-02 | CRZO | 0.183% | 74.1% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-19 | PVA@2004-01-02 | PVA | -0.18605 | 19.2% | -3.5634% | -144.2% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.23481 | 14.7% | 3.4523% | 139.7% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.17981 | -18.5% | -3.3303% | -134.8% |  |
| 2014-12-17 | PVA@2004-01-02 | PVA | -0.19960 | 15.1% | -3.0065% | -121.7% |  |
| 2014-12-09 | PVA@2004-01-02 | PVA | -0.19999 | 14.4% | -2.8765% | -116.4% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.18317 | 14.8% | 2.7038% | 109.4% |  |
| 2014-11-28 | NOG@2008-03-26 | NOG | 0.13611 | -19.4% | -2.6389% | -106.8% |  |
| 2014-12-19 | SYRG@2011-07-27 | SYRG | 0.25957 | 8.5% | 2.2150% | 89.6% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.18422 | -11.6% | -2.1334% | -86.3% |  |
| 2014-11-28 | BBG@2004-12-10 | BBG | -0.08085 | -24.1% | 1.9454% | 78.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.27 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **93,053**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
