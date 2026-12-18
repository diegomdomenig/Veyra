# r2_in27_stake_depletion__sellers

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP, carried (0 where no counted owner sold; no score where none counts); only firms where a counted owner sold (DEP > 0; gated): how much, given that they sold.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.22 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.27 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -310% / 12% / -56% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -1.37 |
| IC t-stat (Newey-West, 10 lags) | -4.24 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0041 / -4.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.55 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / -0.37% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | 0.07 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | -0.18 | 0.06 |
| residual Sharpe after momentum and reversal | 0.22 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | -0.27 | -0.03 |
| rank IC x 100 | -0.38 | -0.44 |
| IC t-stat | -4.24 | -3.98 |
| P&L t-stat, gross, unsmoothed | -0.55 | 0.19 |
| Sharpe, gross, best-net half-life | -0.15 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.14 |
| best-net half-life | 20 | 10 |
| style R² | 0.65 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.15 | **0.22** | -0.30 | -0.02 | 0.51 |
| unsmoothed (h0) | -0.18 | 0.21 | -0.31 | -0.03 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.10 | -0.23 | -0.07 | 0.10 | -0.13 | -0.67 | 0.03 | -0.54 | -0.01 | 0.42 | 0.41 | 0.33 | 0.35 | -0.38 | 0.65 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.18 | -0.99% | 0.39% | 3.1% |
| 2 | -0.45 | -0.16 | -0.88% | 0.32% | 2.5% |
| 5 | -0.43 | -0.15 | -0.83% | 0.29% | 2.3% |
| 10 | -0.42 | -0.15 | -0.81% | 0.28% | 2.2% |
| 20 | -0.42 | -0.15 | -0.79% | 0.26% | 2.1% |
| 40 | -0.44 | -0.17 | -0.83% | 0.25% | 2.0% |
| 60 | -0.46 | -0.20 | -0.86% | 0.25% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.39 | -0.38 | -0.37 | -0.37 | -0.37 | -0.37 | -0.37 | -0.36 | -0.37 | -0.36 | -0.36 | -0.36 | -0.36 | -0.36 | -0.36 | -0.36 | -0.36 | -0.36 | -0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.77 | 0.34 | 0.93 | 0.41 | 0.72 | 0.31 |
| 2013 | -0.12 | -0.20 | -0.71 | -0.21 | -0.84 | -0.21 | -0.70 |
| 2014 | -0.43 | -1.29 | -1.73 | -1.47 | -2.00 | -1.28 | -1.71 |
| 2015 | -0.74 | -0.77 | -1.06 | -0.96 | -1.31 | -0.73 | -1.02 |
| 2016 | 0.27 | 2.49 | 2.19 | 2.49 | 2.12 | 2.47 | 2.17 |
| 2017 | -0.50 | -1.12 | -1.53 | -0.95 | -1.45 | -1.27 | -1.68 |
| 2018 | -0.46 | -1.09 | -1.41 | -1.10 | -1.48 | -1.11 | -1.43 |
| 2019 | -0.49 | 0.54 | 0.29 | 0.67 | 0.37 | 0.50 | 0.25 |
| 2020 | -1.00 | -1.35 | -1.54 | -1.39 | -1.62 | -1.34 | -1.53 |
| 2021 | -0.14 | 0.52 | 0.31 | 0.37 | 0.11 | 0.57 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.15

- Top 1% of name-days: -310% of the gross P&L (12% of the absolute contributions); top 10 names: -56%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.51% against -0.28%).
- Against the market: long side 0.05% a year (Sharpe 0.06), short side -0.35% (Sharpe -0.23; positive = its names lagged the market); long share -16%. Raw: long 7.93%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -228% | 0.64% | 0.66 | 0.31 |
| mid | 262% | -0.74% | -0.71 | 0.33 |
| high | 66% | -0.19% | -0.20 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.092% | -32.6% | 2200 |
| TSLA@2010-06-29 | TSLA | 0.060% | -21.0% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.057% | -20.0% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.050% | 17.7% | 1471 |
| BIO@2004-01-02 | BIO | 0.040% | -14.2% | 2517 |
| SCST@2004-01-02 | SAIA | -0.040% | 14.1% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.040% | -14.0% | 2517 |
| MHO@2004-01-02 | MHO | -0.039% | 13.9% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.039% | -13.8% | 2517 |
| SIVB@2004-01-02 | SIVB | -0.038% | 13.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00203 | 146.0% | -0.2969% | 10.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00101 | 193.5% | 0.1950% | -6.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00082 | 230.9% | 0.1892% | -6.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00137 | 134.8% | 0.1851% | -6.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1724% | -6.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00185 | -87.3% | 0.1619% | -5.7% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00143 | 92.7% | 0.1323% | -4.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00125 | 103.9% | 0.1300% | -4.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00120 | 108.0% | 0.1291% | -4.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00145 | -86.4% | 0.1248% | -4.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: -244% of the gross P&L (12% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.56% against -0.35%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side -0.36% (Sharpe -0.24; positive = its names lagged the market); long share 0%. Raw: long 7.88%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -190% | 0.66% | 0.68 | 0.31 |
| mid | 217% | -0.76% | -0.72 | 0.33 |
| high | 72% | -0.25% | -0.27 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.069% | -19.9% | 2033 |
| TSLA@2010-06-29 | TSLA | 0.059% | -16.8% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.055% | -15.9% | 2464 |
| BOOT@2014-10-30 | BOOT | -0.048% | 13.7% | 1085 |
| SCST@2004-01-02 | SAIA | -0.042% | 12.2% | 2418 |
| BIO@2004-01-02 | BIO | 0.040% | -11.6% | 2282 |
| MHO@2004-01-02 | MHO | -0.039% | 11.3% | 2414 |
| FTNT@2009-11-18 | FTNT | 0.039% | -11.1% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.038% | -11.0% | 2517 |
| SIVB@2004-01-02 | SIVB | -0.037% | 10.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00212 | 146.0% | -0.3100% | 8.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 230.9% | 0.2016% | -5.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00099 | 193.5% | 0.1916% | -5.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1710% | -4.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00179 | -87.3% | 0.1567% | -4.5% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00145 | -86.4% | 0.1249% | -3.6% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00115 | 108.0% | 0.1243% | -3.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00120 | 103.9% | 0.1242% | -3.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00139 | -84.5% | 0.1177% | -3.4% | yes |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00140 | -82.8% | 0.1163% | -3.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.40 | -0.45 |

## Trials

Trials in this window, every evaluation counted: **64,808**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
