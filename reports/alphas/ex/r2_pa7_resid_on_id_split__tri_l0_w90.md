# r2_pa7_resid_on_id_split__tri_l0_w90

__tri_l0 with a 90-session kernel (plateau check).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.16 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.47 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 7.9% |
| cost-model cost a year | 2.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 1.00% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.70 |
| residual Sharpe after momentum and reversal | 0.55 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.73 |
| rank IC x 100 | 0.20 | 0.20 |
| IC t-stat | 2.16 | 1.97 |
| P&L t-stat, gross, unsmoothed | 2.47 | 2.04 |
| Sharpe, gross, best-net half-life | 0.88 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.25 |
| best-net half-life | 5 | 20 |
| style R² | 0.39 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **0.55** | 0.07 | 0.46 | 0.51 |
| unsmoothed (h0) | 0.98 | 0.55 | 0.07 | 0.46 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.27 | 0.05 | -0.14 | 0.07 | 0.27 | 0.11 | -0.52 | 0.07 | -0.12 | -0.00 | 0.10 | 0.09 | 0.09 | 0.09 | 0.39 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.98 | -0.83% | 2.97% | 23.6% |
| 2 | 0.17 | 0.93 | 0.37% | 1.37% | 10.9% |
| 5 | 0.26 | 0.88 | 0.51% | 0.99% | 7.9% |
| 10 | 0.26 | 0.81 | 0.49% | 0.83% | 6.5% |
| 20 | 0.23 | 0.74 | 0.44% | 0.73% | 5.8% |
| 40 | 0.18 | 0.65 | 0.37% | 0.67% | 5.3% |
| 60 | 0.17 | 0.62 | 0.35% | 0.65% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.22 | 0.22 | 0.20 | 0.18 | 0.20 | 0.18 | 0.18 | 0.19 | 0.18 | 0.20 | 0.16 | 0.13 | 0.14 | 0.13 | 0.13 | 0.12 | 0.11 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 1.32 | -1.32 | 1.32 | -1.32 | 1.38 | 0.36 |
| 2013 | 0.50 | 1.42 | -1.94 | 1.42 | -1.94 | 0.79 | -0.49 |
| 2014 | 0.22 | 0.10 | -1.99 | 0.10 | -1.99 | 0.05 | -0.83 |
| 2015 | -0.11 | -0.28 | -2.56 | -0.28 | -2.56 | -0.73 | -1.62 |
| 2016 | 0.29 | 1.07 | -1.01 | 1.07 | -1.01 | 1.48 | 0.62 |
| 2017 | 0.21 | 1.12 | -1.80 | 1.12 | -1.80 | 0.42 | -0.65 |
| 2018 | 0.17 | 1.35 | -1.17 | 1.35 | -1.17 | 0.40 | -0.59 |
| 2019 | 0.01 | 0.28 | -2.27 | 0.28 | -2.27 | 1.51 | 0.53 |
| 2020 | 0.32 | 1.74 | 1.19 | 1.74 | 1.19 | 1.33 | 1.05 |
| 2021 | 0.32 | 2.31 | 0.85 | 2.31 | 0.85 | 2.49 | 1.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: 63% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.39% against 2.39%).
- Against the market: long side 1.06% a year (Sharpe 0.86), short side 1.33% (Sharpe 1.03; positive = its names lagged the market); long share 44%. Raw: long 8.94%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.70% | 0.74 | 0.33 |
| mid | 37% | 0.88% | 0.85 | 0.33 |
| high | 34% | 0.81% | 0.79 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.032% | 1.4% | 2135 |
| KRA@2009-12-17 | KRA | -0.031% | -1.3% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.031% | 1.3% | 1747 |
| ITCI@2014-01-31 | ITCI | 0.029% | 1.2% | 1521 |
| MNK@2013-07-01 | MNK | -0.028% | -1.2% | 1227 |
| TGI@2004-01-02 | TGI | 0.028% | 1.2% | 2517 |
| TLRY@2018-07-19 | TLRY | 0.027% | 1.1% | 438 |
| X@2004-01-02 | X | -0.026% | -1.1% | 2517 |
| SIG@2004-11-16 | SIG | 0.026% | 1.1% | 2517 |
| INSM@2004-01-02 | INSM | 0.024% | 1.0% | 1957 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00094 | 170.8% | 0.1609% | 0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00119 | 103.9% | 0.1242% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00068 | 171.6% | 0.1172% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00090 | 130.0% | 0.1172% | 0.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00110 | 101.1% | 0.1111% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00112 | 95.1% | -0.1068% | -0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00088 | 120.1% | -0.1063% | -0.4% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00176 | 55.7% | -0.0978% | -0.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00107 | -89.9% | -0.0963% | -0.4% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00102 | 92.8% | -0.0949% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.17 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **22,304**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
