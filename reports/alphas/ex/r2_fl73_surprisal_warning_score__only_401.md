# r2_fl73_surprisal_warning_score__only_401

FL73 single component 401: minus the sum over the firm's 8-K item 4.01 events (known by 15:30, member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel cut at 1,003 sessions; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.03 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.06 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4385% / 22% / -816% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.75 |
| IC t-stat (Newey-West, 10 lags) | -2.50 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.04 | 0.01 |
| residual Sharpe after momentum and reversal | 0.03 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.05 |
| rank IC x 100 | -0.31 | 0.05 |
| IC t-stat | -2.50 | 0.51 |
| P&L t-stat, gross, unsmoothed | 0.12 | 0.02 |
| Sharpe, gross, best-net half-life | 0.04 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.29 |
| best-net half-life | 0 | 5 |
| style R² | 0.03 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.04 | **0.03** | -0.02 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.04 | 0.03 | -0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | 0.05 | -0.00 | -0.03 | 0.04 | -0.08 | -0.02 | -0.03 | -0.08 | 0.01 | -0.03 | -0.09 | -0.06 | 0.01 | 0.03 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.04 | -0.48% | 0.28% | 2.3% |
| 2 | -0.33 | 0.02 | -0.49% | 0.27% | 2.1% |
| 5 | -0.34 | 0.01 | -0.50% | 0.26% | 2.1% |
| 10 | -0.34 | -0.00 | -0.51% | 0.26% | 2.0% |
| 20 | -0.37 | -0.03 | -0.55% | 0.25% | 2.0% |
| 40 | -0.40 | -0.06 | -0.59% | 0.25% | 2.0% |
| 60 | -0.41 | -0.07 | -0.60% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.31 | -0.32 | -0.33 | -0.33 | -0.33 | -0.33 | -0.32 | -0.32 | -0.32 | -0.33 | -0.32 | -0.32 | -0.32 | -0.33 | -0.32 | -0.31 | -0.31 | -0.31 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.61 | 0.46 | 0.14 | 0.46 | 0.14 | 0.46 | 0.14 |
| 2013 | -0.18 | 0.28 | -0.11 | 0.28 | -0.11 | 0.28 | -0.11 |
| 2014 | -0.36 | -0.65 | -1.01 | -0.65 | -1.01 | -0.65 | -1.01 |
| 2015 | -0.41 | -0.21 | -0.56 | -0.21 | -0.56 | -0.21 | -0.56 |
| 2016 | 0.71 | 0.49 | 0.13 | 0.49 | 0.13 | 0.49 | 0.13 |
| 2017 | -0.61 | 0.08 | -0.32 | 0.08 | -0.32 | 0.08 | -0.32 |
| 2018 | -0.13 | 2.19 | 1.79 | 2.19 | 1.79 | 2.19 | 1.79 |
| 2019 | -0.48 | 0.02 | -0.39 | 0.02 | -0.39 | 0.02 | -0.39 |
| 2020 | -0.18 | -0.33 | -0.67 | -0.33 | -0.67 | -0.33 | -0.67 |
| 2021 | -0.86 | -1.38 | -1.71 | -1.38 | -1.71 | -1.38 | -1.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.04

- Top 1% of name-days: -4385% of the gross P&L (22% of the absolute contributions); top 10 names: -816%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.09% against 0.06%).
- Against the market: long side 0.03% a year (Sharpe 0.03), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 48%. Raw: long 7.89%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 148% | 0.09% | 0.08 | 0.41 |
| mid | 615% | 0.36% | 0.33 | 0.34 |
| high | -663% | -0.39% | -0.44 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PENN@2004-01-02 | PENN | -0.101% | -174.3% | 2517 |
| CYTK@2004-04-29 | CYTK | -0.093% | -160.0% | 1155 |
| NFLX@2004-01-02 | NFLX | -0.074% | -127.9% | 2517 |
| BRKS@2004-01-02 | AZTA | -0.072% | -123.6% | 2517 |
| NLS@2004-01-02 | NLS | 0.071% | 121.4% | 1112 |
| BCEI@2011-12-15 |  | -0.070% | -119.5% | 1590 |
| LOXO@2014-08-01 |  | -0.068% | -116.0% | 503 |
| TTGT@2007-05-17 | TTGT | -0.067% | -115.3% | 861 |
| ALKS@2004-01-02 | ALKS | -0.066% | -112.6% | 2517 |
| CRC@2014-12-01 | CRC | 0.065% | 111.8% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00343 | 95.2% | -0.3268% | -56.2% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00424 | 70.5% | -0.2985% | -51.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00231 | 114.4% | -0.2642% | -45.5% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00312 | 81.6% | -0.2546% | -43.8% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00347 | 65.8% | -0.2286% | -39.3% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00343 | 66.3% | -0.2273% | -39.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00245 | 84.2% | -0.2066% | -35.5% |  |
| 2012-09-19 | QSC@2004-01-02 | QCOR | -0.00431 | -47.8% | 0.2060% | 35.5% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | -0.00335 | 58.6% | -0.1967% | -33.8% |  |
| 2020-12-09 | MTSC@2004-01-02 | MTSC | -0.00374 | 51.8% | -0.1941% | -33.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.26 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **62,988**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
