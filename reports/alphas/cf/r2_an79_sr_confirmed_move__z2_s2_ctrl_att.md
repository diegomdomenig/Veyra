# r2_an79_sr_confirmed_move__z2_s2_ctrl_att

Control for z2_s2: the brokers with any item (attention) in place of conf, x = s min(nbk, 5) / 2 where nbk >= 2, -0.5 s unconfirmed (|z[d]| >= 2), DECAY(x, d+2, 21).

Family AN, catalogue idea AN79; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.28** |
| Sharpe, gross, unsmoothed | 1.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.29 / 1.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.26 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 13% / 18% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.74 |
| IC t-stat (Newey-West, 10 lags) | 2.56 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 2.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 15.1% |
| cost-model cost a year | 4.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.69% / -0.21% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 1.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.28 | 1.31 |
| residual Sharpe after momentum and reversal | 1.29 | 1.16 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.32 |
| rank IC x 100 | 0.37 | 0.50 |
| IC t-stat | 2.56 | 2.98 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.99 |
| Sharpe, gross, best-net half-life | 1.07 | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.32 |
| best-net half-life | 2 | 2 |
| style R² | 0.32 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.28 | **1.29** | 0.22 | 0.06 | 0.20 |
| unsmoothed (h0) | 1.28 | 1.29 | 0.22 | 0.06 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.16 | 0.06 | 0.13 | -0.05 | -0.29 | 0.45 | -0.04 | 0.10 | 0.16 | -0.22 | -0.09 | 0.02 | -0.06 | 0.13 | 0.32 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 1.28 | -0.08% | 2.96% | 23.5% |
| 2 | 0.15 | 1.07 | 0.36% | 1.90% | 15.1% |
| 5 | -0.14 | 0.60 | -0.31% | 1.40% | 11.1% |
| 10 | -0.40 | 0.20 | -0.87% | 1.05% | 8.3% |
| 20 | -0.66 | -0.19 | -1.43% | 0.77% | 6.1% |
| 40 | -0.79 | -0.42 | -1.81% | 0.60% | 4.7% |
| 60 | -0.93 | -0.60 | -2.19% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.37 | 0.36 | 0.37 | 0.34 | 0.24 | 0.22 | 0.22 | 0.19 | 0.23 | 0.29 | 0.22 | 0.22 | 0.20 | 0.16 | 0.09 | -0.03 | -0.01 | 0.09 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.35 | 1.18 | -0.04 | 1.18 | -0.04 | 0.91 | 0.05 |
| 2023 | 0.38 | 1.39 | -0.02 | 1.39 | -0.02 | 1.26 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.28

- Top 1% of name-days: -34% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 3.05% against 3.13%).
- Against the market: long side 3.15% a year (Sharpe 1.38), short side -0.05% (Sharpe -0.02; positive = its names lagged the market); long share 102%. Raw: long 4.09%, short -0.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.14% | 0.12 | 0.18 |
| mid | 28% | 0.87% | 0.58 | 0.33 |
| high | 67% | 2.11% | 1.29 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 0.273% | 8.7% | 212 |
| FATE@2013-10-01 | FATE | 0.233% | 7.4% | 262 |
| SI@2019-11-07 | SI | 0.231% | 7.4% | 201 |
| CHWY@2019-06-14 | CHWY | 0.212% | 6.8% | 302 |
| BLI@2004-01-02 | BIG | -0.205% | -6.6% | 298 |
| IPOE@2020-11-30 | SOFI | -0.190% | -6.1% | 216 |
| MARA@2014-07-28 | MARA | 0.187% | 6.0% | 253 |
| NOVA@2019-07-25 | NOVA | -0.186% | -6.0% | 329 |
| PHR@2019-07-18 | PHR | 0.176% | 5.6% | 297 |
| YNDX@2011-05-24 |  | -0.173% | -5.5% | 29 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-28 | FRC@2010-12-09 | FRC | -0.00620 | -43.3% | 0.2686% | 4.3% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00365 | 69.4% | 0.2536% | 4.1% |  |
| 2022-02-28 | YNDX@2011-05-24 |  | 0.00436 | -55.0% | -0.2400% | -3.9% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00324 | 68.5% | 0.2221% | 3.6% |  |
| 2023-01-04 | RSVA@2021-01-05 | ENVX | -0.00541 | -41.0% | 0.2218% | 3.6% |  |
| 2023-01-09 | FATE@2013-10-01 | FATE | 0.00898 | 24.3% | 0.2182% | 3.5% |  |
| 2023-07-05 | BTAI@2018-03-08 | BTAI | -0.00514 | 42.3% | -0.2170% | -3.5% |  |
| 2022-12-16 | GOSS@2019-02-08 | GOSS | -0.00668 | 30.0% | -0.2003% | -3.2% |  |
| 2023-05-01 | FRC@2010-12-09 |  | -0.00607 | -30.0% | 0.1821% | 2.9% |  |
| 2022-12-19 | GOSS@2019-02-08 | GOSS | -0.00682 | -25.6% | 0.1749% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.15 | 0.83 |

## Trials

Trials in this window, every evaluation counted: **7,456**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
