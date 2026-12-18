# r2_pr20_semibeta_spread__n

βN ⟂ β alone (252 sessions): the concordant down-market beta.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.24 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.09 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 320% / 13% / -30% |
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.96 |
| IC t-stat (Newey-West, 10 lags) | -2.91 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0042 / -2.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.08% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.10 |
| residual Sharpe after momentum and reversal | -0.24 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.00 |
| rank IC x 100 | -0.42 | -0.80 |
| IC t-stat | -2.91 | -4.08 |
| P&L t-stat, gross, unsmoothed | 0.35 | 0.26 |
| Sharpe, gross, best-net half-life | 0.07 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.11 |
| best-net half-life | 2 | 2 |
| style R² | 0.59 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **-0.24** | -0.13 | 0.46 | 0.29 |
| unsmoothed (h0) | 0.13 | -0.24 | -0.13 | 0.46 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.31 | 0.37 | -0.06 | -0.01 | 0.48 | -0.18 | -0.46 | 0.13 | -0.32 | -0.06 | 0.07 | -0.09 | -0.01 | 0.25 | 0.59 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.13 | -0.83% | 1.00% | 8.0% |
| 2 | -0.18 | 0.07 | -0.58% | 0.56% | 4.5% |
| 5 | -0.21 | 0.03 | -0.60% | 0.44% | 3.5% |
| 10 | -0.26 | -0.03 | -0.71% | 0.38% | 3.0% |
| 20 | -0.32 | -0.08 | -0.81% | 0.35% | 2.8% |
| 40 | -0.37 | -0.13 | -0.90% | 0.33% | 2.6% |
| 60 | -0.40 | -0.16 | -0.95% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.43 | -0.43 | -0.44 | -0.45 | -0.47 | -0.48 | -0.50 | -0.49 | -0.49 | -0.48 | -0.50 | -0.51 | -0.53 | -0.53 | -0.54 | -0.55 | -0.57 | -0.56 | -0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.62 | -0.21 | -0.81 | -0.21 | -0.81 | -0.27 | -0.66 |
| 2013 | -0.27 | 0.90 | 0.09 | 0.90 | 0.09 | 0.86 | 0.35 |
| 2014 | -0.50 | -0.16 | -0.77 | -0.16 | -0.77 | -0.15 | -0.55 |
| 2015 | -1.34 | -1.61 | -2.03 | -1.61 | -2.03 | -1.70 | -1.97 |
| 2016 | -0.39 | -0.61 | -1.03 | -0.61 | -1.03 | -0.59 | -0.87 |
| 2017 | -0.13 | 0.03 | -0.59 | 0.03 | -0.59 | 0.21 | -0.19 |
| 2018 | -0.91 | -1.05 | -1.58 | -1.05 | -1.58 | -1.14 | -1.48 |
| 2019 | 0.10 | 1.16 | 0.51 | 1.16 | 0.51 | 1.35 | 0.93 |
| 2020 | 0.65 | 1.82 | 1.64 | 1.82 | 1.64 | 1.73 | 1.59 |
| 2021 | -0.78 | -0.58 | -0.91 | -0.58 | -0.91 | -0.62 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: 320% of the gross P&L (13% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.29% against 0.43%).
- Against the market: long side 0.25% a year (Sharpe 0.14), short side 0.20% (Sharpe 0.12; positive = its names lagged the market); long share 56%. Raw: long 8.09%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -131% | -0.56% | -0.40 | 0.35 |
| mid | 83% | 0.35% | 0.28 | 0.34 |
| high | 148% | 0.63% | 0.44 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.063% | 14.7% | 2517 |
| GME@2004-01-02 | GME | -0.056% | -13.2% | 2285 |
| MED@2004-01-02 | MED | -0.041% | -9.6% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.039% | 9.2% | 1595 |
| GIII@2004-01-02 | GIII | 0.037% | 8.7% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.036% | -8.6% | 695 |
| RCII@2004-01-02 | RCII | -0.036% | -8.5% | 2517 |
| OSUR@2004-01-02 | OSUR | -0.033% | -7.8% | 1363 |
| TDSC@2004-01-02 | DDD | -0.033% | -7.7% | 2434 |
| BLI@2004-01-02 | BIG | -0.031% | -7.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00170 | 134.8% | -0.2297% | -5.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00071 | 295.4% | 0.2100% | 4.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00168 | 92.7% | -0.1554% | -3.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00158 | 98.0% | -0.1546% | -3.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1394% | 3.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00049 | 281.1% | 0.1386% | 3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00078 | 170.8% | 0.1340% | 3.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00181 | 70.5% | -0.1274% | -3.0% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00167 | 72.9% | -0.1216% | -2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1182% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.70 | -0.36 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **4,818**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
