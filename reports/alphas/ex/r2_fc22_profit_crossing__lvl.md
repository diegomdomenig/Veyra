# r2_fc22_profit_crossing__lvl

The paper's level signal: net_income_q / assets[1] of the latest quarter (from its release, kept at most 120 sessions), long the top and short the bottom decile of the universe (equal weight), other names 0 (FC22 e).

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -191% / 13% / 5% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.60 |
| IC t-stat (Newey-West, 10 lags) | 4.65 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 3.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 6.8% |
| cost-model cost a year | 4.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.02% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | -0.04 |
| residual Sharpe after momentum and reversal | 0.21 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.10 |
| rank IC x 100 | 0.46 | 0.82 |
| IC t-stat | 4.65 | 5.00 |
| P&L t-stat, gross, unsmoothed | 0.43 | -0.12 |
| Sharpe, gross, best-net half-life | 0.16 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.18 |
| best-net half-life | 0 | 0 |
| style R² | 0.30 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.21** | -0.03 | -0.05 | 0.00 |
| unsmoothed (h0) | 0.16 | 0.21 | -0.03 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.14 | -0.35 | 0.10 | 0.01 | -0.18 | -0.05 | 0.06 | -0.14 | 0.18 | 0.18 | 0.14 | 0.46 | 0.17 | -0.11 | 0.30 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.16 | -0.48% | 0.86% | 6.8% |
| 2 | -0.13 | 0.10 | -0.51% | 0.64% | 5.1% |
| 5 | -0.14 | 0.07 | -0.53% | 0.57% | 4.5% |
| 10 | -0.13 | 0.07 | -0.51% | 0.51% | 4.1% |
| 20 | -0.14 | 0.05 | -0.51% | 0.45% | 3.6% |
| 40 | -0.19 | -0.00 | -0.66% | 0.40% | 3.2% |
| 60 | -0.22 | -0.04 | -0.76% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.45 | 0.45 | 0.45 | 0.44 | 0.46 | 0.47 | 0.47 | 0.46 | 0.46 | 0.47 | 0.48 | 0.47 | 0.46 | 0.44 | 0.46 | 0.50 | 0.48 | 0.47 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | -0.05 | -0.37 | -0.05 | -0.37 | -0.05 | -0.37 |
| 2013 | 0.47 | -0.68 | -1.05 | -0.68 | -1.05 | -0.68 | -1.05 |
| 2014 | 0.33 | -0.78 | -1.08 | -0.78 | -1.08 | -0.78 | -1.08 |
| 2015 | 0.63 | 1.27 | 0.97 | 1.27 | 0.97 | 1.27 | 0.97 |
| 2016 | 0.70 | 2.10 | 1.79 | 2.10 | 1.79 | 2.10 | 1.79 |
| 2017 | 0.62 | 0.98 | 0.66 | 0.98 | 0.66 | 0.98 | 0.66 |
| 2018 | 0.13 | -0.47 | -0.77 | -0.47 | -0.77 | -0.47 | -0.77 |
| 2019 | -0.06 | -1.23 | -1.60 | -1.23 | -1.60 | -1.23 | -1.60 |
| 2020 | -0.07 | -2.12 | -2.34 | -2.12 | -2.34 | -2.12 | -2.34 |
| 2021 | 1.41 | 2.22 | 2.03 | 2.22 | 2.03 | 2.22 | 2.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: -191% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.97% against 0.63%).
- Against the market: long side 0.56% a year (Sharpe 0.15), short side -0.02% (Sharpe -0.00; positive = its names lagged the market); long share 103%. Raw: long 8.45%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 173% | 1.09% | 0.53 | 0.32 |
| mid | -55% | -0.35% | -0.15 | 0.37 |
| high | -17% | -0.11% | -0.06 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | -0.208% | -33.0% | 1275 |
| FLGT@2016-09-29 | FLGT | 0.172% | 27.4% | 353 |
| MANH@2004-01-02 | MANH | 0.159% | 25.2% | 2506 |
| USNA@2004-01-02 | USNA | 0.144% | 22.9% | 2464 |
| ENPH@2012-03-30 | ENPH | 0.142% | 22.5% | 407 |
| CWEI@2004-01-02 | CWEI | 0.140% | 22.3% | 399 |
| ADPT@2014-06-25 | ADPT | -0.135% | -21.4% | 137 |
| NBIX@2004-01-02 | NBIX | -0.127% | -20.2% | 1805 |
| ALNY@2004-05-28 | ALNY | -0.127% | -20.1% | 2517 |
| PI@2016-07-21 | PI | -0.127% | -20.1% | 861 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00648 | 199.7% | 1.2934% | 20.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00408 | 168.1% | -0.6862% | -10.9% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00944 | -68.0% | -0.6420% | -10.2% |  |
| 2016-11-30 | CRC@2014-12-01 | CRC | 0.01390 | 44.4% | 0.6171% | 9.8% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.01053 | 46.8% | 0.4930% | 7.8% |  |
| 2020-02-28 | PVAC@2016-12-28 | PVAC | 0.01424 | 34.3% | 0.4884% | 7.8% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | 0.00765 | 61.5% | 0.4703% | 7.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00515 | 91.1% | 0.4691% | 7.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00160 | 281.1% | -0.4485% | -7.1% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00715 | 58.5% | 0.4177% | 6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.29 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **68,105**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
