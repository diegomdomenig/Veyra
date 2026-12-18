# r2_al62_tech_peer_momentum__l252_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 252, all peers, residual on the company's own summed return over the same 252 sessions.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.24 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.81 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.92% / -0.70% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.38 |
| residual Sharpe after momentum and reversal | 0.48 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.37 |
| rank IC x 100 | 0.14 | 0.05 |
| IC t-stat | 1.24 | 0.39 |
| P&L t-stat, gross, unsmoothed | 1.81 | 1.24 |
| Sharpe, gross, best-net half-life | 0.53 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.11 |
| best-net half-life | 10 | 10 |
| style R² | 0.15 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.48** | 0.14 | -0.01 | 0.07 |
| unsmoothed (h0) | 0.54 | 0.48 | 0.14 | -0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | 0.19 | -0.04 | 0.04 | 0.07 | 0.24 | 0.03 | 0.16 | -0.06 | -0.18 | -0.20 | -0.26 | -0.24 | 0.21 | 0.15 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.54 | -0.13% | 1.18% | 9.4% |
| 2 | 0.14 | 0.50 | 0.34% | 0.60% | 4.8% |
| 5 | 0.21 | 0.51 | 0.50% | 0.45% | 3.6% |
| 10 | 0.26 | 0.53 | 0.62% | 0.38% | 3.0% |
| 20 | 0.24 | 0.48 | 0.57% | 0.34% | 2.7% |
| 40 | 0.19 | 0.42 | 0.45% | 0.31% | 2.4% |
| 60 | 0.13 | 0.36 | 0.33% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.14 | 0.15 | 0.13 | 0.13 | 0.16 | 0.15 | 0.14 | 0.16 | 0.16 | 0.17 | 0.17 | 0.18 | 0.16 | 0.17 | 0.16 | 0.17 | 0.17 | 0.18 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.14 | 0.33 | 1.14 | 0.33 | 1.18 | 0.86 |
| 2013 | 0.08 | 1.13 | 0.42 | 1.13 | 0.42 | 1.26 | 0.96 |
| 2014 | 0.09 | 1.06 | 0.48 | 1.06 | 0.48 | 0.56 | 0.30 |
| 2015 | 0.73 | 1.40 | 0.92 | 1.40 | 0.92 | 1.38 | 1.15 |
| 2016 | -0.28 | -1.00 | -1.72 | -1.00 | -1.72 | -0.69 | -1.02 |
| 2017 | 0.10 | -0.42 | -1.15 | -0.42 | -1.15 | -0.18 | -0.48 |
| 2018 | 0.45 | 0.96 | 0.43 | 0.96 | 0.43 | 1.01 | 0.75 |
| 2019 | 0.00 | -0.70 | -1.32 | -0.70 | -1.32 | -0.70 | -0.95 |
| 2020 | -0.07 | 1.00 | 0.55 | 1.00 | 0.55 | 0.83 | 0.59 |
| 2021 | 0.12 | 0.67 | 0.09 | 0.67 | 0.09 | 0.56 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: 57% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.27% against 1.31%).
- Against the market: long side 2.05% a year (Sharpe 0.71), short side -0.76% (Sharpe -0.32; positive = its names lagged the market); long share 159%. Raw: long 9.92%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.96% | 0.77 | 0.25 |
| mid | -39% | -0.51% | -0.39 | 0.31 |
| high | 66% | 0.86% | 0.72 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.133% | 10.2% | 1342 |
| ICPT@2012-10-11 | ICPT | 0.118% | 9.0% | 2014 |
| AXSM@2015-11-19 | AXSM | -0.081% | -6.2% | 695 |
| AVII@2004-01-02 | SRPT | -0.075% | -5.7% | 2328 |
| NVDA@2004-01-02 | NVDA | -0.074% | -5.7% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.072% | -5.5% | 2495 |
| TDSC@2004-01-02 | DDD | 0.071% | 5.4% | 2434 |
| NBIX@2004-01-02 | NBIX | 0.069% | 5.3% | 2055 |
| LRCX@2004-01-02 | LRCX | 0.069% | 5.3% | 2517 |
| UBNT@2011-10-14 | UI | -0.067% | -5.1% | 2184 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00456 | 199.7% | -0.9110% | -7.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00543 | 87.3% | -0.4744% | -3.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00276 | 168.1% | 0.4638% | 3.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00157 | 295.4% | 0.4635% | 3.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00356 | 119.6% | -0.4253% | -3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00182 | 230.9% | 0.4209% | 3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00199 | 193.5% | 0.3848% | 3.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00123 | 281.1% | 0.3449% | 2.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00281 | 120.1% | -0.3380% | -2.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00433 | 70.5% | -0.3054% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.08 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **58,018**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
