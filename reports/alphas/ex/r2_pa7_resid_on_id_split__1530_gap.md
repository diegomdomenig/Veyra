# r2_pa7_resid_on_id_split__1530_gap

Intraday leg to 15:30 of t minus 0.5 x the overnight residual of t (today's gap) over its sd.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.35 / 1.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.15 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.11 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 19.3% |
| cost-model cost a year | 5.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.12% / 1.55% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.29 | 1.14 |
| residual Sharpe after momentum and reversal | 1.11 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 1.19 |
| rank IC x 100 | 0.35 | 0.35 |
| IC t-stat | 2.67 | 2.61 |
| P&L t-stat, gross, unsmoothed | 3.15 | 2.92 |
| Sharpe, gross, best-net half-life | 1.21 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.31 |
| best-net half-life | 10 | 20 |
| style R² | 0.67 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.29 | **1.11** | -0.00 | 0.60 | 0.64 |
| unsmoothed (h0) | 1.29 | 1.11 | -0.00 | 0.60 | 0.64 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.36 | 0.01 | -0.11 | 0.10 | 0.27 | -0.22 | -0.71 | -0.01 | -0.27 | 0.12 | 0.25 | 0.14 | 0.18 | 0.01 | 0.67 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.11 | 1.29 | -5.91% | 9.28% | 73.7% |
| 2 | -0.38 | 1.29 | -1.13% | 4.71% | 37.4% |
| 5 | 0.11 | 1.28 | 0.33% | 3.28% | 26.0% |
| 10 | 0.32 | 1.21 | 0.98% | 2.43% | 19.3% |
| 20 | 0.30 | 0.97 | 0.92% | 1.80% | 14.3% |
| 40 | 0.14 | 0.64 | 0.45% | 1.35% | 10.7% |
| 60 | 0.03 | 0.46 | 0.10% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.02 | -0.02 | 0.11 | 0.07 | -0.05 | -0.05 | 0.02 | 0.04 | 0.12 | 0.10 | 0.10 | 0.06 | 0.04 | -0.03 | -0.05 | -0.01 | -0.14 | -0.23 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.76 | -5.32 | 1.76 | -5.32 | 2.31 | 0.85 |
| 2013 | 0.23 | 1.28 | -6.75 | 1.28 | -6.75 | 1.25 | -0.56 |
| 2014 | 0.39 | 1.41 | -4.43 | 1.41 | -4.43 | 1.23 | -0.18 |
| 2015 | 0.43 | 1.45 | -4.52 | 1.45 | -4.52 | 0.22 | -1.05 |
| 2016 | 0.19 | 1.41 | -3.86 | 1.41 | -3.86 | 2.02 | 0.68 |
| 2017 | 0.87 | 3.12 | -4.62 | 3.12 | -4.62 | 1.36 | -0.38 |
| 2018 | 0.28 | 2.17 | -3.86 | 2.17 | -3.86 | -0.18 | -1.56 |
| 2019 | -0.05 | -0.13 | -6.06 | -0.13 | -6.06 | 1.10 | -0.27 |
| 2020 | 0.79 | 2.17 | 0.73 | 2.17 | 0.73 | 1.73 | 1.34 |
| 2021 | 0.14 | 0.91 | -1.90 | 0.91 | -1.90 | 2.19 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.29

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 3.61% against 3.62%).
- Against the market: long side 1.90% a year (Sharpe 1.28), short side 1.72% (Sharpe 1.21; positive = its names lagged the market); long share 52%. Raw: long 9.78%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.44% | 1.28 | 0.32 |
| mid | 40% | 1.45% | 1.17 | 0.34 |
| high | 20% | 0.73% | 0.66 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.044% | -1.2% | 1336 |
| WNC@2004-01-02 | WNC | 0.033% | 0.9% | 2477 |
| GCO@2004-01-02 | GCO | 0.032% | 0.9% | 2517 |
| KOP@2006-02-01 | KOP | 0.031% | 0.8% | 2501 |
| GES@2004-01-02 | GES | 0.030% | 0.8% | 2517 |
| SUPN@2012-05-01 | SUPN | 0.026% | 0.7% | 1595 |
| BTE@2006-03-27 | BTE | -0.025% | -0.7% | 943 |
| HZNP@2011-07-28 | HZNP | 0.025% | 0.7% | 1946 |
| CROX@2006-02-08 | CROX | 0.024% | 0.7% | 2517 |
| INSM@2004-01-02 | INSM | 0.024% | 0.7% | 1988 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00053 | 295.4% | 0.1565% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00070 | 193.5% | 0.1349% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00109 | 119.6% | 0.1301% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00086 | 145.0% | 0.1242% | 0.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00111 | 109.7% | 0.1212% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1177% | 0.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00094 | 121.7% | 0.1142% | 0.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00068 | 168.1% | 0.1136% | 0.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00112 | 99.8% | 0.1122% | 0.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00117 | 92.6% | 0.1087% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.29 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **20,680**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
