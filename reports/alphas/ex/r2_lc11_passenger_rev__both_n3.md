# r2_lc11_passenger_rev__both_n3

As both, articles with 2-3 tickers only.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.18 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.24 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 31% / -177% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0325 / 0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 5.4% |
| cost-model cost a year | 2.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 0.47% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.22 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.06 | -0.01 |
| residual Sharpe after momentum and reversal | 0.18 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.22 |
| rank IC x 100 | 0.15 | -0.02 |
| IC t-stat | 0.57 | -0.10 |
| P&L t-stat, gross, unsmoothed | -0.19 | -0.04 |
| Sharpe, gross, best-net half-life | 0.22 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.22 | **0.18** | -0.02 | 0.04 | 0.01 |
| unsmoothed (h0) | -0.06 | -0.10 | 0.02 | 0.09 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.07 | -0.03 | 0.03 | -0.03 | -0.03 | -0.05 | -0.02 | 0.06 | -0.01 | -0.00 | -0.03 | 0.03 | 0.03 | -0.01 | 0.02 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.47 | -0.06 | -18.52% | 17.83% | 141.5% |
| 2 | -1.62 | -0.30 | -7.95% | 6.24% | 49.6% |
| 5 | -1.11 | -0.18 | -4.13% | 3.21% | 25.4% |
| 10 | -0.76 | -0.04 | -2.28% | 1.92% | 15.2% |
| 20 | -0.49 | 0.08 | -1.23% | 1.19% | 9.4% |
| 40 | -0.24 | 0.22 | -0.55% | 0.81% | 6.4% |
| 60 | -0.20 | 0.22 | -0.45% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | -0.08 | 0.13 | -0.46 | 0.16 | -0.35 | 0.54 | 0.06 | 0.20 | -0.25 | -0.25 | -0.41 | -0.03 | 0.44 | 0.33 | 0.15 | -0.31 | 0.15 | -0.28 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.79 | 2.08 | 1.58 | 0.11 | -2.33 | 2.03 | 1.55 |
| 2013 | 0.50 | -0.65 | -1.17 | -1.07 | -4.09 | -0.29 | -0.77 |
| 2014 | -0.15 | 0.88 | 0.30 | 0.09 | -3.33 | 0.78 | 0.24 |
| 2015 | -1.36 | 0.95 | 0.43 | -0.86 | -3.44 | 0.43 | -0.03 |
| 2016 | 0.06 | 0.33 | -0.30 | -0.83 | -4.08 | 0.40 | -0.15 |
| 2017 | 1.05 | 1.10 | 0.43 | 1.37 | -1.86 | 0.98 | 0.35 |
| 2018 | 0.26 | 0.47 | -0.11 | 0.80 | -1.81 | 0.66 | 0.12 |
| 2019 | 0.43 | -0.49 | -1.03 | -0.78 | -3.58 | -0.31 | -0.81 |
| 2020 | 1.35 | 0.12 | -0.22 | -0.84 | -2.74 | 0.37 | 0.06 |
| 2021 | 0.29 | -1.08 | -1.38 | 0.73 | -0.57 | -1.15 | -1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.22

