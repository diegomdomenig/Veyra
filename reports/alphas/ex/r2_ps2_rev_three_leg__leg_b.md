# r2_ps2_rev_three_leg__leg_b

Diagnostic: minus the open -> VWAP leg alone, 2^(-j/2) over the 3 newest days (close panel, d = t-1).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.18 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.82 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 12% / -3% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.06 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.00 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 16.8% |
| cost-model cost a year | 5.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.74% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.57 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.68 | 0.40 |
| residual Sharpe after momentum and reversal | 0.18 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.58 |
| rank IC x 100 | -0.01 | 0.02 |
| IC t-stat | -0.06 | 0.11 |
| P&L t-stat, gross, unsmoothed | 1.79 | 1.26 |
| Sharpe, gross, best-net half-life | 0.55 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.57 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.80 | **0.18** | 0.01 | 0.83 | 0.86 |
| unsmoothed (h0) | 0.68 | 0.04 | 0.02 | 0.67 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.37 | 0.03 | -0.12 | 0.08 | 0.24 | -0.31 | -0.58 | -0.08 | -0.29 | 0.16 | 0.27 | 0.19 | 0.19 | -0.03 | 0.57 | -1.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.73 | 0.68 | -8.27% | 10.08% | 80.0% |
| 2 | -1.00 | 0.80 | -3.32% | 5.72% | 45.4% |
| 5 | -0.45 | 0.78 | -1.54% | 3.96% | 31.4% |
| 10 | -0.19 | 0.74 | -0.64% | 2.91% | 23.1% |
| 20 | -0.13 | 0.55 | -0.46% | 2.12% | 16.8% |
| 40 | -0.22 | 0.29 | -0.78% | 1.55% | 12.3% |
| 60 | -0.30 | 0.13 | -1.09% | 1.32% | 10.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.04 | 0.03 | -0.07 | 0.02 | 0.09 | -0.04 | -0.12 | -0.14 | 0.07 | 0.19 | 0.10 | -0.00 | -0.05 | -0.04 | 0.09 | 0.05 | 0.05 | -0.08 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 2.11 | -1.53 | 3.74 | -3.24 | 1.55 | 0.58 |
| 2013 | 0.03 | 2.58 | -2.00 | 1.75 | -6.86 | 0.59 | -0.81 |
| 2014 | -0.27 | -0.12 | -2.78 | -0.78 | -6.07 | -0.81 | -1.61 |
| 2015 | 0.00 | 0.48 | -2.04 | 0.51 | -4.28 | -0.72 | -1.53 |
| 2016 | -0.57 | -0.58 | -3.18 | -0.40 | -5.21 | 0.79 | -0.14 |
| 2017 | 0.11 | 1.72 | -1.52 | 1.36 | -4.66 | 0.93 | -0.27 |
| 2018 | 0.37 | 1.19 | -1.82 | 1.78 | -3.54 | -0.63 | -1.65 |
| 2019 | -0.61 | -0.56 | -3.20 | -1.42 | -6.36 | 1.42 | 0.43 |
| 2020 | 0.28 | 1.66 | 0.86 | 1.53 | 0.00 | 0.94 | 0.62 |
| 2021 | -0.13 | 0.74 | -0.65 | 0.21 | -2.43 | 1.49 | 0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.80

- Top 1% of name-days: 72% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.63% against 2.65%).
- Against the market: long side 1.44% a year (Sharpe 0.80), short side 1.22% (Sharpe 0.75; positive = its names lagged the market); long share 54%. Raw: long 9.31%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.62% | 0.48 | 0.33 |
| mid | 44% | 1.16% | 0.86 | 0.34 |
| high | 33% | 0.87% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.034% | -1.3% | 1491 |
| CWEI@2004-01-02 |  | -0.033% | -1.2% | 1340 |
| BZH@2004-01-02 | BZH | 0.031% | 1.2% | 2307 |
| UNFI@2004-01-02 | UNFI | -0.031% | -1.2% | 2517 |
| AVII@2004-01-02 | SRPT | -0.030% | -1.1% | 2328 |
| SGMS@2004-01-02 | SGMS | -0.030% | -1.1% | 2517 |
| PCG@2004-01-02 | PCG | 0.029% | 1.1% | 2517 |
| GME@2004-01-02 | GME | -0.028% | -1.1% | 2285 |
| BWS@2004-01-02 | CAL | 0.027% | 1.0% | 2517 |
| GCO@2004-01-02 | GCO | 0.027% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00088 | 295.4% | 0.2596% | 1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00117 | 199.7% | -0.2337% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2227% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00154 | 140.1% | 0.2155% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00111 | 145.0% | 0.1608% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00116 | 134.8% | -0.1566% | -0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00133 | 95.1% | -0.1260% | -0.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00161 | 77.5% | 0.1252% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00127 | 95.2% | -0.1206% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00103 | 109.7% | 0.1129% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.02% against 2.05%).
- Against the market: long side 1.07% a year (Sharpe 0.67), short side 0.98% (Sharpe 0.65; positive = its names lagged the market); long share 52%. Raw: long 8.96%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.71% | 0.58 | 0.33 |
| mid | 38% | 0.78% | 0.60 | 0.34 |
| high | 27% | 0.56% | 0.46 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.051% | -2.5% | 2285 |
| GCO@2004-01-02 | GCO | 0.032% | 1.6% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.030% | 1.5% | 1951 |
| BZH@2004-01-02 | BZH | 0.027% | 1.3% | 2307 |
| VRX@2004-01-02 | BHC | 0.027% | 1.3% | 2517 |
| HA@2004-01-02 | HA | -0.027% | -1.3% | 2370 |
| BWS@2004-01-02 | CAL | 0.025% | 1.2% | 2517 |
| AMBA@2012-10-10 | AMBA | -0.025% | -1.2% | 2078 |
| SGMS@2004-01-02 | SGMS | -0.024% | -1.2% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.024% | 1.2% | 1913 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00090 | 295.4% | 0.2650% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00108 | 145.0% | 0.1559% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00108 | 140.1% | 0.1507% | 0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1499% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00071 | 193.5% | 0.1367% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00067 | 199.7% | -0.1344% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00094 | 134.8% | -0.1272% | -0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00097 | 121.7% | 0.1186% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00104 | 109.7% | 0.1139% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00066 | 168.1% | 0.1115% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.00 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **76,078**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
