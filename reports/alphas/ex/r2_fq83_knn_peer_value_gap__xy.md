# r2_fq83_knn_peer_value_gap__xy

Rank of the main score less its fit on the rank of the firm's own multiple (__ctrl_y): the peers' multiple at equal own multiple.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 182% / 11% / -61% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -1.96 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0019 / -1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / -0.97% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.18 |
| residual Sharpe after momentum and reversal | 0.26 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.18 |
| rank IC x 100 | -0.19 | -0.26 |
| IC t-stat | -1.96 | -2.34 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.55 |
| Sharpe, gross, best-net half-life | -0.01 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.30 |
| best-net half-life | 20 | 2 |
| style R² | 0.34 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.26** | -0.17 | 0.09 | 0.23 |
| unsmoothed (h0) | 0.22 | 0.26 | -0.17 | 0.09 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.12 | -0.04 | 0.07 | -0.07 | 0.17 | -0.48 | -0.04 | -0.26 | -0.07 | 0.18 | 0.32 | 0.19 | 0.27 | -0.05 | 0.34 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.22 | -0.83% | 0.97% | 7.7% |
| 2 | -0.35 | 0.09 | -0.61% | 0.52% | 4.1% |
| 5 | -0.35 | 0.03 | -0.61% | 0.41% | 3.3% |
| 10 | -0.36 | -0.01 | -0.62% | 0.36% | 2.8% |
| 20 | -0.34 | -0.01 | -0.59% | 0.32% | 2.5% |
| 40 | -0.35 | -0.04 | -0.62% | 0.29% | 2.3% |
| 60 | -0.40 | -0.09 | -0.70% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.21 | -0.22 | -0.22 | -0.23 | -0.24 | -0.24 | -0.24 | -0.26 | -0.25 | -0.26 | -0.25 | -0.26 | -0.27 | -0.28 | -0.28 | -0.28 | -0.30 | -0.30 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.15 | 0.19 | 1.15 | 0.19 | 0.29 | -0.13 |
| 2013 | 0.03 | 0.40 | -0.64 | 0.40 | -0.64 | 0.71 | 0.25 |
| 2014 | -0.20 | -0.84 | -1.59 | -0.84 | -1.59 | -1.07 | -1.40 |
| 2015 | -0.80 | -1.38 | -2.07 | -1.38 | -2.07 | -1.24 | -1.54 |
| 2016 | 0.25 | 1.17 | 0.50 | 1.17 | 0.50 | 1.12 | 0.81 |
| 2017 | -0.05 | 0.91 | 0.06 | 0.91 | 0.06 | 0.72 | 0.34 |
| 2018 | -0.53 | -0.45 | -1.21 | -0.45 | -1.21 | -0.33 | -0.70 |
| 2019 | -0.75 | -1.09 | -1.71 | -1.09 | -1.71 | -1.24 | -1.54 |
| 2020 | 0.03 | 1.35 | 0.87 | 1.35 | 0.87 | 0.67 | 0.40 |
| 2021 | -0.10 | 0.70 | 0.06 | 0.70 | 0.06 | 0.40 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: 182% of the gross P&L (11% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.40% against 0.38%).
- Against the market: long side 1.14% a year (Sharpe 0.77), short side -0.76% (Sharpe -0.42; positive = its names lagged the market); long share 297%. Raw: long 9.02%, short -8.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.08% | 0.08 | 0.33 |
| mid | -4% | -0.02% | -0.01 | 0.33 |
| high | 83% | 0.32% | 0.29 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.069% | -18.0% | 2221 |
| STRP@2013-08-01 |  | -0.068% | -17.7% | 544 |
| AMD@2004-01-02 | AMD | -0.056% | -14.7% | 1513 |
| FLGT@2016-09-29 | FLGT | 0.056% | 14.7% | 422 |
| ETSY@2015-04-16 | ETSY | 0.052% | 13.4% | 1429 |
| JAH@2004-01-02 |  | 0.051% | 13.3% | 1080 |
| ABMD@2004-01-02 | ABMD | -0.050% | -13.0% | 2391 |
| EPAM@2012-02-08 | EPAM | -0.050% | -12.9% | 2079 |
| PPC@2009-12-29 | PPC | -0.049% | -12.9% | 2394 |
| LII@2004-01-02 | LII | -0.049% | -12.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00198 | 170.8% | 0.3378% | 8.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00180 | 151.2% | -0.2727% | -7.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00196 | 134.8% | -0.2641% | -6.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00161 | 130.0% | 0.2091% | 5.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00230 | 85.3% | 0.1963% | 5.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00110 | 172.2% | -0.1891% | -4.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00199 | 92.7% | -0.1844% | -4.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00156 | 99.8% | -0.1559% | -4.1% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00192 | 75.0% | -0.1438% | -3.8% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00263 | 54.5% | -0.1432% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.31 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **81,265**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
