# r2_ps6_rev_ex_jump__1530

PS6 main on the 15:30 panel: day t (close t-1 -> 15:30, 09:30-15:30 volume against its own norm) and t-1 .. t-4.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.13 / 1.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.96 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.27 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 18.0% |
| cost-model cost a year | 5.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 1.38% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.09 | 0.80 |
| residual Sharpe after momentum and reversal | 0.83 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.83 |
| rank IC x 100 | 0.34 | 0.48 |
| IC t-stat | 2.32 | 2.56 |
| P&L t-stat, gross, unsmoothed | 2.96 | 2.41 |
| Sharpe, gross, best-net half-life | 0.84 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.08 |
| best-net half-life | 10 | 20 |
| style R² | 0.58 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.09 | **0.83** | 0.02 | 0.75 | 0.72 |
| unsmoothed (h0) | 1.09 | 0.83 | 0.02 | 0.75 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.35 | 0.06 | -0.11 | 0.06 | 0.22 | -0.20 | -0.68 | -0.05 | -0.24 | 0.10 | 0.23 | 0.14 | 0.04 | -0.01 | 0.58 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | 1.09 | -4.19% | 7.52% | 59.7% |
| 2 | -0.31 | 1.02 | -1.03% | 4.23% | 33.6% |
| 5 | -0.03 | 0.93 | -0.12% | 3.03% | 24.0% |
| 10 | 0.10 | 0.84 | 0.34% | 2.27% | 18.0% |
| 20 | 0.08 | 0.64 | 0.29% | 1.69% | 13.4% |
| 40 | -0.03 | 0.39 | -0.10% | 1.26% | 10.0% |
| 60 | -0.11 | 0.25 | -0.41% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.03 | 0.05 | 0.02 | -0.03 | -0.09 | -0.09 | -0.07 | -0.04 | 0.05 | 0.11 | 0.08 | 0.05 | 0.00 | -0.05 | -0.06 | -0.06 | -0.15 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 2.81 | -2.41 | 2.81 | -2.41 | 1.59 | 0.24 |
| 2013 | 0.72 | 4.09 | -1.86 | 4.09 | -1.86 | 2.00 | 0.29 |
| 2014 | 0.23 | 0.60 | -3.32 | 0.60 | -3.32 | -0.62 | -1.62 |
| 2015 | 0.60 | 1.50 | -1.89 | 1.50 | -1.89 | -0.07 | -0.97 |
| 2016 | 0.18 | 1.07 | -2.25 | 1.07 | -2.25 | 1.12 | 0.03 |
| 2017 | 0.75 | 1.68 | -2.65 | 1.68 | -2.65 | 2.15 | 0.80 |
| 2018 | 0.07 | 0.27 | -3.87 | 0.27 | -3.87 | 0.05 | -1.17 |
| 2019 | -0.42 | -0.64 | -4.26 | -0.64 | -4.26 | 2.18 | 1.03 |
| 2020 | 1.03 | 2.16 | 1.15 | 2.16 | 1.15 | 1.16 | 0.84 |
| 2021 | 0.04 | 0.00 | -1.96 | 0.00 | -1.96 | 0.94 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.09

- Top 1% of name-days: 42% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 3.60% against 3.58%).
- Against the market: long side 1.73% a year (Sharpe 0.99), short side 1.86% (Sharpe 1.13; positive = its names lagged the market); long share 48%. Raw: long 9.58%, short -6.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.75% | 1.34 | 0.34 |
| mid | 29% | 1.05% | 0.78 | 0.34 |
| high | 22% | 0.79% | 0.61 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOA@2017-09-29 | SPCE | -0.031% | -0.9% | 545 |
| ICPT@2004-01-02 | ICPT | -0.030% | -0.8% | 2013 |
| GCO@2004-01-02 | GCO | 0.029% | 0.8% | 2517 |
| MVIS@2004-01-02 | MVIS | -0.029% | -0.8% | 232 |
| UAUA@2006-02-02 | UAL | 0.028% | 0.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.027% | 0.8% | 2054 |
| KOP@2006-02-01 | KOP | 0.026% | 0.7% | 2496 |
| WFR@2004-01-02 | SUNE | 0.025% | 0.7% | 671 |
| WVE@2015-11-11 | WVE | 0.025% | 0.7% | 632 |
| IMMU@2004-01-02 |  | -0.025% | -0.7% | 920 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00080 | 281.1% | -0.2250% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00061 | 295.4% | 0.1816% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00149 | 121.7% | -0.1809% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00162 | 95.2% | -0.1547% | -0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00064 | 229.0% | -0.1468% | -0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00142 | 99.8% | -0.1417% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1372% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1364% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00064 | 193.5% | 0.1241% | 0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1203% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.22 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **2,298**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
