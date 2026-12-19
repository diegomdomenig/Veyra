# r2_pa50_share_class_z__1530

PA50 with the current ratio at the 15:30 snapshot of t (both lines), against the 63-session mean and sd of the close ratio to t-1.

Family PX-A, catalogue idea PA50; neutralisation: market; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.55** |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.57 / -0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.55 / -0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 108% / 10% / 81% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0137 / 0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.96 |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | -7.61% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.34% / -4.96% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 1% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.67.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.55 | 0.19 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | -0.55 | -0.41 |
| residual Sharpe after momentum and reversal | -0.57 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | -0.55 | 0.19 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | -0.75 | -0.54 |
| Sharpe, gross, best-net half-life | -0.71 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 | 0.07 |
| best-net half-life | 60 | 20 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.55 | **-0.57** | -0.06 | 0.06 | 0.01 |
| unsmoothed (h0) | -0.55 | -0.57 | -0.06 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | -0.07 | 0.07 | -0.02 | 0.04 | -0.09 | 0.00 | -0.03 | -0.03 | 0.01 | -0.09 | 0.05 | -0.04 | -0.00 | 0.04 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | -0.55 | -10.64% | 4.26% | 33.8% |
| 2 | -0.81 | -0.62 | -8.53% | 1.78% | 14.1% |
| 5 | -0.87 | -0.74 | -8.90% | 1.17% | 9.3% |
| 10 | -1.04 | -0.93 | -10.47% | 0.86% | 6.9% |
| 20 | -0.95 | -0.86 | -9.55% | 0.67% | 5.3% |
| 40 | -0.88 | -0.80 | -8.74% | 0.53% | 4.2% |
| 60 | -0.78 | -0.71 | -7.61% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | nan | -0.71 | -1.08 | -0.71 | -1.08 | -0.87 | -0.94 |
| 2023 | nan | -0.35 | -0.83 | -0.35 | -0.83 | -0.51 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.55

- Top 1% of name-days: 108% of the gross P&L (10% of the absolute contributions); top 10 names: 81%.
- Returns clipped at ±30%: gross Sharpe -0.55 (return a year -6.13% against -6.13%).
- Against the market: long side -3.48% a year (Sharpe -0.42), short side -2.65% (Sharpe -0.32; positive = its names lagged the market); long share 57%. Raw: long -2.55%, short -3.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | -3.73% | -0.66 | 0.10 |
| mid | -108% | 6.63% | 0.98 | 0.41 |
| high | 147% | -9.03% | -0.94 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | -6.343% | 103.5% | 501 |
| LBTYK@2005-09-07 | LBTYK | 3.574% | -58.3% | 501 |
| LGF.B@2016-12-09 | LGF.B | -3.253% | 53.1% | 314 |
| UAA@2016-12-07 | UAA | -2.483% | 40.5% | 501 |
| GOOGL@2014-04-03 | GOOGL | 1.925% | -31.4% | 501 |
| FOXA@2019-03-19 | FOXA | 1.716% | -28.0% | 501 |
| BRK.A@2004-01-02 | BRK.A | -1.452% | 23.7% | 312 |
| LBRDK@2014-11-05 | LBRDK | -1.390% | 22.7% | 501 |
| NWSA@2013-07-01 | NWSA | 1.373% | -22.4% | 501 |
| DISCA@2005-07-21 |  | 1.372% | -22.4% | 69 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-01-07 | DISCA@2005-07-21 | DISCA | 0.18494 | 16.9% | 3.1208% | -25.6% |  |
| 2023-11-14 | Z@2011-07-20 | Z | -0.20803 | 12.2% | -2.5457% | 20.9% |  |
| 2022-05-06 | NWSA@2013-07-01 | NWSA | -0.16736 | -13.3% | 2.2224% | -18.2% |  |
| 2022-05-17 | LGF.B@2016-12-09 | LGF.B | 0.21461 | 10.3% | 2.2006% | -18.1% |  |
| 2022-02-11 | UAA@2016-12-07 | UAA | 0.17049 | -12.5% | -2.1301% | 17.5% |  |
| 2022-03-07 | UAA@2016-12-07 | UAA | 0.21517 | -9.4% | -2.0163% | 16.5% |  |
| 2023-11-28 | NYLD@2013-07-17 | CWEN | -0.17515 | 10.3% | -1.7998% | 14.8% |  |
| 2022-03-04 | UAA@2016-12-07 | UAA | 0.24869 | -7.2% | -1.7990% | 14.8% |  |
| 2022-10-26 | GOOGL@2014-04-03 | GOOGL | -0.19645 | -9.1% | 1.7957% | -14.7% |  |
| 2023-01-04 | LGF.B@2016-12-09 | LGF.B | -0.10768 | 15.6% | -1.6787% | 13.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **6,392**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
