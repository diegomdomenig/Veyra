# r2_pm59_seasonality_resid__e_y2to3

Mean catalogue residual e over years 2-3 (both), over sig_e sqrt(21).

Family PM, catalogue idea PM59; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.45** |
| Sharpe, gross, unsmoothed | -0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.40 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.40 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 12% / 4% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.42 |
| Sharpe, net, traded one session later | -1.08 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -3.17% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.10% / -1.20% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.45 | 0.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.45 | 0.09 |
| residual Sharpe after momentum and reversal | -0.40 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.40 | 0.15 |
| rank IC x 100 | -0.13 | 0.02 |
| IC t-stat | -0.61 | 0.07 |
| P&L t-stat, gross, unsmoothed | -0.60 | 0.13 |
| Sharpe, gross, best-net half-life | -0.78 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.07 | -0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.45 | **-0.40** | -0.07 | -0.06 | 0.03 |
| unsmoothed (h0) | -0.45 | -0.40 | -0.07 | -0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.28 | 0.15 | 0.21 | 0.01 | 0.14 | -0.35 | -0.06 | 0.42 | -0.31 | -0.28 | -0.51 | -0.27 | -0.44 | 0.13 | 0.60 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.42 | -0.45 | -5.33% | 4.09% | 32.5% |
| 2 | -1.56 | -0.61 | -3.51% | 1.88% | 14.9% |
| 5 | -1.63 | -0.94 | -3.75% | 1.35% | 10.7% |
| 10 | -1.82 | -1.28 | -4.40% | 1.07% | 8.5% |
| 20 | -1.73 | -1.31 | -4.52% | 0.84% | 6.7% |
| 40 | -1.39 | -1.07 | -3.94% | 0.68% | 5.4% |
| 60 | -1.07 | -0.78 | -3.17% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.05 | -0.16 | -0.16 | -0.11 | -0.05 | -0.11 | -0.15 | -0.11 | -0.18 | -0.21 | -0.23 | -0.31 | -0.31 | -0.39 | -0.34 | -0.37 | -0.39 | -0.40 | -0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.46 | -1.41 | -3.16 | -1.41 | -3.16 | -0.88 | -1.11 |
| 2023 | 0.20 | 0.79 | -1.52 | 0.79 | -1.52 | -0.72 | -1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.45

- Top 1% of name-days: -9% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -0.86% against -0.99%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side -0.99% (Sharpe -0.55; positive = its names lagged the market); long share 1%. Raw: long 0.90%, short -1.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -55% | 0.55% | 0.52 | 0.35 |
| mid | 114% | -1.13% | -1.05 | 0.33 |
| high | 42% | -0.41% | -0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.173% | 17.5% | 501 |
| MAXR@2017-10-10 |  | 0.105% | -10.6% | 355 |
| FGEN@2014-11-14 | FGEN | 0.103% | -10.4% | 376 |
| BKU@2011-01-28 | BKU | 0.099% | -9.9% | 501 |
| EXPI@2018-05-21 | EXPI | 0.097% | -9.7% | 501 |
| LC@2014-12-11 | LC | -0.094% | 9.4% | 501 |
| GME@2004-01-02 | GME | -0.090% | 9.1% | 501 |
| ARVN@2018-09-27 | ARVN | 0.090% | -9.1% | 501 |
| PRVB@2018-07-24 |  | -0.087% | 8.8% | 81 |
| AVXL@2015-10-28 | AVXL | -0.086% | 8.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00128 | 268.1% | -0.3443% | 17.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00230 | 124.8% | 0.2867% | -14.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00068 | 259.7% | -0.1766% | 9.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00209 | -83.1% | 0.1737% | -8.8% | yes |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00200 | -74.6% | 0.1488% | -7.5% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00164 | 65.7% | -0.1077% | 5.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00073 | 135.8% | -0.0992% | 5.0% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00113 | 81.8% | 0.0927% | -4.7% |  |
| 2023-06-21 | QURE@2014-02-05 | QURE | -0.00224 | -40.2% | 0.0902% | -4.6% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | -0.00127 | 67.7% | -0.0859% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | -0.42 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **3,578**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
