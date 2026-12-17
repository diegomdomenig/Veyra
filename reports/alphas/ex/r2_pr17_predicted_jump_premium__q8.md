# r2_pr17_predicted_jump_premium__q8

As the main one over quarters 1-8 (P >= 0.5).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 361% / 42% / 22% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.66 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.82 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / -0.53% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.35 |
| residual Sharpe after momentum and reversal | 0.42 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.38 |
| rank IC x 100 | -0.12 | -0.12 |
| IC t-stat | -0.66 | -0.76 |
| P&L t-stat, gross, unsmoothed | 1.38 | 1.08 |
| Sharpe, gross, best-net half-life | 0.32 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.43 | **0.42** | -0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.43 | 0.42 | -0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | -0.26 | 0.11 | -0.05 | -0.09 | -0.15 | 0.05 | -0.19 | 0.08 | 0.08 | 0.05 | 0.29 | 0.05 | -0.17 | 0.16 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.43 | -3.56% | 5.17% | 41.0% |
| 2 | -0.60 | 0.26 | -2.19% | 2.87% | 22.8% |
| 5 | -0.65 | 0.13 | -1.71% | 1.81% | 14.4% |
| 10 | -0.68 | 0.09 | -1.24% | 1.15% | 9.1% |
| 20 | -0.49 | 0.22 | -0.68% | 0.74% | 5.9% |
| 40 | -0.29 | 0.29 | -0.38% | 0.50% | 4.0% |
| 60 | -0.20 | 0.32 | -0.25% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.15 | -0.13 | -0.10 | -0.04 | -0.17 | -0.27 | -0.27 | -0.38 | -0.40 | -0.32 | -0.32 | -0.35 | -0.39 | -0.42 | -0.34 | -0.46 | -0.40 | -0.23 | -0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 0.81 | -0.69 | 0.81 | -0.69 | -1.06 | -1.60 |
| 2013 | 0.05 | -0.30 | -1.94 | -0.30 | -1.94 | -0.60 | -1.22 |
| 2014 | 0.34 | 2.33 | 0.59 | 2.33 | 0.59 | 1.75 | 1.15 |
| 2015 | 0.13 | 0.18 | -1.10 | 0.18 | -1.10 | 1.81 | 1.31 |
| 2016 | -0.09 | 2.18 | 0.95 | 2.18 | 0.95 | 2.13 | 1.60 |
| 2017 | -0.54 | 1.22 | -0.06 | 1.22 | -0.06 | -0.49 | -1.01 |
| 2018 | -0.76 | -0.50 | -1.91 | -0.50 | -1.91 | -0.21 | -0.73 |
| 2019 | -0.37 | -0.51 | -1.80 | -0.51 | -1.80 | -0.62 | -1.22 |
| 2020 | -0.90 | 1.74 | 0.74 | 1.74 | 0.74 | -0.56 | -1.00 |
| 2021 | 0.62 | -1.79 | -2.78 | -1.79 | -2.78 | 1.03 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.43

- Top 1% of name-days: 361% of the gross P&L (42% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.98% against 1.85%).
- Against the market: long side 1.64% a year (Sharpe 0.34), short side 0.24% (Sharpe 0.12; positive = its names lagged the market); long share 87%. Raw: long 9.41%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.73% | 0.27 | 0.29 |
| mid | 48% | 0.88% | 0.32 | 0.32 |
| high | 13% | 0.24% | 0.09 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | -0.569% | -30.7% | 2495 |
| GIII@2004-01-02 | GIII | 0.357% | 19.3% | 2516 |
| STZ@2004-01-02 | STZ | 0.325% | 17.5% | 2516 |
| AYI@2004-01-02 | AYI | 0.278% | 15.0% | 2516 |
| BWS@2004-01-02 | CAL | 0.271% | 14.6% | 2516 |
| SCS@2004-01-02 | SCS | -0.249% | -13.5% | 2516 |
| DRI@2004-01-02 | DRI | -0.213% | -11.5% | 2516 |
| NKE@2004-01-02 | NKE | 0.213% | 11.5% | 2516 |
| FATE@2013-10-01 | FATE | 0.182% | 9.8% | 591 |
| FOSL@2004-01-02 | FOSL | -0.180% | -9.7% | 2053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-22 | SCS@2004-01-02 | SCS | 0.11275 | -22.9% | -2.5858% | -14.0% |  |
| 2021-12-21 | RAD@2004-01-02 | RAD | 0.10205 | 21.4% | 2.1809% | 11.8% |  |
| 2020-03-24 | AYI@2004-01-02 | AYI | 0.10377 | 18.2% | 1.8906% | 10.2% |  |
| 2021-09-30 | BBBY@2004-01-02 | BBBY | 0.07844 | -22.2% | -1.7401% | -9.4% |  |
| 2021-03-31 | AYI@2004-01-02 | AYI | 0.11073 | 13.3% | 1.4746% | 8.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.03083 | 46.8% | 1.4427% | 7.8% |  |
| 2021-06-25 | NKE@2004-01-02 | NKE | 0.09011 | 15.5% | 1.3996% | 7.6% |  |
| 2021-12-03 | DOCU@2018-04-27 | DOCU | 0.03192 | -42.2% | -1.3479% | -7.3% |  |
| 2021-06-24 | RAD@2004-01-02 | RAD | 0.09183 | -14.5% | -1.3312% | -7.2% |  |
| 2019-09-25 | SNX@2004-01-02 | SNX | 0.06793 | 17.6% | 1.1947% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.19 | -0.39 |

## Trials

Trials in this window, every evaluation counted: **3,572**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
