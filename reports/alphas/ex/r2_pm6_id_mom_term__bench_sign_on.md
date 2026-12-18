# r2_pm6_id_mom_term__bench_sign_on

Benchmark: up/down-day balance of the industry-relative overnight return, 12-1.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.07 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -111% / 13% / 34% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 3.21 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.18 |
| residual Sharpe after momentum and reversal | -0.07 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.17 |
| rank IC x 100 | 0.35 | 0.22 |
| IC t-stat | 3.21 | 1.47 |
| P&L t-stat, gross, unsmoothed | 0.70 | 0.58 |
| Sharpe, gross, best-net half-life | 0.19 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.01 |
| best-net half-life | 5 | 5 |
| style R² | 0.61 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **-0.07** | 0.43 | -0.01 | 0.55 |
| unsmoothed (h0) | 0.23 | -0.07 | 0.43 | -0.01 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | 0.29 | 0.03 | -0.05 | 0.13 | 0.70 | 0.00 | 0.43 | 0.04 | -0.32 | -0.35 | -0.29 | -0.31 | 0.38 | 0.61 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.23 | -0.58% | 0.92% | 7.3% |
| 2 | -0.06 | 0.22 | -0.16% | 0.47% | 3.8% |
| 5 | -0.05 | 0.19 | -0.13% | 0.37% | 2.9% |
| 10 | -0.07 | 0.15 | -0.19% | 0.32% | 2.6% |
| 20 | -0.12 | 0.10 | -0.29% | 0.29% | 2.3% |
| 40 | -0.16 | 0.06 | -0.39% | 0.28% | 2.2% |
| 60 | -0.18 | 0.04 | -0.43% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.35 | 0.34 | 0.34 | 0.33 | 0.32 | 0.31 | 0.31 | 0.31 | 0.30 | 0.29 | 0.29 | 0.28 | 0.28 | 0.26 | 0.27 | 0.26 | 0.25 | 0.24 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | -1.44 | -2.23 | -1.44 | -2.23 | -1.42 | -1.86 |
| 2013 | 0.15 | -0.61 | -1.50 | -0.61 | -1.50 | -0.73 | -1.21 |
| 2014 | 0.34 | -0.31 | -1.12 | -0.31 | -1.12 | -0.37 | -0.82 |
| 2015 | 0.87 | 1.23 | 0.85 | 1.23 | 0.85 | 1.20 | 0.99 |
| 2016 | -0.10 | -1.63 | -2.09 | -1.63 | -2.09 | -1.69 | -1.93 |
| 2017 | 0.51 | 0.15 | -0.64 | 0.15 | -0.64 | 0.15 | -0.25 |
| 2018 | -0.45 | -1.95 | -2.71 | -1.95 | -2.71 | -2.04 | -2.42 |
| 2019 | 0.16 | -0.73 | -1.45 | -0.73 | -1.45 | -0.69 | -1.06 |
| 2020 | 1.44 | 2.16 | 1.90 | 2.16 | 1.90 | 2.12 | 1.97 |
| 2021 | 0.74 | 0.79 | 0.45 | 0.79 | 0.45 | 0.77 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: -111% of the gross P&L (13% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.66% against 0.59%).
- Against the market: long side 0.33% a year (Sharpe 0.21), short side 0.25% (Sharpe 0.20; positive = its names lagged the market); long share 57%. Raw: long 8.20%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -94% | -0.56% | -0.55 | 0.35 |
| mid | 87% | 0.51% | 0.46 | 0.33 |
| high | 107% | 0.64% | 0.47 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SHOP@2015-05-21 | SHOP | 0.049% | 8.4% | 1407 |
| GME@2004-01-02 | GME | -0.048% | -8.1% | 2285 |
| TGH@2007-10-10 | TGH | -0.039% | -6.6% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.037% | 6.2% | 442 |
| NVDA@2004-01-02 | NVDA | 0.037% | 6.2% | 2517 |
| MU@2004-01-02 | MU | 0.033% | 5.7% | 2517 |
| DY@2004-01-02 | DY | 0.033% | 5.6% | 2517 |
| AMD@2004-01-02 | AMD | 0.033% | 5.6% | 1532 |
| PETS@2004-01-23 | PETS | 0.033% | 5.5% | 2517 |
| IPOA@2017-09-29 | SPCE | 0.032% | 5.4% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00157 | 199.7% | 0.3131% | 5.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00083 | 295.4% | -0.2451% | -4.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00138 | 146.0% | 0.2020% | 3.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00188 | -81.2% | -0.1528% | -2.6% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00061 | 230.9% | -0.1417% | -2.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00137 | 101.1% | -0.1388% | -2.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00101 | 130.0% | -0.1318% | -2.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00150 | 87.3% | 0.1312% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00076 | 171.6% | 0.1304% | 2.2% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00180 | -69.3% | -0.1246% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.53 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **5,742**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
