# r2_ps3_rev_open_to_open__legs

Minus (z_id(t-1) + z_on(t)), each leg over its own sigma: equal surprise weight for the gap and yesterday's session.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.31 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.85 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 13% / -5% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.40 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.08 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -1.54 |
| annual return, net of 5 bps | -1.79% |
| daily turnover | 20.8% |
| cost-model cost a year | 7.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.27% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.55 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.58 | 0.11 |
| residual Sharpe after momentum and reversal | 0.31 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.58 |
| rank IC x 100 | 0.17 | 0.17 |
| IC t-stat | 1.40 | 0.98 |
| P&L t-stat, gross, unsmoothed | 1.74 | 0.39 |
| Sharpe, gross, best-net half-life | 0.24 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.28 |
| best-net half-life | 40 | 40 |
| style R² | 0.74 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.81 | **0.31** | -0.05 | 0.86 | 0.77 |
| unsmoothed (h0) | 0.58 | 0.15 | 0.02 | 0.41 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.32 | -0.03 | -0.09 | 0.06 | 0.18 | -0.66 | -0.42 | -0.26 | -0.32 | 0.30 | 0.37 | 0.27 | 0.27 | -0.17 | 0.74 | -1.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.81 | 0.58 | -15.87% | 17.19% | 136.4% |
| 2 | -2.08 | 0.81 | -7.65% | 10.38% | 82.4% |
| 5 | -1.08 | 0.79 | -4.21% | 7.05% | 55.9% |
| 10 | -0.63 | 0.71 | -2.49% | 5.09% | 40.4% |
| 20 | -0.44 | 0.50 | -1.83% | 3.63% | 28.8% |
| 40 | -0.41 | 0.24 | -1.79% | 2.62% | 20.8% |
| 60 | -0.43 | 0.11 | -1.96% | 2.20% | 17.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.07 | 0.12 | -0.04 | -0.11 | 0.01 | -0.12 | -0.01 | -0.24 | -0.01 | 0.06 | 0.01 | 0.15 | 0.01 | -0.22 | -0.02 | -0.08 | 0.05 | -0.05 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 2.05 | -4.03 | 1.36 | -10.07 | 1.55 | 0.67 |
| 2013 | -0.06 | 1.01 | -5.74 | -0.10 | -13.95 | -0.07 | -1.20 |
| 2014 | -0.08 | -0.53 | -4.83 | -1.44 | -11.20 | -0.61 | -1.46 |
| 2015 | 0.48 | 0.54 | -3.30 | 0.78 | -7.21 | -1.21 | -1.77 |
| 2016 | 0.01 | 0.46 | -3.90 | 0.72 | -7.13 | 1.71 | 0.72 |
| 2017 | 0.45 | 1.02 | -3.98 | 1.38 | -9.08 | -0.14 | -1.07 |
| 2018 | 0.52 | 1.80 | -2.97 | 2.10 | -7.67 | -0.03 | -0.91 |
| 2019 | -0.54 | -0.83 | -5.08 | -1.61 | -11.15 | 1.40 | 0.53 |
| 2020 | 0.58 | 2.07 | 0.79 | 1.34 | -1.62 | 0.40 | 0.08 |
| 2021 | -0.10 | 0.36 | -1.94 | 0.55 | -4.35 | 0.10 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.81

- Top 1% of name-days: 54% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 3.01% against 2.98%).
- Against the market: long side 1.55% a year (Sharpe 0.78), short side 1.43% (Sharpe 0.79; positive = its names lagged the market); long share 52%. Raw: long 9.42%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.66% | 0.50 | 0.34 |
| mid | 42% | 1.25% | 0.80 | 0.34 |
| high | 36% | 1.07% | 0.70 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.043% | -1.4% | 2328 |
| GME@2004-01-02 | GME | -0.035% | -1.2% | 2285 |
| CLF@2004-01-02 | CLF | -0.031% | -1.0% | 2223 |
| ARVN@2018-09-27 | ARVN | -0.030% | -1.0% | 525 |
| GIII@2004-01-02 | GIII | 0.029% | 1.0% | 2517 |
| LCI@2004-01-02 | LCI | 0.029% | 1.0% | 1639 |
| CWEI@2004-01-02 |  | -0.028% | -1.0% | 1340 |
| ZGNX@2010-11-23 | ZGNX | 0.028% | 0.9% | 1574 |
| OMER@2009-10-08 | OMER | -0.027% | -0.9% | 1742 |
| IPOA@2017-09-29 | SPCE | -0.026% | -0.9% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00170 | 199.7% | -0.3400% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00177 | 172.2% | 0.3053% | 1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00275 | 95.2% | -0.2615% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00136 | 171.6% | 0.2336% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00134 | 145.0% | 0.1941% | 0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00149 | 110.5% | 0.1648% | 0.6% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00222 | -73.9% | 0.1640% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00058 | 281.1% | -0.1618% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1581% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1532% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: 33% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.58% against 1.57%).
- Against the market: long side 0.57% a year (Sharpe 0.39), short side 1.00% (Sharpe 0.73; positive = its names lagged the market); long share 36%. Raw: long 8.46%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.24% | 0.22 | 0.34 |
| mid | 49% | 0.77% | 0.60 | 0.34 |
| high | 36% | 0.56% | 0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.042% | 2.7% | 669 |
| OMER@2009-10-08 | OMER | -0.031% | -2.0% | 1742 |
| LCI@2004-01-02 | LCI | 0.030% | 1.9% | 1639 |
| ZAGG@2009-11-10 | ZAGG | 0.029% | 1.8% | 1087 |
| MTRX@2004-01-02 | MTRX | 0.028% | 1.8% | 2181 |
| ARVN@2018-09-27 | ARVN | -0.027% | -1.7% | 525 |
| GIII@2004-01-02 | GIII | 0.027% | 1.7% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.026% | 1.7% | 1574 |
| ICPT@2012-10-11 | ICPT | -0.026% | -1.7% | 2012 |
| BWS@2004-01-02 | CAL | 0.026% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00084 | 281.1% | -0.2359% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00124 | 172.2% | 0.2133% | 1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00112 | 168.1% | 0.1887% | 1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00174 | 95.2% | -0.1657% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00094 | 170.8% | -0.1613% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1483% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1453% | -0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00107 | 124.5% | 0.1330% | 0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00125 | 103.9% | -0.1295% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00089 | 145.0% | 0.1287% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.18 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **7,198**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
