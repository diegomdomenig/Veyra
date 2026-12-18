# r2_in1_buy_scaled__bps1_z_large

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases of at least 1 bp of market cap; size LB, decayed over 40 sessions, z-scored, traded in the more liquid half only.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.18 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 540% / 41% / 56% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.48% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.35 |
| residual Sharpe after momentum and reversal | 0.21 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.27 |
| rank IC x 100 | 0.30 | -0.02 |
| IC t-stat | 2.17 | -0.13 |
| P&L t-stat, gross, unsmoothed | 0.69 | 1.11 |
| Sharpe, gross, best-net half-life | 0.21 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.21** | -0.08 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.21 | 0.21 | -0.08 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.15 | -0.06 | -0.09 | 0.07 | 0.07 | -0.27 | -0.07 | -0.17 | -0.04 | 0.15 | 0.13 | 0.14 | 0.20 | -0.09 | 0.13 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.21 | -0.71% | 1.44% | 11.4% |
| 2 | -0.19 | 0.09 | -0.86% | 1.00% | 8.0% |
| 5 | -0.16 | 0.08 | -0.71% | 0.81% | 6.4% |
| 10 | -0.16 | 0.06 | -0.67% | 0.66% | 5.2% |
| 20 | -0.12 | 0.09 | -0.45% | 0.53% | 4.2% |
| 40 | -0.04 | 0.16 | -0.13% | 0.43% | 3.4% |
| 60 | 0.01 | 0.21 | 0.05% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.32 | 0.33 | 0.32 | 0.35 | 0.39 | 0.39 | 0.37 | 0.38 | 0.37 | 0.38 | 0.38 | 0.38 | 0.37 | 0.39 | 0.40 | 0.35 | 0.35 | 0.34 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.86 | 0.04 | -0.23 | 0.04 | -0.23 | -0.90 | -1.06 |
| 2013 | 0.35 | 1.40 | 1.01 | 1.40 | 1.01 | 0.76 | 0.58 |
| 2014 | 0.62 | -0.94 | -1.37 | -0.94 | -1.37 | -0.21 | -0.45 |
| 2015 | 0.29 | 0.94 | 0.56 | 0.94 | 0.56 | -0.58 | -0.77 |
| 2016 | 0.48 | 1.04 | 0.72 | 1.04 | 0.72 | 2.32 | 2.10 |
| 2017 | 0.35 | 1.07 | 0.60 | 1.07 | 0.60 | 0.99 | 0.74 |
| 2018 | 0.43 | 0.53 | 0.06 | 0.53 | 0.06 | 0.53 | 0.27 |
| 2019 | -0.34 | -0.71 | -1.12 | -0.71 | -1.12 | 0.69 | 0.48 |
| 2020 | -0.50 | 0.13 | -0.21 | 0.13 | -0.21 | -0.35 | -0.52 |
| 2021 | 0.51 | -1.06 | -1.40 | -1.06 | -1.40 | -0.18 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: 540% of the gross P&L (41% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.76% against 0.98%).
- Against the market: long side 0.25% a year (Sharpe 0.05), short side 0.70% (Sharpe 0.24; positive = its names lagged the market); long share 27%. Raw: long 8.12%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 181% | 1.77% | 0.46 | 0.41 |
| high | -81% | -0.79% | -0.26 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.334% | 34.0% | 2213 |
| PAH@2014-01-23 | ESI | -0.298% | -30.3% | 553 |
| PLCE@2004-01-02 | PLCE | 0.276% | 28.1% | 1734 |
| SGEN@2004-01-02 | SGEN | 0.244% | 24.9% | 2505 |
| SAGE@2014-07-18 | SAGE | -0.235% | -23.9% | 1121 |
| FCX@2004-01-02 | FCX | 0.235% | 23.9% | 2484 |
| CD@2004-01-02 | CAR | -0.228% | -23.2% | 2218 |
| VRX@2004-01-02 | BHC | 0.218% | 22.1% | 2505 |
| MAKO@2008-02-14 |  | 0.213% | 21.7% | 302 |
| BAS@2005-12-09 | BAS | -0.210% | -21.4% | 340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.02404 | 199.7% | 4.8018% | 48.9% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.02291 | 67.6% | 1.5490% | 15.8% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.03279 | -44.1% | -1.4458% | -14.7% |  |
| 2020-11-19 | CORT@2004-04-14 | CORT | 0.05315 | 25.6% | 1.3616% | 13.9% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.02033 | -64.1% | -1.3037% | -13.3% |  |
| 2020-02-25 | MRNA@2018-12-07 | MRNA | 0.04491 | 27.8% | 1.2489% | 12.7% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.03373 | 35.7% | 1.2031% | 12.3% |  |
| 2021-01-26 | ARVN@2018-09-27 | ARVN | 0.10099 | -10.3% | -1.0379% | -10.6% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | 0.03942 | 26.3% | 1.0362% | 10.6% |  |
| 2020-02-26 | MRNA@2018-12-07 | MRNA | 0.04499 | 22.7% | 1.0224% | 10.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.22 | 0.70 |

## Trials

Trials in this window, every evaluation counted: **14,450**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
