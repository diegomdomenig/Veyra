# r2_ea2_surp_in_surprise__sz_ez

EA2 reversed: EA1's scaled surprise plus the firm's usual surprise (sz + ez, clipped at +-6): the habit adds to the news instead of being priced; linear decay over 42 sessions.

Family EA, catalogue idea EA2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.01 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1054% / 14% / 44% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.19 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -1.30% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.85% / 0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.06 | 0.36 |
| residual Sharpe after momentum and reversal | 0.01 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.49 |
| rank IC x 100 | 0.22 | 0.39 |
| IC t-stat | 1.29 | 1.96 |
| P&L t-stat, gross, unsmoothed | 0.08 | 0.48 |
| Sharpe, gross, best-net half-life | -0.36 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.06 | **0.01** | 0.08 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.06 | 0.01 | 0.08 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | -0.28 | 0.16 | -0.12 | -0.20 | 0.19 | -0.03 | 0.10 | 0.18 | -0.08 | -0.11 | 0.45 | -0.00 | 0.08 | 0.38 | -1.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | 0.06 | -2.36% | 2.23% | 17.7% |
| 2 | -1.00 | -0.10 | -1.84% | 1.41% | 11.2% |
| 5 | -0.83 | -0.14 | -1.44% | 0.94% | 7.4% |
| 10 | -0.75 | -0.24 | -1.30% | 0.64% | 5.1% |
| 20 | -0.71 | -0.30 | -1.25% | 0.47% | 3.7% |
| 40 | -0.68 | -0.33 | -1.26% | 0.39% | 3.1% |
| 60 | -0.68 | -0.36 | -1.30% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.26 | 0.19 | 0.21 | 0.23 | 0.23 | 0.24 | 0.21 | 0.20 | 0.19 | 0.21 | 0.17 | 0.24 | 0.27 | 0.27 | 0.25 | 0.27 | 0.28 | 0.24 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.24 | 0.56 | -0.66 | 0.56 | -0.66 | -0.70 | -1.01 |
| 2023 | 0.20 | -0.48 | -1.75 | -0.48 | -1.75 | 0.04 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.06

- Top 1% of name-days: -1054% of the gross P&L (14% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.39% against 0.12%).
- Against the market: long side -0.51% a year (Sharpe -0.23), short side 0.61% (Sharpe 0.28; positive = its names lagged the market); long share -529%. Raw: long 0.42%, short -0.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 217% | 0.26% | 0.24 | 0.33 |
| mid | -12% | -0.01% | -0.01 | 0.33 |
| high | -105% | -0.13% | -0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMTC@2004-01-02 | SMTC | -0.200% | -167.5% | 331 |
| APPY@2007-08-28 | RIOT | 0.194% | 162.1% | 303 |
| CVNA@2017-04-28 | CVNA | 0.172% | 144.5% | 329 |
| SNAP@2017-03-02 | SNAP | 0.172% | 143.9% | 336 |
| CTRN@2005-05-18 | CTRN | -0.155% | -130.0% | 314 |
| AMBA@2012-10-10 | AMBA | -0.152% | -127.6% | 334 |
| MCAC@2020-08-31 | PLBY | 0.150% | 125.8% | 111 |
| PTON@2019-09-26 | PTON | 0.143% | 119.6% | 312 |
| ASAN@2020-09-30 | ASAN | -0.137% | -114.4% | 333 |
| MRVL@2004-01-02 | MRVL | -0.134% | -112.3% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-07-13 | VSAT@2004-01-02 | VSAT | -0.00744 | -28.5% | 0.2118% | 89.2% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00077 | 268.1% | -0.2063% | -86.9% |  |
| 2022-10-14 | NTNX@2016-09-30 | NTNX | 0.00787 | 24.6% | 0.1934% | 81.5% |  |
| 2022-10-25 | SNAP@2017-03-02 | SNAP | 0.01095 | 15.5% | 0.1700% | 71.6% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | 0.00362 | 46.5% | 0.1682% | 70.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00083 | 198.9% | 0.1641% | 69.2% |  |
| 2023-10-19 | SMTC@2004-01-02 | SMTC | 0.00817 | -19.8% | -0.1617% | -68.1% |  |
| 2022-01-10 | ZNGA@2011-12-16 | ZNGA | -0.00395 | 40.7% | -0.1608% | -67.8% |  |
| 2022-01-11 | LGVW@2020-07-13 | BFLY | 0.00747 | 19.5% | 0.1454% | 61.3% |  |
| 2022-07-19 | FTCH@2018-09-21 | FTCH | 0.00919 | 15.3% | 0.1406% | 59.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.33 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **1,590**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
