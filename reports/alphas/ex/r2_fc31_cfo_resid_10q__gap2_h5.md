# r2_fc31_cfo_resid_10q__gap2_h5

__h5 where the 10-Q came 2 or more business days after the release.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.76** |
| Sharpe, gross, unsmoothed | 1.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.70 / 1.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.77 / 1.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 24% / 12% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 3.62 |
| IC t-stat (Newey-West, 10 lags) | 7.27 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0260 / 7.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.91 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -3.66 |
| annual return, net of 5 bps | 1.14% |
| daily turnover | 22.0% |
| cost-model cost a year | 17.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.18% / 1.87% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.76 | 1.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.76 | 1.65 |
| residual Sharpe after momentum and reversal | 1.70 | 1.62 |
| Sharpe, gross, returns clipped at ±30% | 1.77 | 1.66 |
| rank IC x 100 | 0.47 | 0.46 |
| IC t-stat | 7.27 | 7.22 |
| P&L t-stat, gross, unsmoothed | 4.91 | 4.59 |
| Sharpe, gross, best-net half-life | 1.40 | 1.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.28 |
| best-net half-life | 2 | 0 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.76 | **1.70** | 0.06 | 0.05 | 0.01 |
| unsmoothed (h0) | 1.76 | 1.70 | 0.06 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | 0.01 | -0.00 | -0.01 | 0.01 | 0.05 | -0.09 | -0.01 | 0.03 | -0.01 | -0.02 | -0.01 | -0.02 | 0.03 | 0.02 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 1.76 | 1.12% | 4.60% | 36.5% |
| 2 | 0.39 | 1.40 | 1.14% | 2.77% | 22.0% |
| 5 | 0.07 | 1.13 | 0.14% | 1.85% | 14.7% |
| 10 | -0.07 | 0.94 | -0.11% | 1.44% | 11.5% |
| 20 | -0.17 | 0.48 | -0.23% | 0.62% | 4.9% |
| 40 | -0.16 | 0.35 | -0.22% | 0.44% | 3.5% |
| 60 | -0.17 | 0.31 | -0.23% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.27 | 0.31 | 0.17 | 0.09 | 0.15 | 0.10 | 0.07 | 0.12 | 0.10 | 0.12 | 0.07 | 0.14 | 0.05 | 0.01 | 0.00 | 0.06 | 0.08 | 0.13 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.69 | 1.92 | -0.44 | 1.92 | -0.44 | 1.89 | 0.32 |
| 2013 | 0.42 | 1.60 | -0.63 | 1.60 | -0.63 | 0.54 | -0.91 |
| 2014 | 0.12 | 1.00 | -0.79 | 1.00 | -0.79 | -0.40 | -1.87 |
| 2015 | 0.50 | 3.13 | 0.98 | 3.13 | 0.98 | 2.87 | 1.53 |
| 2016 | 0.64 | 2.58 | 0.90 | 2.58 | 0.90 | 2.48 | 1.19 |
| 2017 | 1.18 | 2.15 | 0.62 | 2.15 | 0.62 | 3.73 | 2.55 |
| 2018 | 0.49 | 1.17 | -0.42 | 1.17 | -0.42 | 0.09 | -0.97 |
| 2019 | 0.59 | 1.22 | -0.57 | 1.22 | -0.57 | 1.69 | 0.50 |
| 2020 | 0.22 | 2.55 | 1.75 | 2.55 | 1.75 | 1.26 | 0.67 |
| 2021 | -0.04 | 1.33 | 0.16 | 1.33 | 0.16 | 1.32 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.76

- Top 1% of name-days: 36% of the gross P&L (24% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.77 (return a year 5.84% against 5.82%).
- Against the market: long side 3.57% a year (Sharpe 1.25), short side 2.25% (Sharpe 0.78; positive = its names lagged the market); long share 61%. Raw: long 4.33%, short 1.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 3.80% | 1.47 | 0.12 |
| mid | 18% | 1.04% | 0.46 | 0.12 |
| high | 17% | 0.98% | 0.50 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.334% | 5.7% | 116 |
| CTRN@2005-05-18 | CTRN | 0.277% | 4.8% | 85 |
| ZIXI@2004-01-02 | ZIXI | 0.266% | 4.6% | 10 |
| DOMO@2018-06-29 | DOMO | 0.240% | 4.1% | 14 |
| CMN@2004-01-02 | CMD | -0.240% | -4.1% | 32 |
| JWN@2004-01-02 | JWN | 0.210% | 3.6% | 118 |
| CLB@2004-01-02 | CLB | -0.209% | -3.6% | 148 |
| PLCE@2004-01-02 | PLCE | -0.193% | -3.3% | 90 |
| ABCB@2004-01-02 | ABCB | 0.187% | 3.2% | 120 |
| LTD@2004-01-02 | LB | -0.186% | -3.2% | 114 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | ABCB@2004-01-02 | ABCB | -0.13387 | -15.0% | 2.0114% | 3.5% |  |
| 2020-04-29 | SLB@2004-01-02 | SLB | 0.13870 | 12.7% | 1.7606% | 3.0% |  |
| 2020-03-16 | AKBA@2014-03-20 | AKBA | 0.11711 | -14.5% | -1.6930% | -2.9% |  |
| 2020-03-19 | SSTI@2017-06-07 | SSTI | 0.05910 | 26.0% | 1.5379% | 2.6% |  |
| 2020-03-18 | TRMR@2013-06-27 | TLRA | -0.07428 | -20.7% | 1.5368% | 2.6% |  |
| 2020-03-18 | TROX@2012-06-18 | TROX | 0.07954 | -19.2% | -1.5290% | -2.6% |  |
| 2020-04-29 | CLB@2004-01-02 | CLB | -0.09232 | 16.4% | -1.5159% | -2.6% |  |
| 2020-06-11 | DDS@2004-01-02 | DDS | -0.11176 | -13.1% | 1.4641% | 2.5% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.06922 | 20.8% | 1.4421% | 2.5% |  |
| 2020-09-03 | IIVI@2004-01-02 | IIVI | 0.12436 | -11.3% | -1.4105% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.45 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **74,902**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
