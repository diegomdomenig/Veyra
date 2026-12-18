# r2_ps14_liq_matched_horizon_rev__p1_5

PS14 main with the lookback pair (Z_1, Z_5).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.22 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.83 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.92 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 16.4% |
| cost-model cost a year | 5.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 0.80% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.63 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.66 | 0.44 |
| residual Sharpe after momentum and reversal | 0.22 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.65 |
| rank IC x 100 | 0.02 | 0.08 |
| IC t-stat | 0.16 | 0.44 |
| P&L t-stat, gross, unsmoothed | 1.67 | 1.29 |
| Sharpe, gross, best-net half-life | 0.58 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.63 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.79 | **0.22** | -0.04 | 0.88 | 0.90 |
| unsmoothed (h0) | 0.66 | -0.05 | 0.02 | 0.73 | 0.74 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.37 | 0.00 | -0.11 | 0.07 | 0.24 | -0.45 | -0.53 | -0.15 | -0.32 | 0.23 | 0.32 | 0.24 | 0.23 | -0.09 | 0.63 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.25 | 0.66 | -10.28% | 12.11% | 96.1% |
| 2 | -0.92 | 0.79 | -3.20% | 5.71% | 45.3% |
| 5 | -0.37 | 0.79 | -1.30% | 3.84% | 30.5% |
| 10 | -0.10 | 0.76 | -0.35% | 2.82% | 22.3% |
| 20 | -0.04 | 0.58 | -0.15% | 2.07% | 16.4% |
| 40 | -0.12 | 0.32 | -0.48% | 1.54% | 12.2% |
| 60 | -0.20 | 0.17 | -0.84% | 1.32% | 10.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.03 | 0.08 | -0.13 | -0.15 | -0.04 | -0.05 | 0.02 | -0.08 | 0.00 | 0.09 | 0.10 | 0.10 | -0.11 | -0.03 | 0.05 | -0.00 | -0.03 | -0.05 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 2.03 | -1.57 | 2.81 | -4.83 | 1.81 | 0.90 |
| 2013 | 0.18 | 1.62 | -2.63 | 1.83 | -7.35 | 0.23 | -0.96 |
| 2014 | -0.46 | -0.51 | -3.09 | -1.76 | -7.96 | -0.53 | -1.32 |
| 2015 | -0.00 | 0.04 | -2.41 | 0.24 | -5.19 | -1.12 | -1.78 |
| 2016 | -0.38 | -0.35 | -2.98 | 0.10 | -5.36 | 1.27 | 0.37 |
| 2017 | 0.15 | 1.17 | -2.02 | 0.61 | -6.49 | 0.74 | -0.23 |
| 2018 | 0.40 | 1.51 | -1.47 | 1.85 | -4.38 | -0.01 | -0.86 |
| 2019 | -0.65 | -0.10 | -2.63 | -1.08 | -7.05 | 2.02 | 1.15 |
| 2020 | 0.56 | 1.95 | 1.21 | 1.76 | 0.04 | 0.88 | 0.59 |
| 2021 | -0.12 | 0.64 | -0.79 | 0.28 | -2.85 | 1.08 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.79

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 2.82% against 2.76%).
- Against the market: long side 1.47% a year (Sharpe 0.83), short side 1.30% (Sharpe 0.69; positive = its names lagged the market); long share 53%. Raw: long 9.34%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.34% | 0.27 | 0.35 |
| mid | 44% | 1.22% | 0.89 | 0.33 |
| high | 44% | 1.21% | 0.81 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.053% | -1.9% | 2285 |
| AVII@2004-01-02 | SRPT | -0.031% | -1.1% | 2328 |
| ICPT@2012-10-11 | ICPT | -0.029% | -1.1% | 2014 |
| BZH@2004-01-02 | BZH | 0.027% | 1.0% | 2307 |
| CVI@2007-10-23 | CVI | -0.025% | -0.9% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.025% | 0.9% | 2390 |
| CHRS@2014-11-06 | CHRS | 0.024% | 0.9% | 1491 |
| WOR@2004-01-02 | WOR | -0.023% | -0.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.023% | 0.8% | 2055 |
| BWS@2004-01-02 | CAL | 0.023% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00084 | 281.1% | -0.2355% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00108 | 199.7% | -0.2157% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00102 | 171.6% | 0.1756% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00122 | 134.8% | -0.1645% | -0.6% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00282 | -41.2% | 0.1161% | 0.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00165 | 67.9% | -0.1121% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00077 | 145.0% | 0.1113% | 0.4% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00142 | 71.6% | -0.1014% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00076 | 130.4% | 0.0991% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00104 | 95.2% | -0.0989% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.12% against 2.08%).
- Against the market: long side 1.07% a year (Sharpe 0.63), short side 1.01% (Sharpe 0.64; positive = its names lagged the market); long share 51%. Raw: long 8.95%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.46% | 0.39 | 0.34 |
| mid | 40% | 0.83% | 0.61 | 0.33 |
| high | 38% | 0.79% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.094% | -4.5% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.040% | -1.9% | 2013 |
| BWS@2004-01-02 | CAL | 0.030% | 1.4% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.030% | -1.4% | 2180 |
| LCI@2004-01-02 | LCI | 0.029% | 1.4% | 1639 |
| GCO@2004-01-02 | GCO | 0.028% | 1.3% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.027% | 1.3% | 1491 |
| GDP@2004-01-02 | GDP | -0.027% | -1.3% | 755 |
| HOLI@2008-08-01 | HOLI | 0.027% | 1.3% | 2390 |
| W@2014-10-02 | W | -0.027% | -1.3% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00091 | 281.1% | -0.2566% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00099 | 193.5% | 0.1914% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00106 | 171.6% | 0.1825% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1637% | -0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00157 | 103.9% | -0.1636% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00114 | 134.8% | -0.1537% | -0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00090 | 168.1% | 0.1516% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00081 | 145.0% | 0.1168% | 0.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00124 | 92.7% | -0.1151% | -0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00057 | 199.7% | -0.1139% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.01 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **5,294**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
