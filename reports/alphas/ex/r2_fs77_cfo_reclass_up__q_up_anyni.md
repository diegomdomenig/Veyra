# r2_fs77_cfo_reclass_up__q_up_anyni

Interim upward leg without the net-income condition.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.80 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.76 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -105% / 44% / -10% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0038 / -0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.44 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 1.95% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / 2.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.81 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.76 | 0.79 |
| residual Sharpe after momentum and reversal | 0.80 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.80 |
| rank IC x 100 | -0.05 | 0.17 |
| IC t-stat | -0.29 | 1.19 |
| P&L t-stat, gross, unsmoothed | 2.44 | 2.48 |
| Sharpe, gross, best-net half-life | 0.78 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.67 |
| best-net half-life | 5 | 2 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.78 | **0.80** | -0.03 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.76 | 0.77 | -0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.02 | -0.05 | 0.04 | 0.05 | -0.00 | -0.02 | 0.03 | 0.02 | 0.02 | 0.02 | 0.03 | 0.07 | -0.06 | -0.04 | 0.02 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.57 | 0.76 | 1.83% | 0.40% | 3.2% |
| 2 | 0.60 | 0.78 | 1.93% | 0.35% | 2.8% |
| 5 | 0.61 | 0.78 | 1.95% | 0.33% | 2.6% |
| 10 | 0.59 | 0.76 | 1.88% | 0.32% | 2.5% |
| 20 | 0.57 | 0.74 | 1.78% | 0.31% | 2.4% |
| 40 | 0.46 | 0.64 | 1.43% | 0.30% | 2.4% |
| 60 | 0.42 | 0.60 | 1.26% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.08 | -0.09 | -0.05 | -0.01 | -0.01 | 0.00 | -0.00 | 0.02 | 0.04 | 0.01 | 0.02 | 0.02 | 0.01 | -0.00 | -0.01 | -0.03 | -0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | -0.13 | -0.37 | 0.06 | -0.22 | -0.13 | -0.37 |
| 2013 | 0.39 | 3.16 | 2.90 | 3.19 | 2.90 | 3.16 | 2.90 |
| 2014 | -0.53 | 0.77 | 0.51 | 0.69 | 0.41 | 0.77 | 0.51 |
| 2015 | 0.07 | 1.85 | 1.66 | 1.92 | 1.71 | 1.85 | 1.66 |
| 2016 | -0.09 | 1.22 | 1.00 | 1.39 | 1.13 | 1.22 | 1.00 |
| 2017 | 1.22 | -0.26 | -0.55 | -0.33 | -0.65 | -0.26 | -0.55 |
| 2018 | -0.08 | 0.03 | -0.13 | 0.20 | 0.01 | 0.03 | -0.13 |
| 2019 | -0.73 | 0.46 | 0.35 | 0.24 | 0.11 | 0.46 | 0.35 |
| 2020 | 0.06 | -0.94 | -1.07 | -0.97 | -1.11 | -0.94 | -1.07 |
| 2021 | -1.70 | 2.73 | 2.58 | 2.43 | 2.25 | 2.73 | 2.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.78

- Top 1% of name-days: -105% of the gross P&L (44% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.40% against 2.50%).
- Against the market: long side 0.04% a year (Sharpe 0.02), short side 2.48% (Sharpe 0.73; positive = its names lagged the market); long share 1%. Raw: long 7.87%, short -5.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 1.97% | 0.96 | 0.28 |
| mid | 24% | 0.60% | 0.28 | 0.29 |
| high | -3% | -0.06% | -0.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.420% | -16.8% | 547 |
| RUN@2015-08-05 | RUN | -0.324% | -12.9% | 1021 |
| IRTC@2016-10-20 | IRTC | -0.299% | -12.0% | 769 |
| BCEI@2011-12-15 |  | 0.279% | 11.2% | 1295 |
| PZZA@2004-01-02 | PZZA | -0.272% | -10.9% | 2238 |
| UNT@2004-01-02 | UNT | 0.270% | 10.8% | 1650 |
| CATS@2017-04-26 | OTRK | 0.267% | 10.7% | 315 |
| ASF@2004-01-02 | NSP | 0.264% | 10.5% | 2238 |
| WMIH@2015-09-28 | COOP | -0.196% | -7.8% | 614 |
| PIR@2004-01-02 | PIR | 0.192% | 7.7% | 1219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.02581 | 42.9% | -1.1079% | -4.4% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.02384 | 46.3% | -1.1051% | -4.4% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.04305 | -24.7% | 1.0637% | 4.3% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02750 | -33.7% | 0.9268% | 3.7% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02051 | -44.5% | 0.9131% | 3.7% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02253 | 38.8% | -0.8731% | -3.5% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02269 | -37.4% | 0.8485% | 3.4% |  |
| 2019-08-05 | UNT@2004-01-02 | UNT | -0.04290 | -19.4% | 0.8343% | 3.3% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.03163 | -23.2% | 0.7347% | 2.9% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02316 | -31.0% | 0.7186% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: -109% of the gross P&L (44% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.35% against 2.46%).
- Against the market: long side -0.06% a year (Sharpe -0.04), short side 2.53% (Sharpe 0.74; positive = its names lagged the market); long share -2%. Raw: long 7.65%, short -5.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 1.93% | 0.95 | 0.28 |
| mid | 28% | 0.69% | 0.32 | 0.29 |
| high | -7% | -0.16% | -0.09 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.498% | -20.3% | 547 |
| IRTC@2016-10-20 | IRTC | -0.319% | -13.0% | 759 |
| RUN@2015-08-05 | RUN | -0.302% | -12.3% | 1011 |
| PZZA@2004-01-02 | PZZA | -0.280% | -11.4% | 2228 |
| CATS@2017-04-26 | OTRK | 0.268% | 10.9% | 315 |
| BCEI@2011-12-15 |  | 0.265% | 10.8% | 1295 |
| ASF@2004-01-02 | NSP | 0.252% | 10.3% | 2228 |
| UNT@2004-01-02 | UNT | 0.238% | 9.7% | 1640 |
| WMIH@2015-09-28 | COOP | -0.199% | -8.1% | 614 |
| PIR@2004-01-02 | PIR | 0.195% | 7.9% | 1219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.02596 | 42.9% | -1.1143% | -4.5% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.02403 | 46.3% | -1.1135% | -4.5% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.04305 | -24.7% | 1.0637% | 4.3% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02577 | -33.7% | 0.8685% | 3.5% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02222 | 38.8% | -0.8611% | -3.5% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01924 | -44.5% | 0.8566% | 3.5% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02251 | -37.4% | 0.8417% | 3.4% |  |
| 2019-08-05 | UNT@2004-01-02 | UNT | -0.04174 | -19.4% | 0.8118% | 3.3% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.02321 | 31.6% | -0.7326% | -3.0% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02275 | -31.0% | 0.7062% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.12 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **32,804**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
