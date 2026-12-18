# r2_ps14_liq_matched_horizon_rev__fast_z3

-Z_3 to t-1 only in the fast third of slow.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.36 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.89 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 17% / -4% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.23 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -1.53 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 23.2% |
| cost-model cost a year | 11.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.08% / 1.39% |
| beta to the equal-weighted market | 0.09 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.81 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.69 | 0.68 |
| residual Sharpe after momentum and reversal | 0.36 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.86 |
| rank IC x 100 | 0.02 | 0.09 |
| IC t-stat | 0.23 | 0.78 |
| P&L t-stat, gross, unsmoothed | 1.75 | 1.91 |
| Sharpe, gross, best-net half-life | 0.66 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.11 |
| best-net half-life | 10 | 10 |
| style R² | 0.54 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.84 | **0.36** | -0.07 | 1.28 | 0.82 |
| unsmoothed (h0) | 0.69 | 0.10 | -0.03 | 1.08 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.35 | 0.06 | -0.07 | 0.04 | 0.21 | -0.24 | -0.63 | -0.02 | -0.29 | 0.13 | 0.24 | 0.13 | 0.15 | -0.02 | 0.54 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.34 | 0.69 | -6.65% | 9.80% | 77.8% |
| 2 | -0.30 | 0.84 | -1.58% | 5.75% | 45.6% |
| 5 | -0.02 | 0.78 | -0.08% | 3.98% | 31.6% |
| 10 | 0.06 | 0.66 | 0.31% | 2.93% | 23.2% |
| 20 | -0.06 | 0.39 | -0.32% | 2.15% | 17.0% |
| 40 | -0.25 | 0.09 | -1.37% | 1.63% | 12.9% |
| 60 | -0.35 | -0.05 | -1.94% | 1.43% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | -0.08 | -0.12 | -0.09 | 0.00 | -0.09 | -0.16 | -0.08 | 0.03 | 0.08 | 0.03 | -0.03 | -0.07 | -0.13 | -0.08 | -0.02 | 0.02 | -0.10 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 2.78 | 0.67 | 3.08 | -0.66 | 2.49 | 1.58 |
| 2013 | 0.32 | 1.50 | -0.75 | 1.10 | -2.97 | -0.19 | -1.24 |
| 2014 | -0.19 | 0.26 | -1.22 | -0.32 | -3.09 | -0.70 | -1.39 |
| 2015 | 0.06 | 0.17 | -1.17 | 0.16 | -2.43 | -0.36 | -0.99 |
| 2016 | -0.24 | -0.39 | -1.88 | -0.26 | -2.96 | 0.83 | 0.07 |
| 2017 | 0.06 | 1.31 | -0.58 | 0.63 | -2.84 | 1.46 | 0.50 |
| 2018 | 0.20 | 1.74 | -0.19 | 2.37 | -0.81 | 0.41 | -0.59 |
| 2019 | -0.69 | -0.63 | -2.29 | -1.13 | -4.10 | 0.66 | -0.19 |
| 2020 | 0.51 | 1.81 | 1.27 | 1.99 | 1.03 | 1.31 | 1.01 |
| 2021 | -0.19 | 0.59 | -0.24 | -0.35 | -1.86 | 0.80 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.84

- Top 1% of name-days: 102% of the gross P&L (17% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 4.46% against 4.42%).
- Against the market: long side 2.56% a year (Sharpe 0.48), short side 1.86% (Sharpe 0.47; positive = its names lagged the market); long share 58%. Raw: long 10.43%, short -6.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 1.20% | 0.59 | 0.25 |
| mid | 40% | 1.78% | 0.75 | 0.40 |
| high | 32% | 1.43% | 0.60 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.100% | -2.3% | 2285 |
| UNFI@2004-01-02 | UNFI | -0.085% | -1.9% | 1850 |
| SGMS@2004-01-02 | SGMS | -0.081% | -1.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.078% | 1.8% | 2055 |
| ICPT@2012-10-11 | ICPT | -0.077% | -1.7% | 2014 |
| UAUA@2006-02-02 | UAL | 0.074% | 1.7% | 2337 |
| AVII@2004-01-02 | SRPT | -0.068% | -1.5% | 2328 |
| DSW@2005-06-29 | DBI | 0.064% | 1.5% | 2075 |
| CWEI@2004-01-02 |  | -0.063% | -1.4% | 1192 |
| CHRS@2014-11-06 | CHRS | 0.061% | 1.4% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00290 | 281.1% | -0.8147% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00497 | 134.8% | -0.6698% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00275 | 199.7% | -0.5501% | -1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00362 | 140.1% | 0.5071% | 1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00495 | 95.2% | -0.4718% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00416 | 112.4% | -0.4681% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00306 | 145.0% | 0.4440% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00250 | 171.6% | 0.4295% | 1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00459 | 92.7% | -0.4255% | -1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00428 | 95.1% | -0.4068% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 71% of the gross P&L (11% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 3.41% against 3.41%).
- Against the market: long side 1.77% a year (Sharpe 0.33), short side 1.65% (Sharpe 0.40; positive = its names lagged the market); long share 52%. Raw: long 9.64%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.24% | 0.64 | 0.25 |
| mid | 35% | 1.21% | 0.51 | 0.40 |
| high | 28% | 0.96% | 0.44 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.135% | -4.0% | 2284 |
| AVII@2004-01-02 | SRPT | -0.111% | -3.3% | 2197 |
| ICPT@2012-10-11 | ICPT | -0.088% | -2.6% | 1984 |
| PBYI@2012-10-19 | PBYI | 0.087% | 2.6% | 1906 |
| RAD@2004-01-02 | RAD | -0.077% | -2.3% | 1376 |
| SGMS@2004-01-02 | SGMS | -0.076% | -2.2% | 2078 |
| INSM@2004-01-02 | INSM | 0.073% | 2.1% | 1548 |
| AMHC@2004-01-02 | TVTY | -0.072% | -2.1% | 1557 |
| XONE@2013-02-07 |  | -0.072% | -2.1% | 1184 |
| PTEN@2004-01-02 | PTEN | 0.070% | 2.1% | 2061 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00281 | 295.4% | 0.8296% | 2.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00239 | 281.1% | -0.6716% | -2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00239 | 193.5% | 0.4618% | 1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00341 | 134.8% | -0.4603% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00199 | 230.9% | -0.4590% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00462 | 95.2% | -0.4403% | -1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00351 | 121.7% | 0.4268% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00206 | 199.7% | -0.4113% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00276 | 145.0% | 0.4007% | 1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00207 | 172.2% | 0.3569% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.01 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **12,546**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
