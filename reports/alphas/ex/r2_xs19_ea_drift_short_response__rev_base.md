# r2_xs19_ea_drift_short_response__rev_base

Control for __disagree_rev: revenue_sue surprise drift from a+3, decayed over 30 sessions.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.74 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 15% / 19% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.60 |
| IC t-stat (Newey-West, 10 lags) | 4.70 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0065 / 4.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 1.60% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.22% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.48 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.44 | 0.31 |
| residual Sharpe after momentum and reversal | 0.49 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.53 |
| rank IC x 100 | 0.35 | 0.39 |
| IC t-stat | 4.70 | 4.39 |
| P&L t-stat, gross, unsmoothed | 1.33 | 0.96 |
| Sharpe, gross, best-net half-life | 0.66 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.75 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.49** | 0.54 | 0.06 | 0.54 |
| unsmoothed (h0) | 0.44 | 0.19 | 0.50 | 0.07 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | 0.24 | 0.05 | -0.06 | 0.11 | 0.66 | -0.09 | 0.52 | 0.07 | -0.45 | -0.42 | -0.31 | -0.33 | 0.56 | 0.75 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.44 | -1.52% | 2.86% | 22.7% |
| 2 | 0.00 | 0.59 | 0.01% | 1.80% | 14.3% |
| 5 | 0.17 | 0.60 | 0.59% | 1.20% | 9.5% |
| 10 | 0.33 | 0.64 | 1.07% | 0.76% | 6.1% |
| 20 | 0.42 | 0.65 | 1.37% | 0.50% | 4.0% |
| 40 | 0.47 | 0.66 | 1.55% | 0.38% | 3.0% |
| 60 | 0.48 | 0.66 | 1.60% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.38 | 0.39 | 0.42 | 0.40 | 0.41 | 0.38 | 0.38 | 0.38 | 0.40 | 0.37 | 0.38 | 0.35 | 0.34 | 0.36 | 0.35 | 0.34 | 0.33 | 0.38 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 0.62 | 0.32 | -0.34 | -1.62 | 0.62 | 0.32 |
| 2013 | 0.11 | -0.91 | -1.30 | -1.18 | -2.67 | -0.91 | -1.30 |
| 2014 | 0.28 | 1.43 | 1.11 | 1.21 | -0.21 | 1.43 | 1.11 |
| 2015 | 0.61 | 1.62 | 1.40 | 0.72 | -0.22 | 1.62 | 1.40 |
| 2016 | 0.20 | -1.46 | -1.64 | -1.82 | -2.73 | -1.46 | -1.64 |
| 2017 | 0.61 | 2.58 | 2.36 | 3.16 | 2.01 | 2.58 | 2.36 |
| 2018 | 0.53 | 2.21 | 1.98 | 2.29 | 0.98 | 2.21 | 1.98 |
| 2019 | 0.47 | -0.02 | -0.23 | -0.02 | -1.01 | -0.02 | -0.23 |
| 2020 | 0.42 | 1.07 | 0.96 | 1.16 | 0.68 | 1.07 | 0.96 |
| 2021 | 0.48 | 0.13 | -0.01 | -0.37 | -1.03 | 0.13 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: -28% of the gross P&L (15% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.41% against 2.18%).
- Against the market: long side 2.22% a year (Sharpe 0.86), short side -0.05% (Sharpe -0.04; positive = its names lagged the market); long share 102%. Raw: long 10.09%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.22% | 0.20 | 0.29 |
| mid | 70% | 1.52% | 0.97 | 0.34 |
| high | 20% | 0.44% | 0.26 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.148% | -6.8% | 2256 |
| FTNT@2009-11-18 | FTNT | 0.078% | 3.6% | 2371 |
| HUBS@2014-10-09 | HUBS | 0.073% | 3.3% | 1546 |
| PANW@2012-07-20 | PANW | 0.069% | 3.1% | 2035 |
| EPAM@2012-02-08 | EPAM | 0.064% | 2.9% | 2047 |
| DXCM@2005-04-14 | DXCM | 0.058% | 2.6% | 2429 |
| CRM@2004-06-23 | CRM | 0.057% | 2.6% | 2517 |
| Z@2011-07-20 | Z | 0.056% | 2.6% | 2362 |
| FIVN@2014-04-04 | FIVN | 0.056% | 2.6% | 1296 |
| VEEV@2013-10-16 | VEEV | 0.056% | 2.5% | 1783 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00342 | 134.8% | -0.4613% | -2.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00342 | 92.7% | -0.3174% | -1.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00451 | 68.6% | -0.3095% | -1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00268 | 103.9% | -0.2785% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00249 | 95.2% | -0.2375% | -1.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00340 | 67.9% | -0.2307% | -1.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00251 | 85.3% | 0.2138% | 1.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00211 | 98.0% | 0.2070% | 0.9% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00336 | -60.0% | 0.2015% | 0.9% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00322 | 57.4% | -0.1849% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 11% of the gross P&L (21% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.77% against 1.59%).
- Against the market: long side 1.43% a year (Sharpe 0.47), short side 0.15% (Sharpe 0.07; positive = its names lagged the market); long share 90%. Raw: long 9.30%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.49% | 0.34 | 0.28 |
| mid | 77% | 1.22% | 0.66 | 0.32 |
| high | -8% | -0.12% | -0.06 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.349% | -21.9% | 976 |
| LULU@2007-07-30 | LULU | 0.162% | 10.2% | 1188 |
| ORCL@2004-01-02 | ORCL | -0.129% | -8.1% | 1208 |
| DOMO@2018-06-29 | DOMO | 0.124% | 7.8% | 286 |
| SCHN@2004-01-02 | SCHN | 0.118% | 7.4% | 1195 |
| ZS@2018-03-16 | ZS | -0.116% | -7.3% | 318 |
| MU@2004-01-02 | MU | -0.105% | -6.6% | 1202 |
| WDAY@2012-10-12 | WDAY | 0.104% | 6.6% | 985 |
| FDS@2004-01-02 | FDS | 0.102% | 6.4% | 925 |
| STRP@2013-08-01 | STRP | -0.092% | -5.8% | 200 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | GME@2004-01-02 | GME | -0.01115 | 92.7% | -1.0333% | -6.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00689 | 134.8% | -0.9293% | -5.8% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01157 | 57.4% | -0.6643% | -4.2% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.04678 | 14.1% | -0.6577% | -4.1% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | -0.02711 | -24.1% | 0.6525% | 4.1% |  |
| 2012-10-08 | PRGS@2004-01-02 | PRGS | -0.03822 | -13.8% | 0.5267% | 3.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00513 | 98.0% | 0.5029% | 3.2% |  |
| 2012-07-24 | URI@2004-01-02 | URI | 0.05613 | -8.9% | -0.4971% | -3.1% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.02165 | 21.2% | -0.4594% | -2.9% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.01030 | 42.6% | 0.4389% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.43 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **35,800**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
