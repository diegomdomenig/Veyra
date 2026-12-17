# r2_pr17_predicted_jump_premium__annual_w14

As __annual with a wider window, -14..+3.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 106% / 15% / 26% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.04 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 1.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 1.04 |
| residual Sharpe after momentum and reversal | 0.96 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.95 |
| rank IC x 100 | 0.16 | 0.19 |
| IC t-stat | 1.47 | 1.88 |
| P&L t-stat, gross, unsmoothed | 3.18 | 3.04 |
| Sharpe, gross, best-net half-life | 0.33 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **0.96** | 0.01 | 0.04 | 0.01 |
| unsmoothed (h0) | 1.05 | 0.96 | 0.01 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | -0.07 | 0.01 | -0.00 | 0.09 | -0.12 | -0.06 | -0.26 | 0.09 | 0.04 | 0.06 | 0.17 | 0.06 | -0.10 | 0.12 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | 1.05 | -1.39% | 2.54% | 20.2% |
| 2 | -0.60 | 0.88 | -0.82% | 1.78% | 14.1% |
| 5 | -0.74 | 0.54 | -1.00% | 1.48% | 11.8% |
| 10 | -0.85 | 0.27 | -1.12% | 1.23% | 9.8% |
| 20 | -0.76 | 0.16 | -1.02% | 0.98% | 7.8% |
| 40 | -0.47 | 0.24 | -0.67% | 0.76% | 6.0% |
| 60 | -0.26 | 0.33 | -0.40% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.07 | 0.06 | 0.02 | -0.04 | -0.10 | -0.17 | -0.16 | -0.17 | -0.21 | -0.22 | -0.18 | -0.19 | -0.19 | -0.15 | -0.18 | -0.13 | -0.18 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.03 | -0.32 | 2.03 | -0.32 | 0.18 | -0.37 |
| 2013 | -0.07 | -1.27 | -4.48 | -1.27 | -4.48 | 0.56 | -0.25 |
| 2014 | 0.29 | 1.66 | -0.75 | 1.66 | -0.75 | 0.09 | -0.68 |
| 2015 | 0.67 | 0.69 | -1.66 | 0.69 | -1.66 | 0.51 | -0.05 |
| 2016 | 0.61 | 3.15 | 0.66 | 3.15 | 0.66 | 1.92 | 1.37 |
| 2017 | -0.19 | 0.76 | -1.64 | 0.76 | -1.64 | -0.46 | -1.20 |
| 2018 | -0.25 | -0.31 | -2.80 | -0.31 | -2.80 | -1.19 | -1.93 |
| 2019 | -0.07 | 0.64 | -1.73 | 0.64 | -1.73 | -1.05 | -1.76 |
| 2020 | 0.14 | 2.41 | 1.14 | 2.41 | 1.14 | -0.29 | -0.73 |
| 2021 | 0.07 | -0.21 | -2.02 | -0.21 | -2.02 | 2.25 | 1.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 106% of the gross P&L (15% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.18% against 1.40%).
- Against the market: long side 1.44% a year (Sharpe 1.07), short side -0.02% (Sharpe -0.03; positive = its names lagged the market); long share 101%. Raw: long 9.26%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.58% | 0.64 | 0.32 |
| mid | 37% | 0.52% | 0.65 | 0.33 |
| high | 21% | 0.30% | 0.41 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.069% | 4.9% | 1412 |
| GEB@2004-01-02 | INO | 0.051% | 3.7% | 1122 |
| BBBY@2004-01-02 | BBBY | -0.044% | -3.2% | 2496 |
| CIR@2004-01-02 | CIR | 0.043% | 3.1% | 2454 |
| GIII@2004-01-02 | GIII | 0.043% | 3.1% | 2517 |
| IDIX@2004-07-22 |  | 0.042% | 3.0% | 314 |
| AVII@2004-01-02 | SRPT | 0.042% | 3.0% | 2328 |
| CONN@2004-01-02 | CONN | 0.040% | 2.8% | 1970 |
| MOV@2004-01-02 | MOV | 0.037% | 2.6% | 2517 |
| GME@2004-01-02 | GME | 0.037% | 2.6% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00294 | 193.5% | 0.5697% | 4.1% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00228 | 229.0% | 0.5218% | 3.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00262 | 146.0% | 0.3829% | 2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00177 | 171.6% | 0.3040% | 2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00138 | 199.7% | 0.2756% | 2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 230.9% | 0.2379% | 1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00179 | 121.7% | 0.2173% | 1.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00222 | 86.9% | 0.1932% | 1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00152 | 124.5% | 0.1894% | 1.4% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00214 | -82.8% | -0.1776% | -1.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.08 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **3,726**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
