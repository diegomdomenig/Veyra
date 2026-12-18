# r2_fs77_cfo_reclass_up__q_up_nomask

Interim upward leg without the adoption mask.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.03** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.02 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.99 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 43% / -15% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0035 / -0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.18 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.82 |
| Sharpe, net, traded one session later | 0.82 |
| Sharpe, net of the cost model ($100M) | 0.57 |
| annual return, net of 5 bps | 2.52% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 2.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 1.06 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.98 | 1.03 |
| residual Sharpe after momentum and reversal | 1.02 | 1.08 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 1.03 |
| rank IC x 100 | 0.20 | 0.25 |
| IC t-stat | 1.22 | 1.80 |
| P&L t-stat, gross, unsmoothed | 3.18 | 3.27 |
| Sharpe, gross, best-net half-life | 1.02 | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.83 | 0.90 |
| best-net half-life | 5 | 2 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.03 | **1.02** | 0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.98 | 0.97 | 0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.00 | -0.03 | -0.03 | 0.09 | 0.01 | 0.03 | 0.02 | 0.04 | 0.02 | -0.01 | 0.02 | 0.01 | -0.06 | -0.01 | 0.02 | 0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.76 | 0.98 | 2.33% | 0.43% | 3.4% |
| 2 | 0.82 | 1.03 | 2.52% | 0.37% | 2.9% |
| 5 | 0.83 | 1.02 | 2.52% | 0.35% | 2.7% |
| 10 | 0.81 | 1.01 | 2.43% | 0.33% | 2.6% |
| 20 | 0.79 | 0.99 | 2.30% | 0.32% | 2.5% |
| 40 | 0.73 | 0.94 | 2.00% | 0.31% | 2.4% |
| 60 | 0.65 | 0.87 | 1.68% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.20 | 0.19 | 0.18 | 0.23 | 0.26 | 0.25 | 0.26 | 0.24 | 0.25 | 0.26 | 0.24 | 0.24 | 0.24 | 0.23 | 0.23 | 0.23 | 0.22 | 0.25 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.32 | 0.10 | 0.28 | 0.03 | 0.20 | -0.01 |
| 2013 | -0.07 | 3.88 | 3.65 | 3.85 | 3.60 | 3.83 | 3.61 |
| 2014 | -0.17 | 1.13 | 0.88 | 1.09 | 0.82 | 1.08 | 0.84 |
| 2015 | 0.05 | 1.61 | 1.43 | 1.60 | 1.41 | 1.62 | 1.44 |
| 2016 | 0.21 | 1.32 | 1.11 | 1.46 | 1.23 | 1.26 | 1.07 |
| 2017 | 1.20 | -0.99 | -1.33 | -0.95 | -1.34 | -0.88 | -1.21 |
| 2018 | 1.04 | -0.27 | -0.64 | -0.33 | -0.73 | -0.31 | -0.67 |
| 2019 | 0.84 | 0.02 | -0.26 | -0.09 | -0.38 | -0.00 | -0.27 |
| 2020 | -0.08 | -0.10 | -0.26 | -0.21 | -0.38 | -0.06 | -0.22 |
| 2021 | -1.20 | 2.48 | 2.32 | 2.33 | 2.16 | 2.58 | 2.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.03

- Top 1% of name-days: -56% of the gross P&L (43% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 2.96% against 3.13%).
- Against the market: long side 0.49% a year (Sharpe 0.34), short side 2.65% (Sharpe 0.81; positive = its names lagged the market); long share 16%. Raw: long 8.36%, short -5.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 2.01% | 0.96 | 0.30 |
| mid | 33% | 1.02% | 0.52 | 0.32 |
| high | 3% | 0.10% | 0.05 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.393% | -12.6% | 1300 |
| CATS@2017-04-26 | OTRK | 0.375% | 12.0% | 315 |
| BCEI@2011-12-15 |  | 0.333% | 10.6% | 1397 |
| DVN@2004-01-02 | DVN | -0.297% | -9.5% | 2517 |
| PIR@2004-01-02 | PIR | 0.250% | 8.0% | 1219 |
| PZZA@2004-01-02 | PZZA | -0.245% | -7.8% | 2517 |
| VC@2011-01-10 | VC | -0.228% | -7.3% | 1977 |
| TTD@2016-09-21 | TTD | -0.227% | -7.3% | 1070 |
| CURO@2017-12-07 | CURO | -0.208% | -6.6% | 169 |
| TWGP@2004-10-21 | TWGP | 0.181% | 5.8% | 462 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.02838 | 46.3% | -1.3155% | -4.2% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02921 | -44.5% | 1.3003% | 4.2% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02557 | 38.8% | -0.9912% | -3.2% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.03044 | 31.6% | -0.9607% | -3.1% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02455 | -37.4% | 0.9180% | 2.9% |  |
| 2021-05-10 | TTD@2016-09-21 | TTD | -0.03334 | -26.0% | 0.8662% | 2.8% |  |
| 2020-11-06 | TTD@2016-09-21 | TTD | -0.03206 | 26.6% | -0.8522% | -2.7% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02600 | -31.0% | 0.8068% | 2.6% |  |
| 2015-09-14 | RPTP@2009-10-27 | RPTP | -0.02103 | -37.5% | 0.7882% | 2.5% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.01881 | 38.3% | -0.7207% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: -62% of the gross P&L (43% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 2.84% against 3.01%).
- Against the market: long side 0.48% a year (Sharpe 0.33), short side 2.54% (Sharpe 0.77; positive = its names lagged the market); long share 16%. Raw: long 8.35%, short -5.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.97% | 0.94 | 0.30 |
| mid | 33% | 1.00% | 0.51 | 0.32 |
| high | 1% | 0.03% | 0.02 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CATS@2017-04-26 | OTRK | 0.384% | 12.8% | 315 |
| RUN@2015-08-05 | RUN | -0.374% | -12.4% | 1300 |
| BCEI@2011-12-15 |  | 0.316% | 10.5% | 1397 |
| DVN@2004-01-02 | DVN | -0.295% | -9.8% | 2517 |
| TTD@2016-09-21 | TTD | -0.256% | -8.5% | 1070 |
| PZZA@2004-01-02 | PZZA | -0.255% | -8.5% | 2517 |
| PIR@2004-01-02 | PIR | 0.253% | 8.4% | 1219 |
| VC@2011-01-10 | VC | -0.233% | -7.8% | 1977 |
| CURO@2017-12-07 | CURO | -0.199% | -6.6% | 169 |
| TWGP@2004-10-21 | TWGP | 0.182% | 6.1% | 462 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.02841 | 46.3% | -1.3165% | -4.4% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02921 | -44.5% | 1.3003% | 4.3% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02562 | 38.8% | -0.9932% | -3.3% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.03091 | 31.6% | -0.9758% | -3.2% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02581 | -37.4% | 0.9653% | 3.2% |  |
| 2020-11-06 | TTD@2016-09-21 | TTD | -0.03531 | 26.6% | -0.9384% | -3.1% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02607 | -31.0% | 0.8092% | 2.7% |  |
| 2021-05-10 | TTD@2016-09-21 | TTD | -0.03096 | -26.0% | 0.8044% | 2.7% |  |
| 2015-09-14 | RPTP@2009-10-27 | RPTP | -0.02092 | -37.5% | 0.7844% | 2.6% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.01879 | 38.3% | -0.7199% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.07 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **32,846**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
