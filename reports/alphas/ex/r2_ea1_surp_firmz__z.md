# r2_ea1_surp_firmz__z

EA1: consensus EPS surprise over the close before the release, scaled by the std of the firm's previous 8 surprises (at least 4; else the median scale of the trailing 252 sessions), clipped at +-6, from the release's known session; linear decay over 42 sessions, z-scored.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -169% / 17% / -32% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.10 |
| residual Sharpe after momentum and reversal | 0.26 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.37 |
| rank IC x 100 | 0.16 | 0.23 |
| IC t-stat | 2.67 | 3.04 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.32 |
| Sharpe, gross, best-net half-life | 0.31 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.26** | 0.16 | -0.04 | 0.13 |
| unsmoothed (h0) | 0.15 | 0.12 | 0.11 | -0.04 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.16 | -0.09 | 0.02 | 0.00 | -0.05 | 0.30 | 0.06 | 0.10 | 0.13 | -0.16 | -0.14 | -0.04 | -0.07 | 0.10 | 0.14 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 0.15 | -1.89% | 2.02% | 16.0% |
| 2 | -0.82 | -0.10 | -1.77% | 1.31% | 10.4% |
| 5 | -0.72 | -0.14 | -1.45% | 0.92% | 7.3% |
| 10 | -0.54 | -0.08 | -1.05% | 0.66% | 5.3% |
| 20 | -0.32 | 0.05 | -0.64% | 0.51% | 4.0% |
| 40 | -0.10 | 0.22 | -0.20% | 0.42% | 3.3% |
| 60 | 0.01 | 0.31 | 0.02% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.16 | 0.13 | 0.12 | 0.11 | 0.12 | 0.10 | 0.12 | 0.13 | 0.14 | 0.11 | 0.07 | 0.05 | 0.05 | 0.06 | 0.05 | 0.04 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | -0.57 | -0.72 | -0.56 | -0.88 | -0.57 | -0.72 |
| 2013 | 0.17 | 0.21 | -0.27 | 2.36 | 1.03 | 0.21 | -0.27 |
| 2014 | 0.13 | 0.39 | -0.10 | 0.74 | -0.70 | 0.39 | -0.10 |
| 2015 | 0.53 | 2.05 | 1.71 | 2.54 | 1.37 | 2.05 | 1.71 |
| 2016 | 0.18 | -1.63 | -1.98 | -1.08 | -2.27 | -1.63 | -1.98 |
| 2017 | 0.32 | 1.27 | 0.89 | 1.81 | 0.37 | 1.27 | 0.89 |
| 2018 | 0.22 | 1.04 | 0.64 | 0.34 | -1.01 | 1.04 | 0.64 |
| 2019 | -0.35 | -1.20 | -1.60 | -2.66 | -3.91 | -1.20 | -1.60 |
| 2020 | 0.10 | 0.13 | -0.18 | -1.67 | -2.59 | 0.13 | -0.18 |
| 2021 | 0.43 | 2.79 | 2.46 | 2.16 | 0.97 | 2.79 | 2.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -169% of the gross P&L (17% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.61% against 0.64%).
- Against the market: long side 0.67% a year (Sharpe 0.56), short side -0.05% (Sharpe -0.03; positive = its names lagged the market); long share 108%. Raw: long 8.34%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.40% | 0.35 | 0.33 |
| mid | 55% | 0.35% | 0.32 | 0.32 |
| high | -18% | -0.11% | -0.07 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PEGA@2004-01-02 | PEGA | -0.136% | -21.1% | 2409 |
| NAV@2004-01-02 |  | -0.116% | -18.0% | 2302 |
| MODI@2004-01-02 | MOD | 0.104% | 16.2% | 1966 |
| APOL@2004-01-02 |  | -0.091% | -14.1% | 1176 |
| AVII@2004-01-02 | SRPT | 0.082% | 12.7% | 2328 |
| STMP@2004-01-02 |  | 0.073% | 11.3% | 2332 |
| SGMS@2004-01-02 | SGMS | -0.070% | -10.8% | 2366 |
| CWEI@2004-01-02 |  | -0.055% | -8.6% | 1197 |
| OSG@2004-01-02 | OSG | 0.050% | 7.8% | 63 |
| CRC@2014-12-01 | CRC | -0.047% | -7.3% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.14266 | 17.6% | -2.5147% | -39.1% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.11632 | -15.2% | 1.7656% | 27.5% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.12689 | 11.0% | -1.3950% | -21.7% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.15695 | 7.6% | -1.1956% | -18.6% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.15763 | 7.3% | -1.1550% | -18.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00539 | 199.7% | 1.0772% | 16.8% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.15046 | -6.8% | 1.0232% | 15.9% |  |
| 2012-07-03 | NAV@2004-01-02 | NAV | -0.12084 | 7.2% | -0.8698% | -13.5% |  |
| 2012-06-25 | NAV@2004-01-02 | NAV | -0.14013 | -6.0% | 0.8454% | 13.1% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.15027 | -5.5% | 0.8313% | 12.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -131% of the gross P&L (20% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.32% against 0.37%).
- Against the market: long side 1.50% a year (Sharpe 0.75), short side -1.15% (Sharpe -0.48; positive = its names lagged the market); long share 425%. Raw: long 9.18%, short -8.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -59% | -0.22% | -0.16 | 0.32 |
| mid | 48% | 0.18% | 0.12 | 0.31 |
| high | 112% | 0.41% | 0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.292% | -79.5% | 1550 |
| AVII@2004-01-02 | SRPT | 0.204% | 55.5% | 1513 |
| MODI@2004-01-02 | MOD | 0.113% | 30.9% | 1169 |
| PEGA@2004-01-02 | PEGA | -0.089% | -24.1% | 1490 |
| RIMM@2004-01-02 | BB | 0.084% | 22.9% | 1196 |
| WOR@2004-01-02 | WOR | 0.083% | 22.7% | 1470 |
| MJES@2005-01-26 | PTE | 0.082% | 22.4% | 157 |
| APOL@2004-01-02 |  | -0.079% | -21.5% | 748 |
| THO@2004-01-02 | THO | -0.077% | -20.9% | 1611 |
| AA@2004-01-02 | HWM | 0.068% | 18.5% | 1551 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.19701 | 17.6% | -3.4728% | -94.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01140 | 199.7% | 2.2777% | 62.0% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.16737 | 7.3% | -1.2264% | -33.4% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.07611 | -15.2% | 1.1553% | 31.5% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.10244 | 11.0% | -1.1262% | -30.7% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.14425 | 7.6% | -1.0988% | -29.9% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.16534 | -5.5% | 0.9147% | 24.9% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.19747 | -4.0% | -0.7956% | -21.7% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.11487 | -6.8% | 0.7812% | 21.3% |  |
| 2012-06-08 | MODI@2004-01-02 | MOD | 0.19701 | 3.8% | 0.7565% | 20.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.15 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **12,630**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
