# r2_nw41_rumor_unconfirmed_fade__conf_lit

As main with the catalogue's literal confirmation (any m&a article with a W_DEAL word, rumour-tagged ones included).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.57 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.82 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -102% / 31% / -70% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.31 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0058 / -1.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.94 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.56% / 2.17% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.64 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.30 | 0.36 |
| residual Sharpe after momentum and reversal | 0.57 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.81 |
| rank IC x 100 | -0.06 | -0.06 |
| IC t-stat | -0.31 | -0.37 |
| P&L t-stat, gross, unsmoothed | 0.94 | 1.14 |
| Sharpe, gross, best-net half-life | 0.61 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.40 |
| best-net half-life | 20 | 20 |
| style R² | 0.11 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.63 | **0.57** | -0.01 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.30 | 0.21 | -0.00 | 0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.16 | -0.05 | 0.05 | -0.09 | -0.17 | -0.01 | -0.09 | 0.04 | -0.05 | 0.05 | 0.07 | 0.09 | 0.01 | 0.00 | 0.11 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.30 | -1.22% | 2.17% | 17.2% |
| 2 | -0.03 | 0.41 | -0.10% | 1.39% | 11.0% |
| 5 | 0.14 | 0.53 | 0.46% | 1.06% | 8.4% |
| 10 | 0.27 | 0.63 | 0.79% | 0.80% | 6.4% |
| 20 | 0.29 | 0.61 | 0.77% | 0.59% | 4.7% |
| 40 | 0.15 | 0.43 | 0.37% | 0.45% | 3.6% |
| 60 | 0.03 | 0.30 | 0.07% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.07 | -0.04 | -0.07 | -0.03 | -0.03 | -0.03 | -0.05 | -0.02 | -0.06 | -0.10 | -0.11 | -0.15 | -0.09 | -0.10 | -0.09 | -0.08 | -0.08 | -0.13 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.72 | 1.81 | 1.48 | 1.95 | 1.34 | 1.41 | 1.11 |
| 2013 | -0.48 | 0.00 | -0.35 | -0.01 | -0.63 | -0.44 | -0.74 |
| 2014 | 0.06 | 1.86 | 1.43 | 2.27 | 1.44 | 1.64 | 1.29 |
| 2015 | 0.13 | 1.50 | 1.00 | 0.23 | -0.59 | 1.70 | 1.28 |
| 2016 | -0.55 | 0.98 | 0.55 | 0.23 | -0.54 | 1.23 | 0.89 |
| 2017 | 0.76 | 1.86 | 1.38 | 0.96 | 0.16 | 1.87 | 1.46 |
| 2018 | 0.40 | -0.38 | -0.83 | -0.97 | -1.81 | -0.10 | -0.48 |
| 2019 | 0.42 | 1.19 | 0.77 | 1.18 | 0.44 | 1.25 | 0.88 |
| 2020 | 0.29 | -0.12 | -0.45 | 0.17 | -0.36 | -0.37 | -0.66 |
| 2021 | -0.89 | -0.59 | -0.81 | -1.14 | -1.49 | -0.48 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.63

- Top 1% of name-days: -102% of the gross P&L (31% of the absolute contributions); top 10 names: -70%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.22% against 1.85%).
- Against the market: long side -0.59% a year (Sharpe -0.34), short side 2.44% (Sharpe 0.74; positive = its names lagged the market); long share -32%. Raw: long 7.27%, short -5.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -40% | -0.74% | -0.59 | 0.18 |
| mid | 71% | 1.32% | 0.77 | 0.27 |
| high | 69% | 1.27% | 0.50 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.524% | -28.4% | 2517 |
| GME@2004-01-02 | GME | -0.351% | -19.0% | 2285 |
| AAPL@2004-01-02 | AAPL | -0.197% | -10.7% | 2517 |
| FB@2012-05-18 | FB | -0.177% | -9.6% | 2162 |
| LEAP@2005-06-29 |  | -0.173% | -9.3% | 564 |
| NFLX@2004-01-02 | NFLX | -0.152% | -8.2% | 2517 |
| RIMM@2004-01-02 | BB | 0.145% | 7.9% | 2307 |
| SOLR@2008-07-24 |  | 0.127% | 6.9% | 506 |
| TDSC@2004-01-02 | DDD | 0.118% | 6.4% | 2434 |
| TLRY@2018-07-19 | TLRY | -0.115% | -6.2% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01323 | 112.4% | -1.4871% | -8.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01217 | 103.9% | -1.2647% | -6.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00868 | 134.8% | -1.1706% | -6.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00798 | 95.2% | -0.7599% | -4.1% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01400 | 52.7% | -0.7376% | -4.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00790 | 92.7% | -0.7323% | -4.0% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.01442 | -49.1% | 0.7088% | 3.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01051 | 64.9% | -0.6820% | -3.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00965 | 67.9% | -0.6552% | -3.6% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01569 | -41.2% | 0.6465% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -288% of the gross P&L (40% of the absolute contributions); top 10 names: -139%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.95% against 1.19%).
- Against the market: long side -0.33% a year (Sharpe -0.17), short side 1.51% (Sharpe 0.35; positive = its names lagged the market); long share -28%. Raw: long 7.57%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -51% | -0.60% | -0.38 | 0.19 |
| mid | 79% | 0.94% | 0.45 | 0.26 |
| high | 72% | 0.85% | 0.25 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.654% | -54.8% | 2279 |
| TSLA@2010-06-29 | TSLA | -0.413% | -34.6% | 2511 |
| LEAP@2005-06-29 |  | -0.267% | -22.4% | 564 |
| PLUG@2004-01-02 | PLUG | -0.245% | -20.6% | 436 |
| AAPL@2004-01-02 | AAPL | -0.226% | -18.9% | 2511 |
| AMC@2013-12-18 | AMC | -0.193% | -16.2% | 1485 |
| HOME@2016-08-04 |  | 0.180% | 15.1% | 664 |
| SOLR@2008-07-24 |  | 0.167% | 14.0% | 506 |
| SNAP@2017-03-02 | SNAP | -0.154% | -12.9% | 961 |
| TDSC@2004-01-02 | DDD | 0.142% | 11.9% | 2428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.02131 | 112.4% | -2.3954% | -20.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01588 | 134.8% | -2.1416% | -18.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01827 | 92.7% | -1.6938% | -14.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02115 | 73.9% | -1.5622% | -13.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01391 | 103.9% | -1.4456% | -12.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01170 | 95.2% | -1.1140% | -9.3% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.02123 | 51.1% | -1.0846% | -9.1% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.01718 | -57.2% | 0.9823% | 8.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00991 | -92.8% | 0.9193% | 7.7% | yes |
| 2021-01-12 | PLUG@2004-01-02 | PLUG | -0.03853 | 22.3% | -0.8604% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.39 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **79,487**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
