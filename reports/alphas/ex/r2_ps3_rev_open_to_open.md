# r2_ps3_rev_open_to_open

Minus the 1-day open-to-open residual move (x_id of t-1 plus today's gap) over sigma: reversal measured to today's open (catalogue main).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.49 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.94 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.93 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.48 |
| annual return, net of 5 bps | -1.42% |
| daily turnover | 21.9% |
| cost-model cost a year | 7.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.42% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.63 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.56 | 0.15 |
| residual Sharpe after momentum and reversal | 0.49 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.66 |
| rank IC x 100 | 0.08 | 0.08 |
| IC t-stat | 0.61 | 0.44 |
| P&L t-stat, gross, unsmoothed | 1.59 | 0.52 |
| Sharpe, gross, best-net half-life | 0.35 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.19 |
| best-net half-life | 40 | 40 |
| style R² | 0.73 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.90 | **0.49** | -0.03 | 0.91 | 0.82 |
| unsmoothed (h0) | 0.56 | 0.09 | 0.03 | 0.45 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.34 | -0.01 | -0.10 | 0.06 | 0.21 | -0.62 | -0.46 | -0.23 | -0.33 | 0.28 | 0.36 | 0.25 | 0.26 | -0.15 | 0.73 | -1.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.73 | 0.56 | -15.76% | 17.06% | 135.4% |
| 2 | -1.93 | 0.90 | -7.23% | 10.36% | 82.3% |
| 5 | -0.92 | 0.90 | -3.72% | 7.09% | 56.3% |
| 10 | -0.49 | 0.84 | -1.99% | 5.17% | 41.0% |
| 20 | -0.32 | 0.63 | -1.35% | 3.75% | 29.8% |
| 40 | -0.32 | 0.35 | -1.42% | 2.75% | 21.9% |
| 60 | -0.36 | 0.20 | -1.67% | 2.34% | 18.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.14 | -0.11 | -0.10 | 0.03 | -0.08 | 0.01 | -0.25 | -0.01 | 0.08 | 0.02 | 0.12 | -0.02 | -0.18 | 0.02 | -0.02 | 0.03 | -0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 2.35 | -3.54 | 1.92 | -9.04 | 1.66 | 0.77 |
| 2013 | -0.16 | 1.31 | -5.56 | -0.03 | -13.87 | 0.13 | -1.06 |
| 2014 | -0.25 | -0.60 | -4.85 | -1.64 | -11.25 | -0.77 | -1.62 |
| 2015 | 0.36 | 0.92 | -3.02 | 0.74 | -7.22 | -1.15 | -1.77 |
| 2016 | -0.18 | 0.18 | -4.08 | 0.49 | -7.36 | 1.54 | 0.52 |
| 2017 | 0.34 | 1.27 | -3.99 | 1.13 | -9.40 | 0.37 | -0.62 |
| 2018 | 0.50 | 1.83 | -2.81 | 2.17 | -7.29 | -0.34 | -1.21 |
| 2019 | -0.57 | -0.79 | -5.03 | -1.78 | -11.25 | 1.31 | 0.43 |
| 2020 | 0.45 | 2.18 | 0.95 | 1.38 | -1.52 | 0.67 | 0.34 |
| 2021 | -0.25 | 0.49 | -1.78 | 0.54 | -4.34 | 0.49 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.90

- Top 1% of name-days: 63% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 3.42% against 3.38%).
- Against the market: long side 1.80% a year (Sharpe 0.88), short side 1.58% (Sharpe 0.87; positive = its names lagged the market); long share 53%. Raw: long 9.67%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.82% | 0.60 | 0.34 |
| mid | 43% | 1.44% | 0.94 | 0.34 |
| high | 33% | 1.12% | 0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.040% | -1.2% | 2328 |
| GME@2004-01-02 | GME | -0.031% | -0.9% | 2285 |
| CWEI@2004-01-02 |  | -0.030% | -0.9% | 1340 |
| LCI@2004-01-02 | LCI | 0.030% | 0.9% | 1639 |
| BZH@2004-01-02 | BZH | 0.030% | 0.9% | 2307 |
| CHRS@2014-11-06 | CHRS | 0.029% | 0.9% | 1491 |
| CLF@2004-01-02 | CLF | -0.028% | -0.8% | 2223 |
| BWS@2004-01-02 | CAL | 0.028% | 0.8% | 2517 |
| ARVN@2018-09-27 | ARVN | -0.028% | -0.8% | 525 |
| ZAGG@2009-11-10 | ZAGG | 0.027% | 0.8% | 1087 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00141 | 199.7% | -0.2824% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00138 | 171.6% | 0.2373% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00081 | 281.1% | -0.2270% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00136 | 145.0% | 0.1974% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00183 | 95.2% | -0.1741% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00175 | 95.1% | -0.1663% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00047 | 295.4% | 0.1392% | 0.4% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00251 | 52.9% | 0.1329% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00092 | 140.1% | 0.1284% | 0.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00144 | -87.3% | -0.1259% | -0.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.55% against 1.55%).
- Against the market: long side 0.66% a year (Sharpe 0.44), short side 0.89% (Sharpe 0.64; positive = its names lagged the market); long share 43%. Raw: long 8.54%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.25% | 0.22 | 0.34 |
| mid | 49% | 0.76% | 0.59 | 0.34 |
| high | 35% | 0.54% | 0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.038% | 2.5% | 669 |
| ICPT@2012-10-11 | ICPT | -0.031% | -2.0% | 2012 |
| ZAGG@2009-11-10 | ZAGG | 0.030% | 1.9% | 1087 |
| LCI@2004-01-02 | LCI | 0.029% | 1.9% | 1639 |
| RGEN@2004-01-02 | RGEN | 0.027% | 1.7% | 1911 |
| CHRS@2014-11-06 | CHRS | 0.026% | 1.7% | 1491 |
| FLXN@2014-02-12 |  | 0.026% | 1.7% | 1231 |
| BWS@2004-01-02 | CAL | 0.026% | 1.6% | 2517 |
| MTRX@2004-01-02 | MTRX | 0.024% | 1.5% | 2181 |
| BKE@2004-01-02 | BKE | 0.024% | 1.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2476% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00115 | 168.1% | 0.1934% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00072 | 230.9% | -0.1658% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1634% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00080 | 193.5% | 0.1555% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1345% | 0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00121 | 103.9% | -0.1258% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00097 | 124.5% | 0.1208% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00092 | 130.0% | -0.1199% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00091 | 130.4% | -0.1180% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.09 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **6,204**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
