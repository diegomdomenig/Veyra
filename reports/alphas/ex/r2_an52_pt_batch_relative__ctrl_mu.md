# r2_an52_pt_batch_relative__ctrl_mu

Control: the batch mean dT (the broker's sector view) on the batch items, DECAY 42, market + style (industry neutralisation removes it by construction).

Family AN, catalogue idea AN52; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.67 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 28% / 25% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0123 / 2.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.63 |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.53 |
| annual return, net of 5 bps | 3.68% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.80% / 2.40% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 56% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.75.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.57 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | -0.03 |
| residual Sharpe after momentum and reversal | 0.57 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.54 |
| rank IC x 100 | 0.18 | -0.03 |
| IC t-stat | 1.84 | -0.23 |
| P&L t-stat, gross, unsmoothed | 1.03 | -0.09 |
| Sharpe, gross, best-net half-life | 0.72 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.72 | **0.57** | 0.58 | -0.03 | 0.33 |
| unsmoothed (h0) | 0.28 | 0.12 | 0.43 | -0.03 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | 0.08 | 0.01 | -0.00 | 0.00 | 0.48 | 0.04 | 0.21 | 0.10 | -0.27 | -0.25 | -0.21 | -0.16 | 0.17 | 0.28 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.28 | 0.42% | 1.21% | 9.6% |
| 2 | 0.24 | 0.41 | 1.48% | 0.88% | 7.0% |
| 5 | 0.37 | 0.51 | 2.24% | 0.70% | 5.6% |
| 10 | 0.39 | 0.52 | 2.33% | 0.56% | 4.5% |
| 20 | 0.47 | 0.57 | 2.73% | 0.43% | 3.4% |
| 40 | 0.53 | 0.62 | 3.06% | 0.36% | 2.9% |
| 60 | 0.63 | 0.72 | 3.68% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.22 | 0.21 | 0.27 | 0.28 | 0.27 | 0.24 | 0.20 | 0.18 | 0.25 | 0.25 | 0.23 | 0.19 | 0.18 | 0.17 | 0.14 | 0.14 | 0.15 | 0.12 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.68 | 0.55 | 0.29 | 0.01 | 0.68 | 0.55 |
| 2013 | 0.03 | 0.89 | 0.69 | -0.65 | -1.13 | 0.89 | 0.69 |
| 2014 | -0.01 | 1.84 | 1.71 | 1.39 | 1.20 | 1.84 | 1.71 |
| 2015 | -0.12 | -0.04 | -0.14 | 0.17 | 0.11 | -0.04 | -0.14 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.19 | 1.05 | 0.95 | 0.20 | 0.00 | 1.05 | 0.95 |
| 2019 | 0.31 | 0.37 | 0.28 | 0.61 | 0.37 | 0.37 | 0.28 |
| 2020 | 0.38 | 1.01 | 0.94 | 0.30 | 0.08 | 1.01 | 0.94 |
| 2021 | 0.35 | 1.15 | 1.02 | 0.04 | -0.25 | 1.15 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.72

- Top 1% of name-days: 27% of the gross P&L (28% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 3.79% against 4.20%).
- Against the market: long side 1.80% a year (Sharpe 0.37), short side 2.40% (Sharpe 0.41; positive = its names lagged the market); long share 43%. Raw: long 8.50%, short -4.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.13% | 0.06 | 0.05 |
| mid | 14% | 0.58% | 0.30 | 0.16 |
| high | 83% | 3.49% | 0.64 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OAS@2010-06-17 | OAS | 0.466% | 11.1% | 727 |
| BCEI@2011-12-15 |  | -0.404% | -9.6% | 833 |
| NBL@2004-01-02 |  | 0.391% | 9.3% | 1067 |
| PYPL@2015-07-20 | PYPL | 0.258% | 6.1% | 926 |
| INTU@2004-01-02 | INTU | 0.211% | 5.0% | 1596 |
| CWEI@2004-01-02 | CWEI | -0.208% | -5.0% | 192 |
| WLL@2004-01-02 | WLL | -0.183% | -4.4% | 1121 |
| MRO@2004-01-02 | MRO | 0.170% | 4.0% | 1289 |
| KOG@2006-06-21 |  | 0.169% | 4.0% | 49 |
| PETD@2004-01-02 | PDCE | 0.166% | 3.9% | 1223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-28 | OAS@2010-06-17 | OAS | -0.07181 | -27.2% | 1.9518% | 4.7% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.08435 | -18.5% | -1.5624% | -3.7% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | -0.03166 | -48.6% | 1.5385% | 3.7% |  |
| 2014-12-17 | NBL@2004-01-02 | NBL | -0.11829 | 10.1% | -1.1894% | -2.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00969 | 112.4% | 1.0894% | 2.6% |  |
| 2018-07-26 | FB@2012-05-18 | FB | 0.05337 | -19.0% | -1.0120% | -2.4% |  |
| 2014-11-28 | CWEI@2004-01-02 | CWEI | 0.03956 | -25.6% | -1.0116% | -2.4% |  |
| 2014-11-28 | NBL@2004-01-02 | NBL | -0.11612 | -8.6% | 1.0030% | 2.4% |  |
| 2015-01-05 | NBL@2004-01-02 | NBL | -0.10459 | -9.6% | 1.0017% | 2.4% |  |
| 2015-02-26 | CWEI@2004-01-02 | CWEI | 0.05400 | -17.8% | -0.9598% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -1% of the gross P&L (21% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.78% against 1.77%).
- Against the market: long side 0.67% a year (Sharpe 0.12), short side 1.09% (Sharpe 0.18; positive = its names lagged the market); long share 38%. Raw: long 6.25%, short -4.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.69% | -0.35 | 0.04 |
| mid | 79% | 1.40% | 0.50 | 0.13 |
| high | 60% | 1.06% | 0.21 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REXX@2007-07-25 | REXX | 0.449% | 25.3% | 60 |
| PDC@2004-01-05 | PES | -0.353% | -19.9% | 97 |
| BBG@2004-12-10 | BBG | 0.294% | 16.6% | 177 |
| BAS@2005-12-09 | BAS | -0.269% | -15.2% | 58 |
| EOG@2004-01-02 | EOG | -0.252% | -14.2% | 1021 |
| KOG@2006-06-21 |  | 0.234% | 13.2% | 39 |
| OAS@2010-06-17 | OAS | 0.226% | 12.7% | 167 |
| CXO@2007-08-03 |  | -0.225% | -12.7% | 658 |
| SPLK@2012-04-19 | SPLK | -0.200% | -11.3% | 439 |
| NBL@2004-01-02 |  | 0.185% | 10.4% | 549 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-17 | BBG@2004-12-10 | BBG | 0.13651 | 19.1% | 2.6092% | 14.7% |  |
| 2019-09-16 | SM@2004-01-02 | SM | -0.08309 | 31.0% | -2.5744% | -14.6% |  |
| 2014-11-28 | OAS@2010-06-17 | OAS | -0.07917 | -27.2% | 2.1518% | 12.2% |  |
| 2014-12-09 | PETD@2004-01-02 | PDCE | 0.08555 | 23.8% | 2.0340% | 11.5% |  |
| 2014-11-28 | KOG@2006-06-21 | KOG | -0.07886 | -21.8% | 1.7169% | 9.7% |  |
| 2015-01-28 | PDC@2004-01-05 | PES | -0.15959 | -10.2% | 1.6350% | 9.2% |  |
| 2014-11-28 | CWEI@2004-01-02 | CWEI | 0.05889 | -25.6% | -1.5061% | -8.5% |  |
| 2019-09-17 | SM@2004-01-02 | SM | -0.08349 | -18.0% | 1.4994% | 8.5% |  |
| 2014-12-19 | BBG@2004-12-10 | BBG | 0.13237 | 10.6% | 1.4076% | 8.0% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.07585 | -18.5% | -1.4049% | -7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.22 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **93,123**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
