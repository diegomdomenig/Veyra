# r2_ow67_13d_first_fast__small_sd

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; less liquid half, same-day filings.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.08 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 232% / 53% / 18% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -3.10 |
| annual return, net of 5 bps | -1.00% |
| daily turnover | 10.7% |
| cost-model cost a year | 24.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / -0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.07 | 0.07 |
| residual Sharpe after momentum and reversal | 0.08 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.07 |
| rank IC x 100 | 0.56 | -0.28 |
| IC t-stat | 1.10 | -0.97 |
| P&L t-stat, gross, unsmoothed | 0.23 | 0.22 |
| Sharpe, gross, best-net half-life | 0.07 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.07 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.07 | **0.08** | -0.05 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.07 | 0.08 | -0.05 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.01 | -0.01 | 0.02 | 0.03 | -0.03 | 0.00 | -0.00 | -0.02 | 0.02 | 0.01 | -0.03 | 0.01 | 0.03 | 0.01 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.07 | -1.00% | 1.35% | 10.7% |
| 2 | -0.34 | -0.14 | -2.21% | 1.22% | 9.7% |
| 5 | -0.22 | -0.06 | -1.61% | 1.07% | 8.5% |
| 10 | -0.53 | -0.39 | -3.93% | 0.87% | 6.9% |
| 20 | -0.41 | -0.29 | -2.94% | 0.68% | 5.4% |
| 40 | -0.58 | -0.45 | -3.15% | 0.49% | 3.9% |
| 60 | -0.49 | -0.34 | -2.32% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.17 | 0.42 | 0.20 | 0.08 | 0.29 | 0.62 | 0.13 | 0.79 | 0.71 | 0.93 | 0.79 | 1.29 | 0.86 | 0.56 | 0.63 | 0.96 | 0.80 | 0.97 | 1.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.20 | -0.78 | -0.93 | -0.78 | -0.93 | -0.78 | -0.93 |
| 2013 | 0.24 | 0.21 | -0.26 | 0.21 | -0.26 | 0.21 | -0.26 |
| 2014 | 2.74 | -0.76 | -1.11 | -0.76 | -1.11 | -0.76 | -1.11 |
| 2015 | -0.36 | 0.53 | 0.31 | 0.53 | 0.31 | 0.53 | 0.31 |
| 2016 | 1.64 | 0.59 | 0.33 | 0.59 | 0.33 | 0.59 | 0.33 |
| 2017 | -0.27 | -0.28 | -0.56 | -0.28 | -0.56 | -0.28 | -0.56 |
| 2018 | -0.60 | 1.60 | 1.25 | 1.60 | 1.25 | 1.60 | 1.25 |
| 2019 | -0.51 | -1.24 | -1.61 | -1.24 | -1.61 | -1.24 | -1.61 |
| 2020 | 1.97 | -0.04 | -0.14 | -0.04 | -0.14 | -0.04 | -0.14 |
| 2021 | 3.22 | 0.83 | 0.58 | 0.83 | 0.58 | 0.83 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.07

- Top 1% of name-days: 232% of the gross P&L (53% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.43% against 0.41%).
- Against the market: long side 0.48% a year (Sharpe 0.08), short side -0.07% (Sharpe -0.04; positive = its names lagged the market); long share 116%. Raw: long 1.78%, short -1.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -333% | -1.36% | -0.26 | 0.10 |
| mid | 278% | 1.14% | 0.34 | 0.08 |
| high | 155% | 0.63% | 0.72 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXU@2004-01-02 | LXU | 0.758% | 185.5% | 394 |
| DRIV@2004-01-02 |  | -0.621% | -152.0% | 177 |
| GEF@2004-01-02 | GEF | -0.576% | -141.0% | 589 |
| TSEM@2004-01-02 | TSEM | 0.517% | 126.5% | 430 |
| BNFT@2013-09-18 | BNFT | -0.436% | -106.9% | 342 |
| STAY@2013-11-13 | STAY | 0.405% | 99.3% | 410 |
| JNS@2004-01-02 | JHG | 0.368% | 90.2% | 589 |
| TNC@2004-01-02 | TNC | 0.359% | 87.9% | 589 |
| ACHC@2011-11-01 | ACHC | -0.355% | -86.8% | 537 |
| VRTU@2007-08-03 |  | -0.346% | -84.7% | 347 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.34505 | -20.1% | -6.9243% | -169.8% |  |
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.29357 | -19.4% | -5.6906% | -139.5% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.35796 | -15.5% | -5.5572% | -136.3% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.28646 | 15.3% | 4.3773% | 107.3% |  |
| 2020-06-16 | BNFT@2013-09-18 | BNFT | 0.28425 | 15.2% | 4.3172% | 105.9% |  |
| 2015-12-18 | LXU@2004-01-02 | LXU | 0.25561 | 15.5% | 3.9515% | 96.9% |  |
| 2015-12-16 | LXU@2004-01-02 | LXU | 0.25591 | 14.6% | 3.7292% | 91.4% |  |
| 2020-06-17 | BNFT@2013-09-18 | BNFT | 0.28694 | -10.6% | -3.0430% | -74.6% |  |
| 2018-02-08 | TOH@2007-10-08 | REN | 0.31625 | -9.4% | -2.9785% | -73.0% |  |
| 2018-01-31 | TOH@2007-10-08 | REN | 0.27161 | 10.6% | 2.8683% | 70.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.20 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **54,560**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
