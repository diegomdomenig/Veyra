# r2_nw8_soft_news_reversal__att_noatt

As __att without the attention rank (fixed at its mean): channel materiality only.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.86 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.01 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.08 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | -0.0039 / -2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.47 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.13 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 20.3% |
| cost-model cost a year | 6.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / 1.08% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.79 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.99 | 0.77 |
| residual Sharpe after momentum and reversal | 0.86 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.81 |
| rank IC x 100 | 0.01 | 0.16 |
| IC t-stat | 0.08 | 1.04 |
| P&L t-stat, gross, unsmoothed | 2.47 | 2.26 |
| Sharpe, gross, best-net half-life | 0.65 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.06 |
| best-net half-life | 20 | 40 |
| style R² | 0.62 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.99 | **0.86** | -0.04 | 0.80 | 0.90 |
| unsmoothed (h0) | 0.99 | 0.62 | -0.01 | 0.57 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.32 | 0.00 | -0.12 | 0.09 | 0.26 | -0.46 | -0.52 | -0.15 | -0.30 | 0.21 | 0.31 | 0.22 | 0.22 | -0.08 | 0.62 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.80 | 0.99 | -7.00% | 9.23% | 73.2% |
| 2 | -1.13 | 0.99 | -3.56% | 6.44% | 51.1% |
| 5 | -0.58 | 0.91 | -1.92% | 4.68% | 37.1% |
| 10 | -0.27 | 0.83 | -0.93% | 3.50% | 27.8% |
| 20 | -0.15 | 0.65 | -0.52% | 2.56% | 20.3% |
| 40 | -0.17 | 0.40 | -0.62% | 1.87% | 14.9% |
| 60 | -0.19 | 0.28 | -0.75% | 1.58% | 12.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.00 | -0.08 | -0.18 | -0.03 | 0.03 | -0.15 | -0.21 | -0.14 | 0.06 | 0.20 | 0.00 | -0.11 | -0.09 | 0.01 | 0.01 | -0.03 | -0.04 | -0.14 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.91 | 2.79 | -1.55 | 4.71 | -2.87 | 2.28 | 1.07 |
| 2013 | 0.24 | 3.02 | -2.23 | 2.97 | -6.16 | 1.48 | -0.18 |
| 2014 | -0.31 | 0.45 | -2.75 | -0.30 | -6.50 | -0.22 | -1.28 |
| 2015 | 0.29 | 0.46 | -2.48 | 1.28 | -4.02 | -1.13 | -1.95 |
| 2016 | -0.65 | -0.67 | -3.74 | -0.43 | -5.84 | 0.44 | -0.70 |
| 2017 | 0.18 | 1.38 | -2.33 | 1.34 | -5.02 | 0.63 | -0.62 |
| 2018 | 0.14 | 1.05 | -2.50 | 1.28 | -4.57 | -0.11 | -1.24 |
| 2019 | -0.90 | -0.09 | -3.36 | -1.27 | -7.19 | 2.13 | 0.98 |
| 2020 | 0.39 | 1.98 | 1.05 | 2.11 | 0.44 | 0.95 | 0.59 |
| 2021 | -0.20 | 0.95 | -0.79 | 0.15 | -2.99 | 1.20 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.99

- Top 1% of name-days: 73% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 3.10% against 3.13%).
- Against the market: long side 1.53% a year (Sharpe 0.94), short side 1.65% (Sharpe 1.02; positive = its names lagged the market); long share 48%. Raw: long 9.36%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.58% | 0.46 | 0.35 |
| mid | 43% | 1.36% | 1.06 | 0.34 |
| high | 38% | 1.19% | 0.95 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.037% | 1.2% | 2055 |
| UNFI@2004-01-02 | UNFI | -0.030% | -1.0% | 2517 |
| AVII@2004-01-02 | SRPT | -0.029% | -0.9% | 2328 |
| BZH@2004-01-02 | BZH | 0.029% | 0.9% | 2307 |
| PLNT@2015-08-06 | PLNT | 0.028% | 0.9% | 1342 |
| UBNT@2011-10-14 | UI | -0.028% | -0.9% | 2307 |
| CVI@2007-10-23 | CVI | -0.026% | -0.8% | 2517 |
| TLRY@2018-07-19 | TLRY | -0.026% | -0.8% | 588 |
| MXWL@2004-01-02 | MXWL | -0.025% | -0.8% | 901 |
| SGMO@2004-01-02 | SGMO | 0.024% | 0.8% | 1890 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00116 | 199.7% | -0.2324% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1629% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00116 | 140.1% | 0.1626% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00112 | 130.4% | 0.1456% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00123 | 108.0% | -0.1327% | -0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00074 | 170.8% | 0.1269% | 0.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00045 | 281.1% | -0.1261% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00128 | 95.1% | -0.1219% | -0.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00150 | -75.9% | 0.1140% | 0.4% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.00180 | 61.9% | -0.1114% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.99

- Top 1% of name-days: 39% of the gross P&L (10% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.47% against 2.48%).
- Against the market: long side 1.16% a year (Sharpe 0.94), short side 1.35% (Sharpe 0.99; positive = its names lagged the market); long share 46%. Raw: long 9.01%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.82% | 0.77 | 0.35 |
| mid | 41% | 1.00% | 0.92 | 0.34 |
| high | 26% | 0.66% | 0.69 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.035% | 1.4% | 2055 |
| XONE@2013-02-07 |  | -0.026% | -1.1% | 1195 |
| CD@2004-01-02 | CAR | -0.025% | -1.0% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.025% | -1.0% | 901 |
| CAKE@2004-01-02 | CAKE | 0.025% | 1.0% | 2517 |
| LCI@2004-01-02 | LCI | 0.024% | 1.0% | 1639 |
| USM@2004-01-02 | USM | 0.024% | 1.0% | 2517 |
| AVII@2004-01-02 | SRPT | -0.022% | -0.9% | 2328 |
| QSII@2004-01-02 | NXGN | 0.021% | 0.9% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.021% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00111 | 230.9% | -0.2555% | -1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00093 | 172.2% | 0.1606% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00041 | 295.4% | 0.1208% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00058 | 199.7% | -0.1157% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00059 | 193.5% | 0.1138% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00100 | 108.0% | -0.1078% | -0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00075 | 130.0% | -0.0970% | -0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00069 | 140.1% | 0.0966% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00057 | 145.0% | 0.0833% | 0.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00048 | 171.6% | 0.0827% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.04 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **66,985**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
