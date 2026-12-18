# r2_pa7_resid_on_id_split__tri_1530_w120

__tri_1530 with a 120-session kernel (plateau check).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.26** |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.34 / 1.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.44 |
| IC t-stat (Newey-West, 10 lags) | 3.99 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 3.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.38 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.35% |
| daily turnover | 6.7% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 1.27% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.26 | 0.98 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.26 | 0.98 |
| residual Sharpe after momentum and reversal | 0.95 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 1.03 |
| rank IC x 100 | 0.40 | 0.42 |
| IC t-stat | 3.99 | 3.91 |
| P&L t-stat, gross, unsmoothed | 3.38 | 2.97 |
| Sharpe, gross, best-net half-life | 1.15 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.51 |
| best-net half-life | 5 | 5 |
| style R² | 0.41 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.26 | **0.95** | 0.06 | 0.50 | 0.49 |
| unsmoothed (h0) | 1.26 | 0.95 | 0.06 | 0.50 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.27 | 0.06 | -0.15 | 0.08 | 0.27 | 0.07 | -0.54 | 0.07 | -0.14 | 0.01 | 0.11 | 0.11 | 0.09 | 0.09 | 0.41 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 1.26 | 0.59% | 2.58% | 20.5% |
| 2 | 0.62 | 1.22 | 1.48% | 1.18% | 9.4% |
| 5 | 0.63 | 1.15 | 1.35% | 0.84% | 6.7% |
| 10 | 0.55 | 1.02 | 1.09% | 0.69% | 5.5% |
| 20 | 0.42 | 0.86 | 0.80% | 0.60% | 4.8% |
| 40 | 0.33 | 0.75 | 0.64% | 0.55% | 4.4% |
| 60 | 0.31 | 0.71 | 0.60% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.32 | 0.31 | 0.30 | 0.30 | 0.29 | 0.28 | 0.26 | 0.24 | 0.23 | 0.20 | 0.19 | 0.16 | 0.13 | 0.13 | 0.12 | 0.12 | 0.08 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 2.62 | 0.41 | 2.62 | 0.41 | 3.41 | 2.56 |
| 2013 | 0.43 | 2.18 | -0.61 | 2.18 | -0.61 | 1.79 | 0.72 |
| 2014 | 0.48 | 0.87 | -0.98 | 0.87 | -0.98 | 0.42 | -0.34 |
| 2015 | 0.20 | 0.61 | -1.24 | 0.61 | -1.24 | 0.17 | -0.58 |
| 2016 | 0.63 | 2.22 | 0.47 | 2.22 | 0.47 | 1.93 | 1.19 |
| 2017 | 0.44 | 1.30 | -0.88 | 1.30 | -0.88 | 0.93 | 0.08 |
| 2018 | 0.23 | 1.42 | -0.64 | 1.42 | -0.64 | 0.27 | -0.51 |
| 2019 | 0.25 | 0.96 | -1.02 | 0.96 | -1.02 | 1.04 | 0.28 |
| 2020 | 0.74 | 1.89 | 1.46 | 1.89 | 1.46 | 1.58 | 1.35 |
| 2021 | 0.24 | 1.84 | 0.61 | 1.84 | 0.61 | 1.82 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.26

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 3.46% against 3.42%).
- Against the market: long side 1.84% a year (Sharpe 1.31), short side 1.58% (Sharpe 1.12; positive = its names lagged the market); long share 54%. Raw: long 9.72%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.24% | 1.21 | 0.32 |
| mid | 36% | 1.25% | 1.12 | 0.34 |
| high | 27% | 0.93% | 0.82 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.038% | 1.1% | 1406 |
| PBYI@2012-10-19 | PBYI | -0.033% | -1.0% | 1855 |
| X@2004-01-02 | X | -0.033% | -1.0% | 2517 |
| TGI@2004-01-02 | TGI | 0.032% | 0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.031% | 0.9% | 1933 |
| MUR@2004-01-02 | MUR | 0.028% | 0.8% | 2517 |
| STRP@2013-08-01 |  | -0.028% | -0.8% | 467 |
| TLRY@2018-07-19 | TLRY | 0.027% | 0.8% | 487 |
| MNK@2013-07-01 | MNK | -0.024% | -0.7% | 1204 |
| MTW@2004-01-02 | MTW | 0.024% | 0.7% | 2313 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00077 | 295.4% | -0.2283% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 230.9% | 0.1907% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00098 | 151.2% | -0.1478% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1341% | 0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00077 | 170.8% | 0.1314% | 0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00108 | 120.1% | -0.1298% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1278% | 0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00074 | 168.1% | -0.1246% | -0.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00111 | 101.1% | 0.1123% | 0.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00055 | 193.5% | -0.1073% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.29 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **22,794**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
