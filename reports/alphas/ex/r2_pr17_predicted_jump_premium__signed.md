# r2_pr17_predicted_jump_premium__signed

Main score times the sign of the mean residual on the matched past events.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.63 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.37 / -0.64 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.03 / -0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 741% / 15% / -245% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.94 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.72% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.63 | -0.61 |
| residual Sharpe after momentum and reversal | -0.37 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | 0.08 |
| rank IC x 100 | -0.14 | -0.09 |
| IC t-stat | -0.94 | -0.67 |
| P&L t-stat, gross, unsmoothed | -2.00 | -1.91 |
| Sharpe, gross, best-net half-life | -0.05 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.05 | **-0.37** | 0.23 | 0.01 | 0.37 |
| unsmoothed (h0) | -0.63 | -0.64 | 0.14 | -0.09 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | 0.13 | -0.01 | 0.01 | 0.07 | 0.59 | -0.01 | 0.27 | 0.08 | -0.20 | -0.24 | -0.20 | -0.13 | 0.18 | 0.37 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.22 | -0.63 | -8.13% | 5.58% | 44.3% |
| 2 | -1.84 | -0.75 | -6.06% | 3.33% | 26.4% |
| 5 | -1.58 | -0.69 | -4.24% | 2.14% | 17.0% |
| 10 | -1.26 | -0.50 | -2.66% | 1.36% | 10.8% |
| 20 | -0.89 | -0.27 | -1.59% | 0.85% | 6.7% |
| 40 | -0.62 | -0.15 | -1.07% | 0.57% | 4.5% |
| 60 | -0.47 | -0.05 | -0.81% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.04 | -0.11 | -0.06 | 0.05 | 0.03 | 0.01 | -0.11 | -0.17 | -0.13 | -0.10 | -0.04 | -0.10 | -0.07 | -0.15 | -0.31 | -0.12 | -0.09 | -0.09 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | -1.39 | -1.76 | -0.01 | -1.41 | -1.39 | -1.76 |
| 2013 | -0.12 | -0.71 | -1.30 | -0.06 | -2.17 | -0.71 | -1.30 |
| 2014 | 0.67 | -0.60 | -1.16 | 0.32 | -1.88 | -0.60 | -1.16 |
| 2015 | -0.81 | -0.04 | -0.50 | 1.05 | -0.92 | -0.04 | -0.50 |
| 2016 | -0.52 | -1.34 | -1.74 | -1.57 | -3.40 | -1.34 | -1.74 |
| 2017 | 0.32 | 0.01 | -0.41 | -1.34 | -3.04 | 0.01 | -0.41 |
| 2018 | -0.26 | 0.02 | -0.40 | -1.77 | -3.84 | 0.02 | -0.40 |
| 2019 | -0.59 | 0.16 | -0.24 | -4.04 | -5.70 | 0.16 | -0.24 |
| 2020 | -0.72 | -0.44 | -0.81 | -0.09 | -1.25 | -0.44 | -0.81 |
| 2021 | 0.43 | 3.41 | 3.02 | 0.45 | -0.76 | 3.41 | 3.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.05

- Top 1% of name-days: 741% of the gross P&L (15% of the absolute contributions); top 10 names: -245%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.05% against -0.08%).
- Against the market: long side 0.64% a year (Sharpe 0.50), short side -0.72% (Sharpe -0.61; positive = its names lagged the market); long share -858%. Raw: long 8.48%, short -8.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 455% | -0.37% | -0.44 | 0.30 |
| mid | -273% | 0.22% | 0.22 | 0.34 |
| high | -82% | 0.07% | 0.06 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.167% | -205.6% | 2285 |
| AVII@2004-01-02 | SRPT | -0.069% | 84.9% | 2328 |
| PLUG@2004-01-02 | PLUG | 0.057% | -69.8% | 442 |
| SYNA@2004-01-02 | SYNA | 0.048% | -59.0% | 2517 |
| PI@2016-07-21 | PI | -0.047% | 57.5% | 930 |
| P@2011-06-15 |  | -0.045% | 55.9% | 1452 |
| EHTH@2006-10-13 | EHTH | 0.045% | -55.8% | 1802 |
| HZNP@2011-07-28 | HZNP | 0.043% | -53.3% | 1993 |
| PLT@2004-01-02 | POLY | -0.041% | 50.8% | 2517 |
| TUP@2004-01-02 | TUP | 0.041% | -50.7% | 2368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00648 | 199.7% | -1.2933% | 159.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00358 | 134.8% | 0.4831% | -59.7% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00903 | -41.2% | -0.3719% | 45.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00383 | 92.7% | 0.3549% | -43.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00597 | 46.8% | 0.2794% | -34.5% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.00477 | 57.4% | 0.2736% | -33.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00276 | 95.2% | 0.2632% | -32.5% |  |
| 2020-03-13 | PTIE@2004-01-02 | SAVA | 0.00983 | 26.7% | 0.2623% | -32.4% |  |
| 2021-02-05 | GPRO@2014-06-26 | GPRO | -0.01221 | -19.1% | 0.2336% | -28.9% |  |
| 2020-03-12 | PTIE@2004-01-02 | SAVA | 0.00952 | -23.1% | -0.2201% | 27.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.63

- Top 1% of name-days: 57% of the gross P&L (40% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.63 (return a year -2.07% against -2.30%).
- Against the market: long side -0.27% a year (Sharpe -0.10), short side -2.01% (Sharpe -0.69; positive = its names lagged the market); long share 12%. Raw: long 7.55%, short -9.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | -0.76% | -0.33 | 0.29 |
| mid | 35% | -0.81% | -0.36 | 0.33 |
| high | 32% | -0.73% | -0.35 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | -0.175% | 7.6% | 2496 |
| TLRY@2018-07-19 | TLRY | 0.174% | -7.6% | 405 |
| PLUG@2004-01-02 | PLUG | 0.174% | -7.6% | 442 |
| GIII@2004-01-02 | GIII | 0.155% | -6.7% | 2517 |
| DPII@2004-01-02 | INFI | 0.147% | -6.4% | 779 |
| JBL@2004-01-02 | JBL | -0.141% | 6.1% | 2517 |
| KRYS@2017-09-20 | KRYS | 0.135% | -5.9% | 405 |
| MW@2004-01-02 | TLRD | -0.132% | 5.7% | 1948 |
| SWB@2004-01-02 |  | -0.121% | 5.3% | 2055 |
| RTRX@2014-01-10 | TVTX | -0.120% | 5.2% | 1477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01208 | 199.7% | -2.4132% | 10.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01323 | 121.7% | 1.6097% | -7.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.01200 | 124.5% | -1.4941% | 6.5% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.02156 | 58.7% | 1.2647% | -5.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.01332 | 84.4% | -1.1240% | 4.9% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.01549 | -69.2% | 1.0712% | -4.7% |  |
| 2013-09-30 | EF@2004-01-02 | ACHN | -0.01468 | -58.3% | 0.8555% | -3.7% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.01407 | 52.7% | 0.7415% | -3.2% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.01387 | 52.8% | -0.7320% | 3.2% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00975 | 72.9% | -0.7101% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.21 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **3,600**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
