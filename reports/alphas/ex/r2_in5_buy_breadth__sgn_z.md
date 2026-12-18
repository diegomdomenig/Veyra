# r2_in5_buy_breadth__sgn_z

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; signed ln(NB / 1.5) where NB >= 1, else 0: a single buyer counts against, two or more for; W = 30 sessions, z-scored.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.54** |
| Sharpe, gross, unsmoothed | -0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.56 / -0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.47 / -0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 32% / 42% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.95 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0062 / -3.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.60 |
| Sharpe, net, traded one session later | -0.95 |
| Sharpe, net of the cost model ($100M) | -1.38 |
| annual return, net of 5 bps | -1.78% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.54% / -0.59% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.54 | -0.39 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.54 | -0.41 |
| residual Sharpe after momentum and reversal | -0.56 | -0.53 |
| Sharpe, gross, returns clipped at ±30% | -0.47 | -0.32 |
| rank IC x 100 | 0.29 | 0.07 |
| IC t-stat | 1.95 | 0.60 |
| P&L t-stat, gross, unsmoothed | -1.93 | -1.51 |
| Sharpe, gross, best-net half-life | -0.59 | -0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 | -0.64 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.54 | **-0.56** | -0.06 | 0.04 | 0.02 |
| unsmoothed (h0) | -0.54 | -0.56 | -0.06 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.16 | -0.04 | -0.03 | 0.00 | 0.07 | -0.27 | -0.07 | -0.22 | -0.02 | 0.17 | 0.25 | 0.22 | 0.24 | -0.08 | 0.17 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.60 | -0.54 | -3.38% | 1.98% | 15.7% |
| 2 | -1.41 | -0.65 | -2.93% | 1.34% | 10.7% |
| 5 | -1.26 | -0.63 | -2.57% | 1.04% | 8.2% |
| 10 | -1.14 | -0.60 | -2.24% | 0.81% | 6.4% |
| 20 | -1.05 | -0.60 | -2.01% | 0.61% | 4.8% |
| 40 | -0.99 | -0.61 | -1.87% | 0.47% | 3.7% |
| 60 | -0.94 | -0.59 | -1.78% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.24 | 0.15 | 0.18 | 0.26 | 0.26 | 0.29 | 0.36 | 0.43 | 0.40 | 0.36 | 0.34 | 0.37 | 0.42 | 0.42 | 0.46 | 0.32 | 0.34 | 0.30 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | -0.40 | -1.44 | -0.40 | -1.44 | -0.07 | -0.36 |
| 2013 | 0.08 | -1.45 | -2.76 | -1.45 | -2.76 | -0.77 | -1.21 |
| 2014 | 0.47 | -0.21 | -1.44 | -0.21 | -1.44 | -0.53 | -1.00 |
| 2015 | 0.30 | -1.77 | -2.77 | -1.77 | -2.77 | -2.48 | -2.80 |
| 2016 | -0.45 | 0.29 | -0.62 | 0.29 | -0.62 | 0.47 | 0.11 |
| 2017 | 0.36 | -0.17 | -1.36 | -0.17 | -1.36 | -1.31 | -1.70 |
| 2018 | 0.34 | -1.49 | -2.68 | -1.49 | -2.68 | -0.95 | -1.38 |
| 2019 | 0.39 | -0.05 | -1.22 | -0.05 | -1.22 | 0.21 | -0.12 |
| 2020 | 0.39 | 0.05 | -0.82 | 0.05 | -0.82 | -0.34 | -0.61 |
| 2021 | 0.58 | -0.71 | -1.65 | -0.71 | -1.65 | -0.61 | -1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.54

- Top 1% of name-days: 50% of the gross P&L (32% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe -0.47 (return a year -0.96% against -1.15%).
- Against the market: long side -0.58% a year (Sharpe -0.23), short side -0.58% (Sharpe -0.26; positive = its names lagged the market); long share 50%. Raw: long 7.30%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | -0.18% | -0.12 | 0.33 |
| mid | 59% | -0.68% | -0.43 | 0.32 |
| high | 26% | -0.30% | -0.26 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEX@2004-01-02 | TEX | -0.103% | 8.9% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.089% | -7.8% | 2223 |
| NVAX@2004-01-02 | NVAX | -0.087% | 7.5% | 985 |
| AAVL@2014-07-31 | ADVM | -0.087% | 7.5% | 650 |
| LXK@2004-01-02 |  | -0.079% | 6.9% | 1238 |
| ARVN@2018-09-27 | ARVN | -0.077% | 6.7% | 525 |
| ZOLT@2004-01-02 |  | -0.076% | 6.6% | 543 |
| SPN@2004-01-02 | SPN | -0.071% | 6.2% | 1761 |
| CRC@2014-12-01 | CRC | 0.067% | -5.8% | 943 |
| ECA@2004-01-02 | ECA | -0.064% | 5.6% | 1865 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00617 | 199.7% | -1.2330% | 10.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01409 | -62.3% | -0.8777% | 7.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00510 | 95.1% | -0.4847% | 4.2% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | 0.01801 | -25.9% | -0.4660% | 4.1% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | 0.01236 | -27.7% | -0.3428% | 3.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00507 | 67.6% | 0.3426% | -3.0% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00830 | 38.4% | -0.3191% | 2.8% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00702 | -44.1% | -0.3093% | 2.7% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.00886 | -34.4% | -0.3049% | 2.7% |  |
| 2021-05-07 | EPZM@2013-05-31 | EPZM | -0.01388 | 21.7% | -0.3017% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.13 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **31,852**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
