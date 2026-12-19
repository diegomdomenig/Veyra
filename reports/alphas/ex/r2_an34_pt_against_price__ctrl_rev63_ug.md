# r2_an34_pt_against_price__ctrl_rev63_ug

Control: minus the own 63-session log return through t-1 on the ug book's names, every other universe name at 0 (ungated).

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 43% / 11% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.79% / -0.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.65 |
| residual Sharpe after momentum and reversal | 0.62 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.69 |
| rank IC x 100 | 0.23 | 0.12 |
| IC t-stat | 1.02 | 0.69 |
| P&L t-stat, gross, unsmoothed | 1.98 | 1.94 |
| Sharpe, gross, best-net half-life | 0.55 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.38 |
| best-net half-life | 10 | 10 |
| style R² | 0.05 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.62** | -0.09 | 0.10 | 0.03 |
| unsmoothed (h0) | 0.66 | 0.62 | -0.09 | 0.10 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.11 | 0.02 | -0.03 | 0.00 | 0.07 | -0.16 | -0.05 | -0.00 | -0.12 | 0.06 | 0.08 | -0.01 | 0.03 | -0.01 | 0.05 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.66 | -0.17% | 1.91% | 15.2% |
| 2 | 0.18 | 0.58 | 0.51% | 1.00% | 7.9% |
| 5 | 0.21 | 0.53 | 0.58% | 0.75% | 5.9% |
| 10 | 0.27 | 0.55 | 0.76% | 0.62% | 4.9% |
| 20 | 0.22 | 0.46 | 0.60% | 0.48% | 3.8% |
| 40 | 0.21 | 0.44 | 0.55% | 0.42% | 3.3% |
| 60 | 0.05 | 0.28 | 0.13% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.35 | 0.33 | 0.31 | 0.30 | 0.23 | 0.25 | 0.25 | 0.26 | 0.28 | 0.28 | 0.18 | 0.26 | 0.19 | 0.26 | 0.15 | 0.14 | 0.14 | 0.14 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.33 | 2.15 | 1.56 | 2.15 | 1.56 | 2.39 | 2.13 |
| 2013 | 0.38 | -0.23 | -1.19 | -0.23 | -1.19 | -0.50 | -0.88 |
| 2014 | -0.36 | -1.91 | -2.78 | -1.91 | -2.78 | -1.52 | -1.81 |
| 2015 | -0.33 | 1.84 | 1.22 | 1.84 | 1.22 | 2.49 | 2.20 |
| 2016 | -1.33 | 2.37 | 1.95 | 2.37 | 1.95 | 2.42 | 2.24 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.38 | 1.37 | 0.78 | 1.37 | 0.78 | 1.52 | 1.30 |
| 2019 | 0.97 | 1.59 | 0.63 | 1.59 | 0.63 | 0.17 | -0.15 |
| 2020 | -0.41 | 0.91 | 0.12 | 0.91 | 0.12 | 0.24 | -0.10 |
| 2021 | 0.62 | 0.62 | -0.25 | 0.62 | -0.25 | 0.62 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 80% of the gross P&L (43% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.96% against 1.90%).
- Against the market: long side 1.07% a year (Sharpe 0.36), short side 0.83% (Sharpe 0.33; positive = its names lagged the market); long share 57%. Raw: long 7.49%, short -5.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.06% | -0.04 | 0.14 |
| mid | 49% | 0.94% | 0.51 | 0.19 |
| high | 54% | 1.02% | 0.46 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AERI@2013-10-25 | AERI | 0.307% | 16.2% | 975 |
| AVII@2004-01-02 | SRPT | 0.266% | 14.0% | 1504 |
| GDP@2004-01-02 | GDP | -0.191% | -10.1% | 549 |
| ZONA@2004-01-02 | RPRX | -0.175% | -9.2% | 566 |
| OAS@2010-06-17 | OAS | 0.163% | 8.6% | 953 |
| SM@2004-01-02 | SM | -0.133% | -7.0% | 1353 |
| OIS@2004-01-02 | OIS | -0.131% | -6.9% | 1121 |
| EPZM@2013-05-31 | EPZM | 0.118% | 6.2% | 1036 |
| MTDR@2012-02-02 | MTDR | -0.118% | -6.2% | 1215 |
| PAY@2005-04-29 |  | 0.104% | 5.5% | 725 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-06-16 | AERI@2013-10-25 | AERI | 0.02669 | 50.0% | 1.3357% | 7.1% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.01430 | 74.3% | -1.0629% | -5.6% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.01964 | 45.4% | 0.8911% | 4.7% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | -0.01740 | 44.9% | -0.7809% | -4.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00869 | -89.9% | -0.7808% | -4.1% | yes |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.01210 | 61.9% | -0.7488% | -4.0% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | 0.01864 | -40.0% | -0.7448% | -3.9% |  |
| 2014-01-16 | BBY@2004-01-02 | BBY | 0.02413 | -28.6% | -0.6898% | -3.6% |  |
| 2019-08-02 | BL@2016-10-28 | BL | 0.02001 | 31.7% | 0.6337% | 3.3% |  |
| 2014-09-18 | ZONA@2004-01-02 | RPRX | 0.02823 | -21.7% | -0.6115% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.13 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **92,199**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
