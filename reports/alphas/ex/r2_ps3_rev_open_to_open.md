# r2_ps3_rev_open_to_open

Minus the 1-day open-to-open residual move (x_id of t-1 plus today's gap) over sigma: reversal measured to today's open (catalogue main).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.58 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.96 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.76 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.89 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.82 |
| annual return, net of 5 bps | -1.26% |
| daily turnover | 29.8% |
| cost-model cost a year | 10.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.68% / 1.07% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.63 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.59 | 0.17 |
| residual Sharpe after momentum and reversal | 0.58 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.67 |
| rank IC x 100 | 0.09 | 0.09 |
| IC t-stat | 0.76 | 0.54 |
| P&L t-stat, gross, unsmoothed | 1.67 | 0.59 |
| Sharpe, gross, best-net half-life | 0.65 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.17 |
| best-net half-life | 20 | 40 |
| style R² | 0.69 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.91 | **0.58** | -0.03 | 0.91 | 0.82 |
| unsmoothed (h0) | 0.59 | 0.14 | 0.03 | 0.45 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.37 | 0.04 | -0.10 | 0.06 | 0.22 | -0.44 | -0.62 | -0.15 | -0.29 | 0.18 | 0.31 | 0.21 | 0.09 | -0.09 | 0.69 | -1.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.64 | 0.59 | -15.68% | 17.07% | 135.5% |
| 2 | -1.89 | 0.91 | -7.16% | 10.37% | 82.3% |
| 5 | -0.90 | 0.91 | -3.65% | 7.09% | 56.3% |
| 10 | -0.46 | 0.85 | -1.91% | 5.17% | 41.1% |
| 20 | -0.30 | 0.65 | -1.26% | 3.75% | 29.8% |
| 40 | -0.30 | 0.37 | -1.34% | 2.76% | 21.9% |
| 60 | -0.33 | 0.22 | -1.56% | 2.34% | 18.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.14 | -0.12 | -0.11 | 0.04 | -0.08 | 0.02 | -0.26 | 0.01 | 0.07 | 0.02 | 0.13 | -0.02 | -0.18 | 0.04 | -0.01 | 0.03 | -0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 2.42 | -3.42 | 2.12 | -8.81 | 1.93 | 0.50 |
| 2013 | -0.12 | 1.42 | -5.48 | 0.22 | -13.63 | 0.42 | -1.44 |
| 2014 | -0.23 | -0.52 | -4.75 | -1.60 | -11.11 | -0.70 | -1.85 |
| 2015 | 0.35 | 0.99 | -2.94 | 0.69 | -7.19 | -0.58 | -1.58 |
| 2016 | -0.19 | 0.20 | -4.06 | 0.44 | -7.41 | 1.25 | -0.19 |
| 2017 | 0.37 | 1.29 | -4.01 | 1.24 | -9.38 | 0.86 | -0.66 |
| 2018 | 0.53 | 1.76 | -2.87 | 2.18 | -7.27 | 0.12 | -1.22 |
| 2019 | -0.53 | -0.79 | -5.04 | -1.77 | -11.30 | 1.41 | 0.06 |
| 2020 | 0.43 | 2.15 | 0.93 | 1.35 | -1.50 | 1.17 | 0.73 |
| 2021 | -0.22 | 0.51 | -1.73 | 0.59 | -4.21 | 0.96 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.91

- Top 1% of name-days: 62% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 3.49% against 3.46%).
- Against the market: long side 1.83% a year (Sharpe 0.88), short side 1.63% (Sharpe 0.89; positive = its names lagged the market); long share 53%. Raw: long 9.67%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.89% | 0.63 | 0.34 |
| mid | 41% | 1.42% | 0.94 | 0.34 |
| high | 33% | 1.14% | 0.75 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.040% | -1.2% | 2328 |
| LCI@2004-01-02 | LCI | 0.030% | 0.9% | 1639 |
| GME@2004-01-02 | GME | -0.030% | -0.9% | 2285 |
| CWEI@2004-01-02 |  | -0.030% | -0.9% | 1340 |
| BZH@2004-01-02 | BZH | 0.030% | 0.9% | 2307 |
| CHRS@2014-11-06 | CHRS | 0.029% | 0.8% | 1491 |
| CLF@2004-01-02 | CLF | -0.029% | -0.8% | 2223 |
| BWS@2004-01-02 | CAL | 0.028% | 0.8% | 2517 |
| ARVN@2018-09-27 | ARVN | -0.027% | -0.8% | 483 |
| WATT@2014-03-28 | WATT | 0.026% | 0.8% | 669 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00141 | 199.7% | -0.2812% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00139 | 171.6% | 0.2389% | 0.7% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00081 | 281.1% | -0.2263% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00137 | 145.0% | 0.1990% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00188 | 95.2% | -0.1791% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00174 | 95.1% | -0.1654% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00047 | 295.4% | 0.1399% | 0.4% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00249 | 52.9% | 0.1316% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00136 | 92.7% | -0.1262% | -0.4% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00302 | -41.2% | 0.1246% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.62% against 1.64%).
- Against the market: long side 0.71% a year (Sharpe 0.47), short side 0.93% (Sharpe 0.67; positive = its names lagged the market); long share 43%. Raw: long 8.56%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.33% | 0.29 | 0.34 |
| mid | 45% | 0.74% | 0.59 | 0.34 |
| high | 34% | 0.56% | 0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.038% | 2.3% | 669 |
| ICPT@2004-01-02 | ICPT | -0.031% | -1.9% | 2012 |
| LCI@2004-01-02 | LCI | 0.029% | 1.8% | 1639 |
| ZAGG@2009-11-10 | ZAGG | 0.028% | 1.7% | 1087 |
| RGEN@2004-01-02 | RGEN | 0.027% | 1.6% | 1911 |
| BWS@2004-01-02 | CAL | 0.026% | 1.6% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.026% | 1.6% | 1491 |
| FLXN@2014-02-12 |  | 0.025% | 1.5% | 1231 |
| MTRX@2004-01-02 | MTRX | 0.024% | 1.5% | 2181 |
| HRTX@2014-01-23 | HRTX | 0.023% | 1.4% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00089 | 281.1% | -0.2490% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00115 | 168.1% | 0.1930% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1646% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00096 | 171.6% | 0.1642% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00082 | 193.5% | 0.1583% | 1.0% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00080 | 188.8% | 0.1512% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1367% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00094 | 130.0% | -0.1216% | -0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00096 | 124.5% | 0.1198% | 0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00115 | 103.9% | -0.1198% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.07 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **660**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
