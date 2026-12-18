# r2_ps45_rule201_trigger_daily__1530_exp_pair

After expiry against near misses: -1 if day t-1 triggered (not again by 15:30 of t), +1 if day t-1 was a near miss (7-10% below) and day t has not triggered by 15:30.

Family PS, catalogue idea PS45; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.14 / 1.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.74 / 1.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 54% / -31% |
| rank IC (1 session ahead), mean | 0.0119 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0278 / 3.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.12 |
| Sharpe, net, traded one session later | -1.53 |
| Sharpe, net of the cost model ($100M) | -4.94 |
| annual return, net of 5 bps | -2.03% |
| daily turnover | 28.7% |
| cost-model cost a year | 19.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.84% / 2.66% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.53.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 0.73 |
| residual Sharpe after momentum and reversal | 1.14 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 1.74 | 1.14 |
| rank IC x 100 | 1.19 | 0.18 |
| IC t-stat | 1.90 | 0.49 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.00 |
| Sharpe, gross, best-net half-life | 0.51 | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.41 |
| best-net half-life | 5 | 40 |
| style R² | 0.19 | 0.91 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **1.14** | -0.12 | 0.29 | 0.02 |
| unsmoothed (h0) | 1.14 | 1.14 | -0.12 | 0.29 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.30 | 0.24 | 0.01 | 0.05 | 0.24 | -0.08 | -0.18 | 0.09 | -0.25 | -0.13 | -0.18 | -0.25 | -0.12 | 0.19 | 0.19 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 1.14 | -10.49% | 20.92% | 166.1% |
| 2 | -0.66 | 1.01 | -2.68% | 6.58% | 52.2% |
| 5 | -0.57 | 0.51 | -2.03% | 3.62% | 28.7% |
| 10 | -0.59 | 0.14 | -2.14% | 2.39% | 19.0% |
| 20 | -0.64 | -0.11 | -2.39% | 1.71% | 13.5% |
| 40 | -0.58 | -0.18 | -2.32% | 1.35% | 10.7% |
| 60 | -0.81 | -0.45 | -3.39% | 1.25% | 9.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.19 | 0.80 | 0.49 | 0.13 | 0.73 | 0.82 | 0.71 | 0.58 | 0.14 | 0.20 | 1.06 | 1.29 | 0.75 | 0.17 | 0.51 | -0.61 | 1.62 | 0.62 | 1.08 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.74 | 3.29 | 0.43 | 3.29 | 0.43 | 0.26 | -0.94 |
| 2023 | 0.64 | -0.25 | -2.18 | -0.25 | -2.18 | 0.72 | -0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: 65% of the gross P&L (54% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 1.74 (return a year 12.32% against 10.68%).
- Against the market: long side 6.11% a year (Sharpe 0.62), short side 4.58% (Sharpe 0.48; positive = its names lagged the market); long share 57%. Raw: long 6.59%, short 4.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 107% | 11.39% | 2.27 | 0.35 |
| mid | -25% | -2.67% | -0.36 | 0.34 |
| high | 18% | 1.96% | 0.46 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | -4.146% | -38.8% | 430 |
| ICPT@2012-10-11 |  | 1.509% | 14.1% | 458 |
| GME@2004-01-02 | GME | -1.400% | -13.1% | 492 |
| AMC@2013-12-18 | AMC | 1.257% | 11.8% | 412 |
| SWTX@2019-09-13 | SWTX | -1.129% | -10.6% | 493 |
| MSTR@2004-01-02 | MSTR | -1.122% | -10.5% | 494 |
| CYTK@2004-04-29 | CYTK | 0.888% | 8.3% | 491 |
| MARA@2014-07-28 | MARA | -0.843% | -7.9% | 476 |
| RNA@2020-06-12 | RNA | 0.840% | 7.9% | 208 |
| APPY@2007-08-28 | RIOT | 0.799% | 7.5% | 417 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.04014 | 198.9% | -7.9851% | -37.6% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.03368 | 79.2% | 2.6679% | 12.6% |  |
| 2023-12-21 | CYTK@2004-04-29 | CYTK | 0.07708 | 25.5% | 1.9637% | 9.2% |  |
| 2022-05-27 | SWTX@2019-09-13 | SWTX | 0.04470 | -40.4% | -1.8081% | -8.5% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.02679 | 57.7% | -1.5446% | -7.3% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.02522 | -53.4% | -1.3470% | -6.3% |  |
| 2022-12-02 | AVXL@2015-10-28 | AVXL | 0.03715 | 35.9% | 1.3321% | 6.3% |  |
| 2022-08-22 | AMC@2013-12-18 | AMC | -0.03112 | -42.0% | 1.3058% | 6.2% |  |
| 2022-01-13 | TXG@2019-09-12 | TXG | 0.10568 | -11.8% | -1.2444% | -5.9% |  |
| 2022-03-22 | GME@2004-01-02 | GME | -0.03956 | 30.7% | -1.2155% | -5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.20 | 1.27 | 1.28 |

## Trials

Trials in this window, every evaluation counted: **3,648**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
