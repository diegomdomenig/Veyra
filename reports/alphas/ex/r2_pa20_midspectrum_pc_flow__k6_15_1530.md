# r2_pa20_midspectrum_pc_flow__k6_15_1530

Continuation of PCs 6-15 (the lower main factors, nearest the catalogue's band) with the partial day as the newer of 2 days.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 13% / 12% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.81 |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -2.17 |
| annual return, net of 5 bps | -1.72% |
| daily turnover | 12.5% |
| cost-model cost a year | 5.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / 0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.58 |
| residual Sharpe after momentum and reversal | 0.64 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.59 |
| rank IC x 100 | -0.01 | -0.02 |
| IC t-stat | -0.10 | -0.18 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.77 |
| Sharpe, gross, best-net half-life | 0.04 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 | -0.53 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.64** | -0.01 | -0.10 | 0.03 |
| unsmoothed (h0) | 0.50 | 0.64 | -0.01 | -0.10 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | -0.05 | 0.12 | -0.07 | -0.06 | 0.29 | 0.23 | 0.14 | 0.17 | -0.18 | -0.13 | -0.03 | -0.07 | 0.06 | 0.19 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.81 | 0.50 | -11.19% | 12.09% | 96.0% |
| 2 | -2.81 | 0.39 | -6.52% | 7.18% | 57.0% |
| 5 | -2.00 | 0.20 | -4.66% | 4.88% | 38.7% |
| 10 | -1.48 | 0.13 | -3.47% | 3.52% | 28.0% |
| 20 | -1.09 | 0.09 | -2.58% | 2.53% | 20.1% |
| 40 | -0.83 | 0.03 | -2.02% | 1.85% | 14.7% |
| 60 | -0.69 | 0.04 | -1.72% | 1.58% | 12.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.06 | -0.12 | 0.02 | -0.05 | -0.02 | 0.05 | 0.13 | 0.16 | -0.03 | 0.02 | -0.07 | 0.04 | 0.16 | 0.12 | 0.07 | 0.01 | -0.01 | 0.09 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.97 | -6.82 | 0.97 | -6.82 | -0.24 | -1.25 |
| 2013 | -0.06 | 0.77 | -7.83 | 0.77 | -7.83 | -0.24 | -1.41 |
| 2014 | 0.23 | 1.32 | -6.74 | 1.32 | -6.74 | -0.45 | -0.98 |
| 2015 | 0.11 | -0.03 | -6.07 | -0.03 | -6.07 | 1.60 | 0.86 |
| 2016 | -0.27 | -0.83 | -6.70 | -0.83 | -6.70 | -0.05 | -0.92 |
| 2017 | -0.40 | -0.59 | -7.24 | -0.59 | -7.24 | 0.86 | -0.16 |
| 2018 | -0.31 | -0.35 | -6.10 | -0.35 | -6.10 | -0.94 | -1.82 |
| 2019 | 0.52 | 1.78 | -3.59 | 1.78 | -3.59 | -0.50 | -1.39 |
| 2020 | 0.00 | 1.39 | -1.57 | 1.39 | -1.57 | 0.34 | -0.21 |
| 2021 | 0.02 | 0.31 | -4.16 | 0.31 | -4.16 | 0.19 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 58% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.16% against 1.15%).
- Against the market: long side 0.38% a year (Sharpe 0.27), short side 0.77% (Sharpe 0.54; positive = its names lagged the market); long share 33%. Raw: long 8.26%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.15% | 0.13 | 0.35 |
| mid | 46% | 0.53% | 0.46 | 0.34 |
| high | 40% | 0.47% | 0.43 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | -0.043% | -3.7% | 435 |
| W@2014-10-02 | W | 0.039% | 3.4% | 1572 |
| CROX@2006-02-08 | CROX | 0.038% | 3.3% | 2517 |
| Z@2011-07-20 | Z | 0.038% | 3.3% | 2318 |
| ACHN@2006-10-26 |  | 0.035% | 3.0% | 986 |
| RUBI@2014-04-02 | MGNI | 0.033% | 2.8% | 939 |
| UNFI@2004-01-02 | UNFI | 0.032% | 2.8% | 2517 |
| ZAGG@2009-11-10 | ZAGG | -0.031% | -2.7% | 1083 |
| BKD@2005-11-22 | BKD | 0.031% | 2.6% | 2075 |
| PAAS@2004-01-02 | PAAS | -0.031% | -2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00165 | 281.1% | -0.4626% | -4.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00117 | 171.6% | 0.2016% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00116 | 170.8% | -0.1982% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00055 | 295.4% | -0.1619% | -1.4% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00241 | 65.2% | 0.1572% | 1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00095 | 151.2% | -0.1431% | -1.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00175 | 76.3% | -0.1337% | -1.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00152 | 87.7% | 0.1333% | 1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00143 | -92.8% | -0.1325% | -1.2% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1305% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.05 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **37,942**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
