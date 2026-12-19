# r2_an32_pt_rev_own_prev__own_w10

As own over 10 sessions.

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 24% / 26% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 4.48 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 3.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 2.22% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.24% / 0.78% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.47 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.87 | 0.46 |
| residual Sharpe after momentum and reversal | 0.67 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.49 |
| rank IC x 100 | 0.26 | 0.25 |
| IC t-stat | 4.48 | 3.67 |
| P&L t-stat, gross, unsmoothed | 2.73 | 1.43 |
| Sharpe, gross, best-net half-life | 0.70 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.28 |
| best-net half-life | 60 | 20 |
| style R² | 0.64 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.67** | 0.57 | 0.30 | 0.14 |
| unsmoothed (h0) | 0.87 | 0.67 | 0.57 | 0.30 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.12 | 0.14 | 0.05 | -0.05 | -0.01 | 0.77 | -0.02 | 0.37 | 0.13 | -0.34 | -0.32 | -0.27 | -0.22 | 0.23 | 0.64 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.87 | 0.62% | 5.75% | 45.6% |
| 2 | 0.26 | 0.75 | 1.77% | 3.05% | 24.2% |
| 5 | 0.37 | 0.76 | 2.06% | 1.99% | 15.8% |
| 10 | 0.44 | 0.77 | 2.07% | 1.32% | 10.5% |
| 20 | 0.48 | 0.73 | 2.12% | 0.88% | 7.0% |
| 40 | 0.49 | 0.70 | 2.14% | 0.64% | 5.1% |
| 60 | 0.51 | 0.70 | 2.22% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.20 | 0.25 | 0.19 | 0.18 | 0.18 | 0.12 | 0.11 | 0.12 | 0.17 | 0.16 | 0.14 | 0.10 | 0.09 | 0.12 | 0.11 | 0.08 | 0.14 | 0.10 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 1.36 | -0.43 | 1.36 | -0.43 | 0.56 | 0.27 |
| 2013 | 0.34 | 1.65 | 0.39 | 1.65 | 0.39 | 1.25 | 0.99 |
| 2014 | 0.14 | 1.13 | 0.06 | 1.13 | 0.06 | 1.46 | 1.21 |
| 2015 | 0.23 | 1.69 | 0.95 | 1.69 | 0.95 | 1.11 | 0.95 |
| 2016 | 0.15 | 0.44 | -0.06 | 0.44 | -0.06 | -0.49 | -0.67 |
| 2017 | 0.27 | 0.04 | -0.40 | 0.04 | -0.40 | 1.48 | 1.28 |
| 2018 | 0.06 | -0.47 | -1.47 | -0.47 | -1.47 | -0.01 | -0.20 |
| 2019 | 0.02 | 0.69 | -0.40 | 0.69 | -0.40 | -0.25 | -0.43 |
| 2020 | 0.55 | 2.36 | 1.58 | 2.36 | 1.58 | 1.12 | 0.98 |
| 2021 | 0.49 | 0.94 | -0.14 | 0.94 | -0.14 | 1.39 | 1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 21% of the gross P&L (24% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 5.36% against 6.59%).
- Against the market: long side 3.30% a year (Sharpe 0.54), short side 3.32% (Sharpe 0.64; positive = its names lagged the market); long share 50%. Raw: long 10.48%, short -3.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.81% | 0.30 | 0.11 |
| mid | 28% | 1.86% | 0.44 | 0.26 |
| high | 59% | 3.92% | 0.68 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.869% | 13.2% | 450 |
| VRX@2004-01-02 | BHC | -0.419% | -6.4% | 431 |
| ATW@2004-01-02 | ATW | -0.401% | -6.1% | 142 |
| NVDA@2004-01-02 | NVDA | 0.394% | 6.0% | 748 |
| TTPH@2013-03-20 | TTPH | 0.350% | 5.3% | 20 |
| WLL@2004-01-02 | WLL | 0.329% | 5.0% | 306 |
| NKTR@2004-01-02 | NKTR | -0.298% | -4.5% | 239 |
| GPRO@2014-06-26 | GPRO | 0.288% | 4.4% | 127 |
| PCG@2004-01-02 | PCG | 0.285% | 4.3% | 574 |
| SIG@2004-11-16 | SIG | 0.284% | 4.3% | 231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.12699 | 73.9% | 9.3791% | 14.2% |  |
| 2016-10-27 | GRPN@2011-11-04 | GRPN | 0.18342 | -22.1% | -4.0450% | -6.1% |  |
| 2016-11-30 | ATW@2004-01-02 | ATW | -0.14484 | 21.0% | -3.0376% | -4.6% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.05860 | -37.5% | -2.2000% | -3.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.02717 | 74.6% | 2.0269% | 3.1% |  |
| 2016-07-05 | WLL@2004-01-02 | WLL | -0.16030 | -12.6% | 2.0245% | 3.1% |  |
| 2016-03-15 | CSTM@2013-05-23 | CSTM | -0.04999 | -37.3% | 1.8626% | 2.8% |  |
| 2016-12-27 | SGEN@2004-01-02 | SGEN | 0.11878 | -15.4% | -1.8242% | -2.8% |  |
| 2015-04-27 | AERI@2013-10-25 | AERI | -0.10771 | -16.9% | 1.8160% | 2.8% |  |
| 2017-03-07 | XLRN@2013-09-19 | XLRN | -0.22454 | -7.9% | 1.7841% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.27 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **91,401**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
