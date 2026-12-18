# r2_ps14_liq_matched_horizon_rev__half

Control: the fixed 50/50 blend -(Z_2 + Z_10)/2 to t-1 (slow = 0.5 for all).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.34 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.86 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 14.9% |
| cost-model cost a year | 4.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / 1.27% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.56 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.72 | 0.51 |
| residual Sharpe after momentum and reversal | 0.34 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.60 |
| rank IC x 100 | 0.03 | 0.09 |
| IC t-stat | 0.17 | 0.44 |
| P&L t-stat, gross, unsmoothed | 1.79 | 1.41 |
| Sharpe, gross, best-net half-life | 0.73 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.08 |
| best-net half-life | 10 | 10 |
| style R² | 0.56 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.80 | **0.34** | -0.09 | 0.88 | 0.77 |
| unsmoothed (h0) | 0.72 | 0.10 | -0.05 | 0.88 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.02 | -0.12 | 0.07 | 0.26 | -0.31 | -0.56 | -0.07 | -0.31 | 0.18 | 0.29 | 0.20 | 0.20 | -0.04 | 0.56 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.64 | 0.72 | -6.09% | 8.51% | 67.5% |
| 2 | -0.30 | 0.80 | -1.13% | 3.92% | 31.1% |
| 5 | 0.04 | 0.79 | 0.15% | 2.56% | 20.3% |
| 10 | 0.17 | 0.73 | 0.64% | 1.88% | 14.9% |
| 20 | 0.10 | 0.51 | 0.42% | 1.40% | 11.1% |
| 40 | -0.06 | 0.24 | -0.27% | 1.06% | 8.4% |
| 60 | -0.17 | 0.09 | -0.76% | 0.92% | 7.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.12 | 0.04 | -0.10 | -0.03 | 0.00 | -0.00 | -0.06 | -0.10 | 0.07 | 0.17 | 0.12 | -0.03 | -0.14 | -0.05 | 0.00 | -0.01 | -0.04 | -0.03 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.91 | -0.41 | 2.37 | -3.01 | 2.06 | 1.14 |
| 2013 | -0.03 | 0.62 | -2.04 | 0.83 | -5.23 | -0.17 | -1.27 |
| 2014 | -0.22 | -0.28 | -1.88 | -0.98 | -4.68 | -0.65 | -1.36 |
| 2015 | -0.20 | -0.26 | -1.74 | -0.23 | -3.69 | -0.70 | -1.34 |
| 2016 | -0.18 | 0.81 | -0.85 | 0.26 | -3.40 | 1.71 | 0.92 |
| 2017 | 0.33 | 1.20 | -0.79 | 1.18 | -3.44 | 0.89 | -0.03 |
| 2018 | 0.20 | 1.13 | -0.91 | 1.74 | -2.61 | 0.11 | -0.75 |
| 2019 | -0.41 | 0.45 | -1.29 | -0.60 | -4.42 | 1.94 | 1.15 |
| 2020 | 0.93 | 1.78 | 1.29 | 2.21 | 1.20 | 1.18 | 0.91 |
| 2021 | -0.41 | 0.76 | -0.16 | -0.10 | -2.11 | 1.25 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.80

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 3.16% against 3.04%).
- Against the market: long side 1.58% a year (Sharpe 0.78), short side 1.46% (Sharpe 0.78; positive = its names lagged the market); long share 52%. Raw: long 9.45%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.53% | 0.41 | 0.33 |
| mid | 44% | 1.35% | 0.92 | 0.34 |
| high | 38% | 1.16% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.035% | 1.2% | 2055 |
| GME@2004-01-02 | GME | -0.031% | -1.0% | 2285 |
| PCR@2004-01-02 | TPC | 0.029% | 0.9% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.028% | -0.9% | 2014 |
| ITCI@2014-01-31 | ITCI | -0.027% | -0.9% | 1595 |
| OSTK@2004-01-02 | OSTK | -0.025% | -0.8% | 2181 |
| VECO@2004-01-02 | VECO | 0.025% | 0.8% | 2517 |
| AMC@2013-12-18 | AMC | -0.025% | -0.8% | 1491 |
| SDRL@2010-04-15 | SDRL | -0.024% | -0.8% | 1151 |
| ITG@2004-01-02 |  | -0.024% | -0.8% | 1807 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00109 | 281.1% | -0.3073% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00128 | 193.5% | -0.2473% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00107 | 171.6% | 0.1838% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00133 | 134.8% | -0.1795% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 130.4% | 0.1566% | 0.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00168 | 87.0% | 0.1461% | 0.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00195 | 74.6% | 0.1452% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00128 | 112.4% | -0.1443% | -0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00070 | 199.7% | -0.1394% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00146 | 95.2% | -0.1393% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: 61% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 2.76% against 2.67%).
- Against the market: long side 1.25% a year (Sharpe 0.64), short side 1.42% (Sharpe 0.78; positive = its names lagged the market); long share 47%. Raw: long 9.13%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.73% | 0.57 | 0.34 |
| mid | 40% | 1.06% | 0.71 | 0.34 |
| high | 33% | 0.88% | 0.58 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.062% | -2.3% | 2285 |
| INSM@2004-01-02 | INSM | 0.031% | 1.2% | 2054 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.1% | 1702 |
| OSTK@2004-01-02 | OSTK | -0.028% | -1.0% | 2180 |
| MXWL@2004-01-02 | MXWL | -0.026% | -1.0% | 901 |
| CHRS@2014-11-06 | CHRS | 0.025% | 1.0% | 1491 |
| ITCI@2014-01-31 | ITCI | -0.025% | -0.9% | 1595 |
| HRTX@2014-01-23 | HRTX | 0.025% | 0.9% | 1616 |
| SPPI@2004-01-02 | SPPI | 0.025% | 0.9% | 1592 |
| HOLI@2008-08-01 | HOLI | 0.025% | 0.9% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2209% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1627% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00053 | 295.4% | 0.1567% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00107 | 145.0% | 0.1557% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00111 | 134.8% | -0.1500% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00070 | 193.5% | -0.1358% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1201% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00058 | 199.7% | -0.1159% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1148% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00113 | 95.2% | -0.1078% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.00 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **4,804**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
