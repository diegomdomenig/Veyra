# r2_fq83_knn_peer_value_gap__xsic_mom

Rank of the main score less its fit on the ranks of __ctrl_sic and 12-1 momentum: what the kNN peers add at equal industry gap and momentum.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.13 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 144% / 12% / -223% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / -1.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.07 | -0.02 |
| residual Sharpe after momentum and reversal | -0.13 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | -0.03 |
| rank IC x 100 | -0.10 | -0.18 |
| IC t-stat | -1.17 | -1.87 |
| P&L t-stat, gross, unsmoothed | 0.23 | -0.06 |
| Sharpe, gross, best-net half-life | -0.13 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.49 |
| best-net half-life | 20 | 20 |
| style R² | 0.11 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.07 | **-0.13** | 0.04 | 0.09 | 0.05 |
| unsmoothed (h0) | 0.07 | -0.13 | 0.04 | 0.09 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.06 | 0.11 | 0.11 | -0.10 | 0.18 | 0.03 | -0.07 | 0.02 | -0.03 | -0.05 | 0.08 | -0.05 | 0.06 | 0.19 | 0.11 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.07 | -1.22% | 1.09% | 8.6% |
| 2 | -0.52 | -0.03 | -0.86% | 0.56% | 4.4% |
| 5 | -0.50 | -0.08 | -0.82% | 0.43% | 3.4% |
| 10 | -0.51 | -0.14 | -0.84% | 0.37% | 2.9% |
| 20 | -0.49 | -0.13 | -0.79% | 0.33% | 2.6% |
| 40 | -0.50 | -0.16 | -0.80% | 0.30% | 2.4% |
| 60 | -0.55 | -0.22 | -0.89% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.11 | -0.11 | -0.11 | -0.12 | -0.13 | -0.13 | -0.14 | -0.15 | -0.15 | -0.15 | -0.15 | -0.15 | -0.16 | -0.17 | -0.18 | -0.18 | -0.19 | -0.20 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.26 | -0.83 | 0.26 | -0.83 | -0.07 | -0.53 |
| 2013 | 0.03 | 0.75 | -0.37 | 0.75 | -0.37 | 1.14 | 0.68 |
| 2014 | -0.00 | -0.12 | -0.94 | -0.12 | -0.94 | -0.65 | -0.98 |
| 2015 | -0.50 | -0.89 | -1.74 | -0.89 | -1.74 | -0.82 | -1.16 |
| 2016 | 0.21 | 0.07 | -0.89 | 0.07 | -0.89 | -0.14 | -0.53 |
| 2017 | 0.18 | 1.16 | 0.26 | 1.16 | 0.26 | 1.24 | 0.87 |
| 2018 | -0.36 | 0.00 | -0.84 | 0.00 | -0.84 | 0.03 | -0.34 |
| 2019 | -0.83 | -2.79 | -3.63 | -2.79 | -3.63 | -2.84 | -3.22 |
| 2020 | 0.21 | 1.44 | 0.89 | 1.44 | 0.89 | 0.87 | 0.57 |
| 2021 | 0.01 | 0.14 | -0.46 | 0.14 | -0.46 | -0.11 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.07

- Top 1% of name-days: 144% of the gross P&L (12% of the absolute contributions); top 10 names: -223%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.16% against 0.12%).
- Against the market: long side 0.91% a year (Sharpe 0.54), short side -0.79% (Sharpe -0.47; positive = its names lagged the market); long share 762%. Raw: long 8.79%, short -8.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -169% | -0.21% | -0.20 | 0.33 |
| mid | 3% | 0.00% | 0.00 | 0.33 |
| high | 267% | 0.33% | 0.34 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.109% | -88.8% | 544 |
| GME@2004-01-02 | GME | -0.099% | -80.5% | 2221 |
| ITMN@2004-01-02 |  | 0.082% | 67.2% | 628 |
| FLGT@2016-09-29 | FLGT | 0.070% | 56.9% | 422 |
| CVNA@2017-04-28 | CVNA | -0.068% | -55.2% | 883 |
| ETSY@2015-04-16 | ETSY | 0.066% | 53.7% | 1429 |
| TSLA@2010-06-29 | TSLA | -0.059% | -48.3% | 2477 |
| LII@2004-01-02 | LII | -0.054% | -44.3% | 2517 |
| POOL@2004-01-02 | POOL | -0.052% | -42.4% | 2517 |
| TTC@2004-01-02 | TTC | -0.051% | -41.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00290 | 170.8% | 0.4945% | 40.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00304 | 151.2% | -0.4604% | -37.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00277 | 134.8% | -0.3733% | -30.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00332 | 92.7% | -0.3078% | -25.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00351 | 85.3% | 0.2997% | 24.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00206 | 130.0% | 0.2679% | 21.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00295 | 67.9% | -0.2002% | -16.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00279 | -60.0% | 0.1674% | 13.7% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00219 | 75.0% | -0.1644% | -13.5% |  |
| 2015-12-09 | VRA@2010-10-21 | VRA | -0.00342 | 46.1% | -0.1577% | -12.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.16 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **81,209**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
