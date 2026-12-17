# r2_ps6_rev_ex_jump__g0

PS6 with gamma = 0: reversal of the ordinary days only, jump days ignored.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / 3% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.42 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.73% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.69 |
| residual Sharpe after momentum and reversal | 0.49 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.70 |
| rank IC x 100 | -0.00 | 0.11 |
| IC t-stat | -0.01 | 0.55 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.75 |
| Sharpe, gross, best-net half-life | 0.49 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.00 |
| best-net half-life | 20 | 20 |
| style R² | 0.58 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.49** | 0.01 | 0.90 | 0.97 |
| unsmoothed (h0) | 0.84 | 0.49 | 0.01 | 0.90 | 0.97 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.35 | 0.02 | -0.12 | 0.05 | 0.21 | -0.45 | -0.48 | -0.16 | -0.30 | 0.19 | 0.31 | 0.22 | 0.09 | -0.11 | 0.58 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.42 | 0.84 | -4.87% | 7.48% | 59.4% |
| 2 | -0.54 | 0.72 | -1.89% | 4.16% | 33.1% |
| 5 | -0.21 | 0.70 | -0.75% | 2.99% | 23.7% |
| 10 | -0.01 | 0.67 | -0.05% | 2.26% | 17.9% |
| 20 | -0.01 | 0.49 | -0.03% | 1.68% | 13.3% |
| 40 | -0.12 | 0.24 | -0.51% | 1.27% | 10.1% |
| 60 | -0.20 | 0.11 | -0.87% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.02 | -0.02 | -0.08 | -0.11 | -0.11 | -0.09 | -0.02 | 0.03 | 0.10 | 0.08 | 0.06 | -0.00 | -0.05 | -0.02 | 0.03 | -0.08 | -0.11 | -0.11 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 2.20 | -2.72 | 2.20 | -2.72 | 1.75 | 0.98 |
| 2013 | 0.30 | 2.44 | -3.09 | 2.44 | -3.09 | 0.10 | -0.85 |
| 2014 | -0.29 | -0.66 | -4.15 | -0.66 | -4.15 | -0.92 | -1.52 |
| 2015 | -0.29 | 0.41 | -2.75 | 0.41 | -2.75 | -0.92 | -1.43 |
| 2016 | -0.57 | -0.70 | -3.94 | -0.70 | -3.94 | 1.27 | 0.56 |
| 2017 | 0.29 | 1.11 | -2.93 | 1.11 | -2.93 | 1.11 | 0.32 |
| 2018 | 0.19 | 1.11 | -2.63 | 1.11 | -2.63 | -0.32 | -1.01 |
| 2019 | -0.61 | -0.62 | -3.94 | -0.62 | -3.94 | 1.78 | 1.11 |
| 2020 | 0.65 | 2.16 | 1.17 | 2.16 | 1.17 | 0.66 | 0.42 |
| 2021 | 0.17 | 0.83 | -0.99 | 0.83 | -0.99 | 1.09 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.88% against 2.86%).
- Against the market: long side 1.56% a year (Sharpe 0.85), short side 1.31% (Sharpe 0.78; positive = its names lagged the market); long share 54%. Raw: long 9.41%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.56% | 0.43 | 0.34 |
| mid | 40% | 1.13% | 0.82 | 0.34 |
| high | 41% | 1.16% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.057% | -2.0% | 2285 |
| NAHC@2005-04-21 | HOLI | 0.033% | 1.1% | 2390 |
| BWS@2004-01-02 | CAL | 0.031% | 1.1% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.028% | -1.0% | 2013 |
| MGNX@2013-10-10 | MGNX | 0.028% | 1.0% | 1742 |
| BZH@2004-01-02 | BZH | 0.027% | 1.0% | 2307 |
| CWEI@2004-01-02 |  | -0.026% | -0.9% | 1338 |
| GCO@2004-01-02 | GCO | 0.026% | 0.9% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.026% | 0.9% | 1491 |
| SLCA@2012-02-01 | SLCA | 0.026% | 0.9% | 1740 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00079 | 281.1% | -0.2223% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1601% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00127 | 121.7% | -0.1549% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00112 | 134.8% | -0.1504% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00151 | 95.2% | -0.1437% | -0.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00059 | 229.0% | -0.1342% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00092 | 140.1% | 0.1291% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00062 | 199.7% | -0.1238% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00081 | 145.0% | 0.1177% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00104 | 109.7% | 0.1144% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.01 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **2,116**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
