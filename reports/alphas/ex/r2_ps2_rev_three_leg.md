# r2_ps2_rev_three_leg

Sum over the 3 newest days (close panel, d = t-1) of 2^(-j/2) (0.5 a - b - 2c): a = overnight, b = open -> VWAP, c = VWAP -> close legs in sigma units (catalogue main).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.13** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.87 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.14 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.08 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.41 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.96 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 16.6% |
| cost-model cost a year | 5.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.21% / 1.05% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.77 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.97 | 0.48 |
| residual Sharpe after momentum and reversal | 0.87 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.77 |
| rank IC x 100 | 0.01 | -0.04 |
| IC t-stat | 0.08 | -0.26 |
| P&L t-stat, gross, unsmoothed | 2.41 | 1.41 |
| Sharpe, gross, best-net half-life | 0.78 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.52 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.13 | **0.87** | 0.02 | 0.66 | 0.74 |
| unsmoothed (h0) | 0.97 | 0.56 | 0.02 | 0.53 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.33 | 0.05 | -0.13 | 0.08 | 0.30 | -0.23 | -0.58 | -0.08 | -0.22 | 0.13 | 0.24 | 0.17 | 0.17 | -0.01 | 0.52 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.86 | 0.97 | -7.74% | 10.12% | 80.3% |
| 2 | -0.96 | 1.13 | -2.74% | 5.73% | 45.5% |
| 5 | -0.33 | 1.12 | -0.95% | 3.94% | 31.2% |
| 10 | -0.07 | 1.02 | -0.20% | 2.88% | 22.8% |
| 20 | -0.03 | 0.78 | -0.08% | 2.09% | 16.6% |
| 40 | -0.11 | 0.50 | -0.32% | 1.53% | 12.1% |
| 60 | -0.18 | 0.34 | -0.55% | 1.30% | 10.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.05 | 0.05 | 0.01 | 0.12 | 0.18 | -0.07 | -0.13 | -0.15 | 0.12 | 0.22 | 0.12 | 0.09 | 0.12 | 0.05 | 0.07 | 0.00 | -0.01 | -0.19 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 1.83 | -2.06 | 3.48 | -3.70 | 1.59 | 0.50 |
| 2013 | 0.03 | 3.16 | -1.95 | 2.57 | -6.36 | 1.35 | -0.37 |
| 2014 | -0.23 | 0.39 | -2.54 | -0.66 | -6.10 | -0.39 | -1.37 |
| 2015 | 0.35 | 1.76 | -1.23 | 1.74 | -3.66 | -0.16 | -1.23 |
| 2016 | -0.39 | 0.09 | -2.94 | 0.22 | -5.05 | 0.22 | -0.86 |
| 2017 | 0.26 | 2.00 | -1.47 | 1.80 | -4.51 | 1.15 | -0.12 |
| 2018 | 0.13 | 0.32 | -3.12 | 1.32 | -4.56 | -1.13 | -2.21 |
| 2019 | -0.47 | -0.01 | -3.12 | -1.00 | -6.88 | 1.52 | 0.45 |
| 2020 | 0.03 | 1.74 | 0.81 | 1.59 | -0.12 | 1.17 | 0.78 |
| 2021 | -0.19 | 1.70 | -0.03 | 0.76 | -2.40 | 2.46 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.13

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 3.15% against 3.24%).
- Against the market: long side 1.75% a year (Sharpe 1.12), short side 1.48% (Sharpe 1.06; positive = its names lagged the market); long share 54%. Raw: long 9.63%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.98% | 0.79 | 0.34 |
| mid | 44% | 1.42% | 1.18 | 0.33 |
| high | 26% | 0.84% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.037% | -1.1% | 2328 |
| UNFI@2004-01-02 | UNFI | -0.031% | -1.0% | 2517 |
| WATT@2014-03-28 | WATT | 0.030% | 0.9% | 669 |
| CZR@2012-02-08 |  | -0.029% | -0.9% | 1823 |
| GLNG@2004-01-02 | GLNG | 0.029% | 0.9% | 2517 |
| TGI@2004-01-02 | TGI | 0.028% | 0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.028% | 0.9% | 2055 |
| ELY@2004-01-02 | ELY | 0.026% | 0.8% | 2517 |
| HA@2004-01-02 | HA | -0.026% | -0.8% | 2370 |
| X@2004-01-02 | X | -0.025% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00141 | 199.7% | -0.2807% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00078 | 281.1% | -0.2201% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 230.9% | 0.2138% | 0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00136 | 140.1% | 0.1903% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1757% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00098 | 170.8% | 0.1670% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00096 | 171.6% | 0.1641% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00149 | 109.7% | 0.1635% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00121 | 119.6% | 0.1443% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1364% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.97

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.54% against 2.62%).
- Against the market: long side 1.41% a year (Sharpe 0.95), short side 1.22% (Sharpe 0.91; positive = its names lagged the market); long share 54%. Raw: long 9.29%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.79% | 0.68 | 0.34 |
| mid | 46% | 1.21% | 1.01 | 0.34 |
| high | 24% | 0.63% | 0.56 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZAGG@2009-11-10 | ZAGG | 0.030% | 1.2% | 1087 |
| CZR@2012-02-08 |  | -0.028% | -1.1% | 1819 |
| CHRS@2014-11-06 | CHRS | 0.028% | 1.1% | 1491 |
| WATT@2014-03-28 | WATT | 0.025% | 1.0% | 669 |
| FLXN@2014-02-12 |  | 0.025% | 0.9% | 1231 |
| AER@2006-11-21 | AER | -0.024% | -0.9% | 2517 |
| VRX@2004-01-02 | BHC | 0.023% | 0.9% | 2517 |
| SCTY@2012-12-13 |  | -0.023% | -0.9% | 750 |
| CWEI@2004-01-02 |  | -0.023% | -0.9% | 1337 |
| TWOU@2014-03-28 | TWOU | -0.023% | -0.9% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00084 | 281.1% | -0.2374% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00076 | 295.4% | 0.2249% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00096 | 193.5% | 0.1859% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00088 | 199.7% | -0.1753% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00109 | 134.8% | 0.1466% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00093 | 140.1% | 0.1297% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00118 | 109.7% | 0.1294% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 130.4% | -0.1287% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00076 | 168.1% | 0.1280% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00100 | 121.7% | 0.1213% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.10 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **75,658**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
