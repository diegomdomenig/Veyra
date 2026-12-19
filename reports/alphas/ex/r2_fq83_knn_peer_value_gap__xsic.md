# r2_fq83_knn_peer_value_gap__xsic

Rank of the main score less its fit on the rank of __ctrl_sic: what the kNN peers add over the industry median.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.01 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 377% / 12% / -294% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -2.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0019 / -2.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / -1.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.06 | 0.03 |
| residual Sharpe after momentum and reversal | -0.01 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.01 |
| rank IC x 100 | -0.19 | -0.28 |
| IC t-stat | -2.07 | -2.62 |
| P&L t-stat, gross, unsmoothed | 0.18 | 0.08 |
| Sharpe, gross, best-net half-life | -0.11 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.39 |
| best-net half-life | 20 | 20 |
| style R² | 0.20 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.06 | **-0.01** | -0.09 | 0.09 | 0.09 |
| unsmoothed (h0) | 0.06 | -0.01 | -0.09 | 0.09 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.13 | 0.07 | 0.09 | -0.09 | 0.20 | -0.28 | -0.08 | -0.09 | -0.09 | 0.06 | 0.19 | 0.02 | 0.13 | 0.09 | 0.20 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.06 | -1.21% | 1.06% | 8.4% |
| 2 | -0.49 | -0.03 | -0.85% | 0.54% | 4.3% |
| 5 | -0.46 | -0.07 | -0.79% | 0.42% | 3.4% |
| 10 | -0.47 | -0.11 | -0.80% | 0.36% | 2.9% |
| 20 | -0.44 | -0.11 | -0.76% | 0.32% | 2.6% |
| 40 | -0.47 | -0.14 | -0.79% | 0.30% | 2.4% |
| 60 | -0.52 | -0.20 | -0.88% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.20 | -0.20 | -0.19 | -0.20 | -0.21 | -0.22 | -0.23 | -0.23 | -0.23 | -0.23 | -0.22 | -0.23 | -0.24 | -0.24 | -0.25 | -0.25 | -0.27 | -0.28 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.10 | -0.94 | 0.10 | -0.94 | -0.18 | -0.61 |
| 2013 | 0.02 | 0.66 | -0.44 | 0.66 | -0.44 | 1.07 | 0.62 |
| 2014 | -0.07 | -0.25 | -1.03 | -0.25 | -1.03 | -0.60 | -0.91 |
| 2015 | -0.79 | -1.26 | -2.04 | -1.26 | -2.04 | -1.11 | -1.43 |
| 2016 | 0.17 | 0.64 | -0.13 | 0.64 | -0.13 | 0.45 | 0.12 |
| 2017 | 0.01 | 1.03 | 0.07 | 1.03 | 0.07 | 0.99 | 0.59 |
| 2018 | -0.51 | -0.21 | -1.06 | -0.21 | -1.06 | -0.13 | -0.51 |
| 2019 | -0.75 | -1.97 | -2.73 | -1.97 | -2.73 | -1.91 | -2.25 |
| 2020 | 0.13 | 1.45 | 0.95 | 1.45 | 0.95 | 0.88 | 0.61 |
| 2021 | -0.10 | -0.15 | -0.73 | -0.15 | -0.73 | -0.44 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.06

- Top 1% of name-days: 377% of the gross P&L (12% of the absolute contributions); top 10 names: -294%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.12% against 0.10%).
- Against the market: long side 1.00% a year (Sharpe 0.61), short side -0.90% (Sharpe -0.50; positive = its names lagged the market); long share 1012%. Raw: long 8.88%, short -8.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -160% | -0.16% | -0.15 | 0.33 |
| mid | 5% | 0.00% | 0.00 | 0.34 |
| high | 255% | 0.26% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.106% | -105.8% | 544 |
| GME@2004-01-02 | GME | -0.103% | -102.2% | 2221 |
| ITMN@2004-01-02 |  | 0.083% | 82.2% | 628 |
| CVNA@2017-04-28 | CVNA | -0.078% | -77.7% | 883 |
| ETSY@2015-04-16 | ETSY | 0.067% | 66.1% | 1429 |
| FLGT@2016-09-29 | FLGT | 0.066% | 65.2% | 422 |
| TSLA@2010-06-29 | TSLA | -0.061% | -60.5% | 2477 |
| LII@2004-01-02 | LII | -0.055% | -55.1% | 2517 |
| POOL@2004-01-02 | POOL | -0.054% | -53.9% | 2517 |
| TTC@2004-01-02 | TTC | -0.052% | -52.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00325 | 170.8% | 0.5558% | 55.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00287 | 151.2% | -0.4341% | -43.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00280 | 134.8% | -0.3777% | -37.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00332 | 92.7% | -0.3077% | -30.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00357 | 85.3% | 0.3048% | 30.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00214 | 130.0% | 0.2777% | 27.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00295 | 67.9% | -0.2005% | -19.9% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00281 | -60.0% | 0.1683% | 16.7% |  |
| 2015-12-09 | VRA@2010-10-21 | VRA | -0.00347 | 46.1% | -0.1602% | -15.9% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00188 | 81.4% | -0.1529% | -15.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.28 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **80,670**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
