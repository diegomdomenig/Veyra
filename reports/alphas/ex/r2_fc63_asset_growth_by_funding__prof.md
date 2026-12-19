# r2_fc63_asset_growth_by_funding__prof

The main among profitable growers (net_income_ttm > 0); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.10 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1119% / 12% / 105% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.82 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 3.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / -0.24% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | -0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.06 | -0.08 |
| residual Sharpe after momentum and reversal | -0.10 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | -0.07 |
| rank IC x 100 | 0.24 | 0.21 |
| IC t-stat | 3.82 | 3.31 |
| P&L t-stat, gross, unsmoothed | 0.17 | -0.27 |
| Sharpe, gross, best-net half-life | 0.06 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.40 |
| best-net half-life | 0 | 0 |
| style R² | 0.32 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.06 | **-0.10** | 0.19 | -0.02 | 0.20 |
| unsmoothed (h0) | 0.06 | -0.10 | 0.19 | -0.02 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.21 | 0.14 | -0.02 | 0.01 | 0.00 | 0.38 | 0.00 | 0.23 | 0.06 | -0.27 | -0.33 | -0.12 | -0.43 | 0.19 | 0.32 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.06 | -0.61% | 0.46% | 3.7% |
| 2 | -0.41 | -0.07 | -0.76% | 0.39% | 3.1% |
| 5 | -0.45 | -0.12 | -0.84% | 0.36% | 2.9% |
| 10 | -0.48 | -0.16 | -0.88% | 0.34% | 2.7% |
| 20 | -0.50 | -0.19 | -0.90% | 0.31% | 2.5% |
| 40 | -0.48 | -0.17 | -0.83% | 0.28% | 2.3% |
| 60 | -0.42 | -0.11 | -0.72% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.22 | 0.21 | 0.20 | 0.19 | 0.19 | 0.19 | 0.19 | 0.17 | 0.17 | 0.18 | 0.17 | 0.18 | 0.18 | 0.18 | 0.17 | 0.16 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -0.51 | -1.01 | -0.51 | -1.01 | -0.51 | -1.01 |
| 2013 | -0.15 | -1.00 | -1.52 | -1.00 | -1.52 | -1.00 | -1.52 |
| 2014 | 0.22 | 1.30 | 0.82 | 1.30 | 0.82 | 1.30 | 0.82 |
| 2015 | 0.41 | 0.35 | -0.03 | 0.35 | -0.03 | 0.35 | -0.03 |
| 2016 | -0.00 | -0.98 | -1.35 | -0.98 | -1.35 | -0.98 | -1.35 |
| 2017 | 0.56 | 0.07 | -0.41 | 0.07 | -0.41 | 0.07 | -0.41 |
| 2018 | 0.47 | 1.66 | 1.25 | 1.66 | 1.25 | 1.66 | 1.25 |
| 2019 | -0.20 | -2.46 | -2.84 | -2.46 | -2.84 | -2.46 | -2.84 |
| 2020 | 0.42 | 0.95 | 0.69 | 0.95 | 0.69 | 0.95 | 0.69 |
| 2021 | 0.45 | 0.54 | 0.17 | 0.54 | 0.17 | 0.54 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.06

- Top 1% of name-days: -1119% of the gross P&L (12% of the absolute contributions); top 10 names: 105%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.12% against 0.10%).
- Against the market: long side 0.34% a year (Sharpe 0.17), short side -0.24% (Sharpe -0.15; positive = its names lagged the market); long share 336%. Raw: long 8.22%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 119% | 0.12% | 0.13 | 0.28 |
| mid | -127% | -0.13% | -0.11 | 0.35 |
| high | 108% | 0.11% | 0.12 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ETSY@2015-04-16 | ETSY | -0.100% | -96.8% | 918 |
| ALGN@2004-01-02 | ALGN | 0.084% | 81.2% | 2310 |
| ADPT@2014-06-25 | ADPT | -0.081% | -77.6% | 420 |
| MKTX@2004-11-05 | MKTX | 0.070% | 67.6% | 2170 |
| EPAM@2012-02-08 | EPAM | 0.070% | 67.1% | 2098 |
| SEDG@2015-03-26 | SEDG | 0.067% | 64.4% | 1421 |
| TMHC@2013-04-10 | TMHC | -0.066% | -63.8% | 902 |
| REGI@2012-01-19 | REGI | 0.065% | 62.4% | 1236 |
| CRVL@2004-01-02 | CRVL | 0.060% | 57.7% | 1671 |
| ARWR@2004-09-03 | ARWR | -0.059% | -57.3% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00549 | 66.2% | 0.3637% | 35.1% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00375 | -68.0% | -0.2553% | -24.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00272 | 91.1% | 0.2475% | 23.9% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.00552 | -44.4% | -0.2453% | -23.7% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00376 | -57.4% | -0.2156% | -20.8% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | 0.00367 | -57.8% | -0.2119% | -20.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00308 | 68.6% | -0.2111% | -20.4% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00365 | -55.8% | -0.2033% | -19.6% |  |
| 2020-09-08 | CODX@2017-07-12 | CODX | -0.00476 | 42.0% | -0.1997% | -19.3% |  |
| 2019-08-07 | CBM@2004-01-02 | CBM | -0.00384 | 47.1% | -0.1809% | -17.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.24 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **88,349**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
