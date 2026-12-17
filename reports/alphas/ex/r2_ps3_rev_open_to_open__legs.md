# r2_ps3_rev_open_to_open__legs

Minus (z_id(t-1) + z_on(t)), each leg over its own sigma: equal surprise weight for the gap and yesterday's session.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.38 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.86 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 13% / -6% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.77 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.07 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -1.48 |
| annual return, net of 5 bps | -1.68% |
| daily turnover | 20.8% |
| cost-model cost a year | 7.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.35% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.55 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.58 | 0.12 |
| residual Sharpe after momentum and reversal | 0.38 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.59 |
| rank IC x 100 | 0.18 | 0.18 |
| IC t-stat | 1.52 | 1.05 |
| P&L t-stat, gross, unsmoothed | 1.77 | 0.43 |
| Sharpe, gross, best-net half-life | 0.27 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.27 |
| best-net half-life | 40 | 40 |
| style R² | 0.74 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.82 | **0.38** | -0.05 | 0.86 | 0.77 |
| unsmoothed (h0) | 0.58 | 0.18 | 0.02 | 0.41 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.33 | -0.02 | -0.08 | 0.06 | 0.15 | -0.67 | -0.43 | -0.28 | -0.30 | 0.25 | 0.36 | 0.27 | 0.13 | -0.19 | 0.74 | -1.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.74 | 0.58 | -15.84% | 17.19% | 136.4% |
| 2 | -2.07 | 0.82 | -7.62% | 10.38% | 82.4% |
| 5 | -1.06 | 0.80 | -4.15% | 7.04% | 55.9% |
| 10 | -0.60 | 0.73 | -2.41% | 5.08% | 40.3% |
| 20 | -0.42 | 0.52 | -1.72% | 3.63% | 28.8% |
| 40 | -0.38 | 0.27 | -1.68% | 2.62% | 20.8% |
| 60 | -0.39 | 0.14 | -1.82% | 2.20% | 17.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.09 | 0.12 | -0.06 | -0.11 | 0.02 | -0.12 | -0.01 | -0.24 | 0.01 | 0.05 | 0.00 | 0.15 | 0.01 | -0.23 | -0.01 | -0.08 | 0.05 | -0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.20 | -3.87 | 1.66 | -9.83 | 1.54 | 0.66 |
| 2013 | -0.03 | 1.10 | -5.62 | 0.07 | -13.58 | -0.02 | -1.16 |
| 2014 | -0.04 | -0.45 | -4.74 | -1.39 | -11.11 | -0.51 | -1.36 |
| 2015 | 0.44 | 0.60 | -3.24 | 0.68 | -7.26 | -1.04 | -1.59 |
| 2016 | 0.01 | 0.49 | -3.85 | 0.70 | -7.09 | 1.65 | 0.66 |
| 2017 | 0.46 | 0.92 | -4.24 | 1.27 | -9.40 | -0.03 | -0.96 |
| 2018 | 0.55 | 1.74 | -3.00 | 2.10 | -7.62 | -0.10 | -0.97 |
| 2019 | -0.50 | -0.87 | -5.14 | -1.65 | -11.25 | 1.26 | 0.41 |
| 2020 | 0.56 | 2.04 | 0.77 | 1.31 | -1.60 | 0.40 | 0.08 |
| 2021 | -0.08 | 0.39 | -1.88 | 0.59 | -4.23 | 0.17 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.82

- Top 1% of name-days: 56% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 3.07% against 3.01%).
- Against the market: long side 1.54% a year (Sharpe 0.77), short side 1.47% (Sharpe 0.80; positive = its names lagged the market); long share 51%. Raw: long 9.39%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.69% | 0.52 | 0.34 |
| mid | 41% | 1.22% | 0.80 | 0.34 |
| high | 37% | 1.10% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.043% | -1.4% | 2328 |
| GME@2004-01-02 | GME | -0.034% | -1.1% | 2285 |
| CLF@2004-01-02 | CLF | -0.031% | -1.0% | 2223 |
| GIII@2004-01-02 | GIII | 0.029% | 1.0% | 2517 |
| LCI@2004-01-02 | LCI | 0.029% | 1.0% | 1639 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1340 |
| ARVN@2018-09-27 | ARVN | -0.028% | -0.9% | 483 |
| OMER@2009-10-08 | OMER | -0.026% | -0.9% | 1742 |
| IPOA@2017-09-29 | SPCE | -0.026% | -0.9% | 545 |
| OSTK@2004-01-02 | OSTK | -0.025% | -0.8% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00171 | 199.7% | -0.3411% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00280 | 95.2% | -0.2664% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00137 | 171.6% | 0.2355% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00134 | 145.0% | 0.1940% | 0.6% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00224 | -73.9% | 0.1652% | 0.5% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00058 | 281.1% | -0.1627% | -0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00147 | 110.5% | 0.1624% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1591% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00067 | 230.9% | -0.1542% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00154 | 95.1% | -0.1462% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: 29% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.62% against 1.60%).
- Against the market: long side 0.58% a year (Sharpe 0.39), short side 1.03% (Sharpe 0.74; positive = its names lagged the market); long share 36%. Raw: long 8.44%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.27% | 0.25 | 0.34 |
| mid | 46% | 0.74% | 0.58 | 0.34 |
| high | 37% | 0.59% | 0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.041% | 2.6% | 669 |
| OMER@2009-10-08 | OMER | -0.031% | -1.9% | 1742 |
| LCI@2004-01-02 | LCI | 0.030% | 1.9% | 1639 |
| MTRX@2004-01-02 | MTRX | 0.029% | 1.8% | 2181 |
| ZAGG@2009-11-10 | ZAGG | 0.027% | 1.7% | 1087 |
| GIII@2004-01-02 | GIII | 0.027% | 1.7% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.026% | -1.6% | 2012 |
| BWS@2004-01-02 | CAL | 0.026% | 1.6% | 2517 |
| ARVN@2018-09-27 | ARVN | -0.026% | -1.6% | 483 |
| CWEI@2004-01-02 |  | -0.025% | -1.6% | 1337 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00084 | 281.1% | -0.2364% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00112 | 168.1% | 0.1875% | 1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00178 | 95.2% | -0.1690% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00090 | 170.8% | -0.1539% | -1.0% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00080 | 188.8% | 0.1518% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1498% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1447% | -0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00106 | 124.5% | 0.1318% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00089 | 145.0% | 0.1295% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 130.4% | -0.1282% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.16 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **856**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
