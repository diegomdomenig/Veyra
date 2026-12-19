# r2_fc63_asset_growth_by_funding__g0

The main among firms with dA > 0 (gate plateau); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.00 / -0.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.06 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 970% / 12% / -122% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 4.27 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 4.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | -0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.08 | -0.12 |
| residual Sharpe after momentum and reversal | -0.00 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.01 |
| rank IC x 100 | 0.35 | 0.41 |
| IC t-stat | 4.27 | 3.73 |
| P&L t-stat, gross, unsmoothed | -0.22 | -0.34 |
| Sharpe, gross, best-net half-life | -0.12 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.32 |
| best-net half-life | 60 | 0 |
| style R² | 0.41 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.08 | **-0.00** | -0.03 | -0.03 | 0.01 |
| unsmoothed (h0) | -0.08 | -0.00 | -0.03 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.17 | -0.40 | 0.07 | 0.03 | -0.27 | -0.16 | 0.13 | -0.18 | 0.17 | 0.15 | 0.12 | 0.53 | 0.09 | -0.24 | 0.41 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | -0.08 | -0.85% | 0.44% | 3.5% |
| 2 | -0.46 | -0.16 | -0.93% | 0.37% | 2.9% |
| 5 | -0.50 | -0.20 | -1.00% | 0.34% | 2.7% |
| 10 | -0.52 | -0.23 | -1.04% | 0.32% | 2.6% |
| 20 | -0.50 | -0.23 | -1.01% | 0.30% | 2.4% |
| 40 | -0.44 | -0.17 | -0.88% | 0.29% | 2.3% |
| 60 | -0.39 | -0.12 | -0.78% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.33 | 0.31 | 0.30 | 0.30 | 0.29 | 0.28 | 0.27 | 0.26 | 0.26 | 0.27 | 0.27 | 0.26 | 0.27 | 0.27 | 0.26 | 0.25 | 0.24 | 0.23 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | -0.66 | -1.23 | -0.66 | -1.23 | -0.95 | -1.36 |
| 2013 | 0.05 | -1.07 | -1.54 | -1.07 | -1.54 | -1.02 | -1.38 |
| 2014 | 0.44 | -0.11 | -0.47 | -0.11 | -0.47 | -0.36 | -0.63 |
| 2015 | 0.39 | 1.10 | 0.73 | 1.10 | 0.73 | 0.92 | 0.63 |
| 2016 | 0.48 | 0.74 | 0.37 | 0.74 | 0.37 | 0.48 | 0.21 |
| 2017 | 0.44 | -0.98 | -1.43 | -0.98 | -1.43 | -1.76 | -2.10 |
| 2018 | 0.23 | -0.09 | -0.45 | -0.09 | -0.45 | -0.38 | -0.65 |
| 2019 | -0.17 | -1.89 | -2.31 | -1.89 | -2.31 | -1.53 | -1.82 |
| 2020 | -0.03 | -1.38 | -1.65 | -1.38 | -1.65 | -1.15 | -1.36 |
| 2021 | 1.25 | 2.10 | 1.86 | 2.10 | 1.86 | 2.57 | 2.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.08

- Top 1% of name-days: 970% of the gross P&L (12% of the absolute contributions); top 10 names: -122%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.11% against -0.15%).
- Against the market: long side 0.28% a year (Sharpe 0.18), short side -0.46% (Sharpe -0.22; positive = its names lagged the market); long share -160%. Raw: long 8.16%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -269% | 0.41% | 0.42 | 0.30 |
| mid | 215% | -0.33% | -0.29 | 0.35 |
| high | 155% | -0.24% | -0.28 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.080% | 52.1% | 2420 |
| TTD@2016-09-21 | TTD | 0.064% | -41.4% | 1039 |
| ADPT@2014-06-25 | ADPT | -0.059% | 38.2% | 420 |
| AMD@2004-01-02 | AMD | 0.055% | -35.9% | 1263 |
| STMP@2004-01-02 |  | 0.054% | -34.7% | 2286 |
| ALGN@2004-01-02 | ALGN | 0.053% | -34.4% | 2373 |
| REGI@2012-01-19 | REGI | 0.052% | -33.8% | 1382 |
| EPAM@2012-02-08 | EPAM | 0.051% | -33.2% | 2098 |
| EXAS@2004-01-02 | EXAS | -0.050% | 32.2% | 2280 |
| FLGT@2016-09-29 | FLGT | 0.047% | -30.6% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00131 | 281.1% | -0.3685% | 23.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00089 | 295.4% | -0.2627% | 17.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00120 | 171.6% | -0.2064% | 13.4% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00295 | 66.2% | 0.1951% | -12.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00104 | 170.8% | -0.1783% | 11.6% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00249 | -68.0% | -0.1696% | 11.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00174 | 91.1% | 0.1582% | -10.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00132 | 114.4% | -0.1515% | 9.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00153 | 97.6% | -0.1492% | 9.7% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00251 | -57.4% | -0.1440% | 9.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.36 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **87,873**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
