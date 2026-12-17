# r2_ps11_voltime_rev__mean_exj

__mean with PS6's jump days' moves left out (as __exj).

Family PS, catalogue idea PS11; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.09 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 10% / -12% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.58 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 8.5% |
| cost-model cost a year | 2.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / 1.69% |
| beta to the equal-weighted market | 0.10 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.34.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 1.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 1.26 |
| residual Sharpe after momentum and reversal | 1.09 | 1.08 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 1.20 |
| rank IC x 100 | -0.16 | 0.39 |
| IC t-stat | -0.48 | 0.80 |
| P&L t-stat, gross, unsmoothed | 0.63 | 1.95 |
| Sharpe, gross, best-net half-life | 0.36 | 1.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.10 |
| best-net half-life | 60 | 0 |
| style R² | 0.76 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **1.09** | 0.01 | 0.82 | 0.91 |
| unsmoothed (h0) | 0.45 | 1.09 | 0.01 | 0.82 | 0.91 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.49 | 0.50 | 0.11 | 0.04 | 0.02 | 0.49 | -0.72 | -0.23 | 0.08 | -0.55 | 0.04 | -0.11 | -0.28 | -0.16 | 0.04 | 0.76 | 0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | 0.45 | -5.54% | 6.86% | 54.5% |
| 2 | -0.86 | 0.23 | -3.28% | 3.90% | 30.9% |
| 5 | -0.59 | 0.16 | -2.41% | 2.80% | 22.3% |
| 10 | -0.33 | 0.23 | -1.40% | 2.13% | 16.9% |
| 20 | -0.09 | 0.32 | -0.42% | 1.61% | 12.8% |
| 40 | 0.03 | 0.33 | 0.15% | 1.23% | 9.8% |
| 60 | 0.10 | 0.36 | 0.51% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.30 | -0.43 | -0.29 | -0.19 | -0.17 | -0.36 | -0.32 | -0.21 | -0.14 | -0.21 | -0.17 | -0.17 | -0.23 | -0.14 | -0.11 | -0.17 | -0.04 | 0.20 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.40 | 0.01 | -1.73 | 0.01 | -1.73 | -0.07 | -0.30 |
| 2023 | 0.09 | 1.12 | -1.42 | 1.12 | -1.42 | 1.02 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 96% of the gross P&L (10% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.16% against 1.58%).
- Against the market: long side 1.04% a year (Sharpe 0.53), short side 0.53% (Sharpe 0.32; positive = its names lagged the market); long share 66%. Raw: long 1.89%, short -0.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.15% | -0.11 | 0.34 |
| mid | 63% | 0.99% | 0.71 | 0.33 |
| high | 46% | 0.73% | 0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.141% | -8.9% | 481 |
| BBIO@2019-06-27 | BBIO | 0.106% | 6.7% | 501 |
| BTAI@2018-03-08 | BTAI | -0.081% | -5.1% | 419 |
| PRVB@2018-07-24 |  | 0.080% | 5.1% | 80 |
| COIN@2021-04-14 | COIN | -0.079% | -5.0% | 438 |
| APPY@2007-08-28 | RIOT | -0.078% | -5.0% | 440 |
| BBBY@2004-01-02 | BBBY | -0.078% | -4.9% | 190 |
| SI@2019-11-07 | SI | -0.077% | -4.9% | 314 |
| RUN@2015-08-05 | RUN | 0.076% | 4.8% | 501 |
| SWM@2004-01-02 | MATV | 0.076% | 4.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00063 | 259.7% | 0.1630% | 5.2% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00123 | 95.5% | 0.1175% | 3.7% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00070 | 165.7% | 0.1161% | 3.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00082 | 135.8% | -0.1114% | -3.6% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00081 | 118.4% | 0.0954% | 3.0% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | 0.00108 | 82.0% | 0.0889% | 2.8% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00145 | 56.0% | 0.0811% | 2.6% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00137 | -56.9% | 0.0778% | 2.5% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00105 | 69.4% | 0.0727% | 2.3% |  |
| 2022-05-10 | UPST@2020-12-16 | UPST | -0.00117 | -56.4% | 0.0659% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | -0.16 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **484**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
