# r2_al62_tech_peer_momentum__xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, all peers, residual of a daily cross-sectional regression on the company's own summed return (orthogonal to own reversal).

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 14% / 40% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.07 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.31% / -0.74% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | 0.18 |
| residual Sharpe after momentum and reversal | 0.52 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.36 |
| rank IC x 100 | -0.01 | -0.05 |
| IC t-stat | -0.07 | -0.40 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.56 |
| Sharpe, gross, best-net half-life | 0.60 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.52** | 0.16 | -0.01 | 0.07 |
| unsmoothed (h0) | 0.26 | 0.30 | 0.03 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | 0.14 | -0.04 | 0.05 | 0.01 | 0.25 | 0.03 | 0.14 | 0.02 | -0.15 | -0.15 | -0.21 | -0.17 | 0.15 | 0.11 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | 0.26 | -3.46% | 3.83% | 30.4% |
| 2 | -0.79 | 0.06 | -1.91% | 1.80% | 14.3% |
| 5 | -0.50 | 0.14 | -1.22% | 1.30% | 10.4% |
| 10 | -0.20 | 0.32 | -0.50% | 1.04% | 8.2% |
| 20 | 0.07 | 0.49 | 0.17% | 0.82% | 6.5% |
| 40 | 0.24 | 0.59 | 0.64% | 0.66% | 5.2% |
| 60 | 0.28 | 0.60 | 0.76% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.07 | -0.10 | -0.07 | -0.12 | -0.10 | -0.07 | -0.05 | -0.03 | -0.04 | -0.05 | 0.01 | 0.11 | 0.18 | 0.21 | 0.18 | 0.21 | 0.17 | 0.23 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.51 | 0.17 | 0.36 | -1.64 | 0.51 | 0.17 |
| 2013 | 0.23 | 2.46 | 2.09 | 1.68 | -0.43 | 2.46 | 2.09 |
| 2014 | 0.36 | 0.32 | 0.01 | 1.58 | -0.15 | 0.32 | 0.01 |
| 2015 | 0.08 | 1.21 | 0.95 | 0.27 | -1.38 | 1.21 | 0.95 |
| 2016 | -0.68 | -1.23 | -1.61 | -1.69 | -3.30 | -1.23 | -1.61 |
| 2017 | 0.11 | -0.21 | -0.55 | 0.52 | -1.39 | -0.21 | -0.55 |
| 2018 | 0.43 | 1.02 | 0.69 | 0.69 | -1.12 | 1.02 | 0.69 |
| 2019 | -0.39 | 0.27 | -0.11 | 0.12 | -1.62 | 0.27 | -0.11 |
| 2020 | -0.25 | 0.88 | 0.63 | 0.25 | -1.01 | 0.88 | 0.63 |
| 2021 | -0.15 | 0.80 | 0.50 | -0.67 | -2.42 | 0.80 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: 61% of the gross P&L (14% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.32% against 1.59%).
- Against the market: long side 2.31% a year (Sharpe 0.73), short side -0.74% (Sharpe -0.29; positive = its names lagged the market); long share 147%. Raw: long 10.18%, short -8.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 1.13% | 0.79 | 0.27 |
| mid | -13% | -0.20% | -0.13 | 0.30 |
| high | 42% | 0.66% | 0.51 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.134% | 8.4% | 1911 |
| TROX@2012-06-18 | TROX | 0.121% | 7.6% | 1342 |
| SPWRA@2008-09-30 | SPWR | 0.115% | 7.2% | 2331 |
| DVAX@2004-02-19 | DVAX | -0.114% | -7.2% | 1029 |
| INHX@2004-06-04 |  | 0.102% | 6.4% | 40 |
| MODI@2004-01-02 | MOD | 0.101% | 6.3% | 2025 |
| TDSC@2004-01-02 | DDD | 0.089% | 5.6% | 2434 |
| IDIX@2004-07-22 |  | 0.087% | 5.5% | 229 |
| MRNA@2018-12-07 | MRNA | 0.083% | 5.2% | 525 |
| AXSM@2015-11-19 | AXSM | -0.082% | -5.1% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00458 | 295.4% | 1.3533% | 8.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00448 | 230.9% | 1.0334% | 6.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00732 | 140.1% | 1.0264% | 6.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00323 | 199.7% | -0.6444% | -4.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00368 | 168.1% | 0.6183% | 3.9% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00719 | 72.7% | -0.5227% | -3.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00483 | 95.1% | -0.4587% | -2.9% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00933 | -48.4% | -0.4519% | -2.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00318 | 120.1% | -0.3820% | -2.4% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00508 | -69.4% | 0.3522% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: 178% of the gross P&L (12% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.35% against 0.62%).
- Against the market: long side 1.74% a year (Sharpe 0.62), short side -1.11% (Sharpe -0.42; positive = its names lagged the market); long share 276%. Raw: long 9.60%, short -8.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.09% | 0.07 | 0.25 |
| mid | 62% | 0.38% | 0.29 | 0.30 |
| high | 23% | 0.14% | 0.12 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.181% | 29.3% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.172% | 27.9% | 2014 |
| SGMS@2004-01-02 | SGMS | -0.124% | -20.1% | 2517 |
| AVAV@2007-01-23 | AVAV | 0.095% | 15.5% | 2517 |
| EDIT@2016-02-03 | EDIT | 0.090% | 14.7% | 735 |
| SABR@2014-04-17 | SABR | -0.084% | -13.7% | 1050 |
| MGNX@2013-10-10 | MGNX | 0.079% | 12.8% | 1742 |
| PTLA@2013-05-22 |  | -0.076% | -12.4% | 1434 |
| VRX@2004-01-02 | BHC | 0.075% | 12.1% | 2348 |
| CTMX@2015-10-08 | CTMX | -0.069% | -11.1% | 946 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00362 | 295.4% | 1.0682% | 17.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00224 | 281.1% | 0.6289% | 10.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00231 | 230.9% | 0.5331% | 8.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00372 | 120.1% | 0.4462% | 7.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00295 | 140.1% | 0.4134% | 6.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00214 | 193.5% | 0.4133% | 6.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00303 | 112.2% | -0.3396% | -5.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00393 | 76.3% | 0.3000% | 4.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00405 | 70.5% | -0.2858% | -4.6% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00550 | 51.9% | -0.2852% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.04 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **55,022**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
