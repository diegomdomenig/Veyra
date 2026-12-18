# r2_pa7_resid_on_id_split__tri_l0_w120

__tri_l0 with a 120-session kernel (plateau check).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.25** |
| Sharpe, gross, unsmoothed | 1.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.32 / 1.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 3.43 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.23 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 6.7% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 1.24% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.25 | 0.97 |
| residual Sharpe after momentum and reversal | 0.94 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.32 | 1.01 |
| rank IC x 100 | 0.32 | 0.35 |
| IC t-stat | 3.43 | 3.43 |
| P&L t-stat, gross, unsmoothed | 3.23 | 2.87 |
| Sharpe, gross, best-net half-life | 1.13 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.48 |
| best-net half-life | 5 | 5 |
| style R² | 0.36 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.25 | **0.94** | 0.05 | 0.45 | 0.46 |
| unsmoothed (h0) | 1.25 | 0.94 | 0.05 | 0.45 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.27 | 0.05 | -0.15 | 0.08 | 0.27 | 0.05 | -0.49 | 0.06 | -0.14 | 0.01 | 0.11 | 0.12 | 0.09 | 0.08 | 0.36 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 1.25 | 0.30% | 2.57% | 20.4% |
| 2 | 0.57 | 1.22 | 1.26% | 1.18% | 9.4% |
| 5 | 0.59 | 1.13 | 1.19% | 0.84% | 6.7% |
| 10 | 0.50 | 0.99 | 0.97% | 0.69% | 5.5% |
| 20 | 0.39 | 0.84 | 0.73% | 0.60% | 4.8% |
| 40 | 0.31 | 0.73 | 0.58% | 0.55% | 4.4% |
| 60 | 0.28 | 0.69 | 0.54% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.32 | 0.31 | 0.29 | 0.29 | 0.28 | 0.25 | 0.24 | 0.23 | 0.20 | 0.19 | 0.16 | 0.14 | 0.12 | 0.13 | 0.12 | 0.09 | 0.07 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 3.21 | 0.98 | 3.21 | 0.98 | 3.47 | 2.60 |
| 2013 | 0.30 | 1.67 | -1.17 | 1.67 | -1.17 | 1.62 | 0.54 |
| 2014 | 0.38 | 0.61 | -1.30 | 0.61 | -1.30 | 0.40 | -0.39 |
| 2015 | 0.09 | 0.33 | -1.59 | 0.33 | -1.59 | 0.12 | -0.64 |
| 2016 | 0.49 | 1.81 | -0.02 | 1.81 | -0.02 | 1.88 | 1.12 |
| 2017 | 0.39 | 1.50 | -0.67 | 1.50 | -0.67 | 1.02 | 0.18 |
| 2018 | 0.21 | 1.31 | -0.76 | 1.31 | -0.76 | 0.25 | -0.54 |
| 2019 | 0.15 | 0.90 | -1.14 | 0.90 | -1.14 | 1.09 | 0.31 |
| 2020 | 0.56 | 1.87 | 1.40 | 1.87 | 1.40 | 1.45 | 1.21 |
| 2021 | 0.21 | 2.03 | 0.64 | 2.03 | 0.64 | 1.84 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.25

- Top 1% of name-days: 49% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.32 (return a year 3.13% against 3.11%).
- Against the market: long side 1.56% a year (Sharpe 1.23), short side 1.55% (Sharpe 1.17; positive = its names lagged the market); long share 50%. Raw: long 9.44%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.93% | 0.96 | 0.33 |
| mid | 38% | 1.17% | 1.14 | 0.33 |
| high | 32% | 1.00% | 0.94 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.035% | 1.1% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.032% | 1.0% | 1405 |
| PBYI@2012-10-19 | PBYI | -0.031% | -1.0% | 1854 |
| TLRY@2018-07-19 | TLRY | 0.031% | 1.0% | 488 |
| INSM@2004-01-02 | INSM | 0.031% | 1.0% | 1933 |
| MUR@2004-01-02 | MUR | 0.030% | 1.0% | 2517 |
| X@2004-01-02 | X | -0.029% | -0.9% | 2517 |
| ECOM@2013-05-23 | ECOM | 0.024% | 0.8% | 574 |
| STRP@2013-08-01 |  | -0.024% | -0.8% | 467 |
| ALNY@2004-05-28 | ALNY | 0.023% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00073 | 295.4% | -0.2152% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 230.9% | 0.1848% | 0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00087 | 172.2% | 0.1499% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00109 | 120.1% | -0.1312% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1254% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00081 | 151.2% | -0.1228% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00063 | 193.5% | -0.1212% | -0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00068 | 170.8% | 0.1161% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 130.4% | 0.1104% | 0.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00108 | 101.1% | 0.1096% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.24 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **21,394**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