- Top 1% of name-days: -13% of the gross P&L (31% of the absolute contributions); top 10 names: -177%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.52% against 0.50%).
- Against the market: long side 0.18% a year (Sharpe 0.10), short side 0.32% (Sharpe 0.14; positive = its names lagged the market); long share 36%. Raw: long 8.02%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -64% | -0.32% | -0.32 | 0.16 |
| mid | 29% | 0.14% | 0.10 | 0.24 |
| high | 136% | 0.68% | 0.36 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACB@2018-10-23 | ACB | 0.207% | 41.3% | 336 |
| AMC@2013-12-18 | AMC | -0.152% | -30.4% | 1491 |
| SOLO@2018-08-09 | SOLO | -0.140% | -27.9% | 60 |
| TERP@2014-07-18 |  | -0.138% | -27.6% | 1281 |
| FDX@2004-01-02 | FDX | -0.120% | -23.9% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.118% | -23.6% | 545 |
| VRX@2004-01-02 | BHC | -0.113% | -22.6% | 2517 |
| LYFT@2019-03-29 | LYFT | -0.112% | -22.3% | 441 |
| MNK@2013-07-01 | MNK | -0.105% | -21.0% | 1301 |
| XLRN@2013-09-19 |  | -0.097% | -19.4% | 1739 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-12 | SOLO@2018-08-09 | SOLO | -0.07507 | 22.7% | -1.7027% | -34.0% |  |
| 2021-02-05 | RIMM@2004-01-02 | BB | -0.09759 | 8.9% | -0.8675% | -17.3% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.01855 | 39.4% | 0.7312% | 14.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00721 | 95.2% | -0.6869% | -13.7% |  |
| 2013-11-07 | ODP@2004-01-02 | ODP | -0.07887 | -8.7% | 0.6833% | 13.7% |  |
| 2021-01-11 | SOLO@2018-08-09 | SOLO | -0.09168 | 7.3% | -0.6665% | -13.3% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.01860 | -35.8% | 0.6660% | 13.3% |  |
| 2020-01-28 | XLRN@2013-09-19 | XLRN | -0.01300 | 50.2% | -0.6521% | -13.0% |  |
| 2020-09-23 | ACB@2018-10-23 | ACB | -0.02069 | -29.4% | 0.6076% | 12.1% |  |
| 2013-11-06 | ODP@2004-01-02 | ODP | -0.09886 | -6.0% | 0.5949% | 11.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 129% of the gross P&L (52% of the absolute contributions); top 10 names: -194%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.64% against -0.49%).
- Against the market: long side 1.32% a year (Sharpe 0.25), short side -1.54% (Sharpe -0.23; positive = its names lagged the market); long share -586%. Raw: long 9.37%, short -9.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 131% | -0.63% | -0.20 | 0.20 |
| mid | 144% | -0.70% | -0.15 | 0.20 |
| high | -175% | 0.85% | 0.14 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APHA@2018-11-02 |  | 0.916% | -188.8% | 97 |
| WYNN@2004-01-02 | WYNN | -0.573% | 118.1% | 2022 |
| CNHI@2013-09-30 | CNHI | -0.469% | 96.6% | 1421 |
| DEPO@2004-01-02 | ASRT | 0.413% | -85.0% | 970 |
| JCP@2004-01-02 | JCP | -0.367% | 75.6% | 1149 |
| SPWRA@2008-09-30 | SPWR | 0.357% | -73.6% | 1893 |
| TRCO@2014-12-05 |  | -0.349% | 71.9% | 805 |
| CACC@2004-01-02 | CACC | 0.343% | -70.7% | 1745 |
| BLUE@2013-06-19 | BLUE | 0.336% | -69.2% | 1512 |
| IIVI@2004-01-02 | IIVI | 0.336% | -69.2% | 2022 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.25382 | -35.8% | 9.0911% | -187.5% |  |
| 2021-02-02 | CACC@2004-01-02 | CACC | -0.37104 | -10.5% | 3.9007% | -80.4% |  |
| 2013-02-28 | JCP@2004-01-02 | JCP | 0.21973 | -17.0% | -3.7279% | 76.9% |  |
| 2018-11-12 | IIVI@2004-01-02 | IIVI | -0.27121 | -12.5% | 3.3964% | -70.0% |  |
| 2017-03-01 | TRCO@2014-12-05 | TRCO | -0.40349 | 8.3% | -3.3429% | 68.9% |  |
| 2012-07-19 | SCSS@2004-01-02 | SCSS | 0.12465 | 26.8% | 3.3382% | -68.8% |  |
| 2020-04-17 | GPS@2004-01-02 | GPS | 0.34809 | 9.4% | 3.2847% | -67.7% |  |
| 2016-06-27 | ONNN@2004-01-02 | ON | 0.34670 | -9.4% | -3.2420% | 66.9% |  |
| 2020-04-06 | SEAS@2013-04-19 | SEAS | 0.19016 | 15.9% | 3.0257% | -62.4% |  |
| 2015-05-04 | DGLY@2008-01-02 | DGLY | -0.15366 | 19.0% | -2.9134% | 60.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.02 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **14,618**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
