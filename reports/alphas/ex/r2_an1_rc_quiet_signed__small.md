# r2_an1_rc_quiet_signed__small

As main, ranks 1,001-2,000 only (market cap at t-1).

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 13% / -59% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.14 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 1.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 4.4% |
| cost-model cost a year | 2.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.50 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.31 | 0.36 |
| residual Sharpe after momentum and reversal | 0.41 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.64 |
| rank IC x 100 | 0.05 | 0.04 |
| IC t-stat | 1.14 | 0.90 |
| P&L t-stat, gross, unsmoothed | 1.01 | 1.17 |
| Sharpe, gross, best-net half-life | 0.28 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.41** | 0.11 | -0.31 | 0.03 |
| unsmoothed (h0) | 0.31 | 0.41 | 0.11 | -0.31 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.05 | -0.01 | 0.00 | 0.06 | 0.00 | 0.09 | -0.13 | 0.05 | -0.00 | -0.09 | -0.05 | 0.01 | -0.03 | 0.05 | 0.04 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.31 | -2.18% | 4.30% | 34.1% |
| 2 | -0.25 | 0.16 | -1.66% | 2.44% | 19.4% |
| 5 | -0.32 | 0.02 | -1.83% | 1.71% | 13.6% |
| 10 | -0.29 | 0.02 | -1.38% | 1.23% | 9.8% |
| 20 | -0.11 | 0.16 | -0.47% | 0.86% | 6.8% |
| 40 | -0.00 | 0.24 | -0.00% | 0.64% | 5.1% |
| 60 | 0.05 | 0.28 | 0.19% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.01 | 0.07 | 0.04 | 0.06 | 0.03 | 0.01 | -0.00 | -0.04 | 0.01 | 0.02 | -0.01 | 0.01 | 0.00 | 0.02 | 0.06 | 0.08 | 0.07 | 0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.82 | 0.13 | 0.82 | 0.13 | -0.58 | -0.71 |
| 2013 | 0.18 | 3.07 | 2.25 | 3.07 | 2.25 | 1.62 | 1.35 |
| 2014 | -0.18 | -0.35 | -1.06 | -0.35 | -1.06 | 0.98 | 0.72 |
| 2015 | 0.17 | 1.81 | 1.18 | 1.81 | 1.18 | 1.48 | 1.19 |
| 2016 | 0.08 | 1.08 | 0.45 | 1.08 | 0.45 | -1.14 | -1.40 |
| 2017 | 0.18 | 0.48 | -0.09 | 0.48 | -0.09 | 1.02 | 0.74 |
| 2018 | -0.17 | -1.51 | -2.18 | -1.51 | -2.18 | -1.16 | -1.45 |
| 2019 | 0.11 | 0.88 | 0.42 | 0.88 | 0.42 | 0.64 | 0.34 |
| 2020 | -0.21 | -1.19 | -1.66 | -1.19 | -1.66 | 0.20 | 0.00 |
| 2021 | 0.02 | -0.82 | -1.39 | -0.82 | -1.39 | 1.15 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: 17% of the gross P&L (13% of the absolute contributions); top 10 names: -59%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 2.82% against 2.37%).
- Against the market: long side 2.08% a year (Sharpe 0.32), short side 0.28% (Sharpe 0.04; positive = its names lagged the market); long share 88%. Raw: long 9.97%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.65% | 0.13 | 0.42 |
| mid | 12% | 0.28% | 0.05 | 0.50 |
| high | 61% | 1.44% | 0.43 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOLD@2016-07-20 | BOLD | 0.523% | 22.1% | 97 |
| TCBI@2004-01-02 | TCBI | -0.453% | -19.1% | 499 |
| APLS@2017-11-09 | APLS | -0.417% | -17.6% | 71 |
| WLL@2004-01-02 | WLL | 0.416% | 17.6% | 353 |
| RRC@2004-01-02 | RRC | -0.407% | -17.2% | 269 |
| RES@2004-01-02 | RES | -0.395% | -16.7% | 247 |
| JWN@2004-01-02 | JWN | 0.374% | 15.8% | 30 |
| X@2004-01-02 | X | -0.364% | -15.4% | 159 |
| MGNX@2013-10-10 | MGNX | -0.341% | -14.4% | 84 |
| MYGN@2004-01-02 | MYGN | -0.336% | -14.2% | 235 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.04243 | 106.0% | 4.4970% | 19.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.05321 | -59.5% | -3.1675% | -13.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.02144 | 130.4% | -2.7968% | -11.8% |  |
| 2021-09-10 | APLS@2017-11-09 | APLS | 0.06927 | -37.2% | -2.5759% | -10.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01240 | 199.7% | -2.4758% | -10.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.02034 | 112.4% | 2.2859% | 9.7% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.03968 | 54.5% | -2.1612% | -9.1% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.03418 | 62.4% | -2.1314% | -9.0% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | 0.05785 | -32.8% | -1.8945% | -8.0% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.03376 | 55.3% | 1.8659% | 7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.08 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **88,209**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
