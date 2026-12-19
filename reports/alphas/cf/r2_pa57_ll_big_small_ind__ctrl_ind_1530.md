# r2_pa57_ll_big_small_ind__ctrl_ind_1530

Control (rx_stat_lagbeta_ind's closest decision-1 form): the industry equal-weighted aggregate of t-1 plus close of t-1 to 15:30 of t, every name scored.

Family PX-A, catalogue idea PA57; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | -0.81 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / -0.80 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / -0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 15% / -97% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -0.65 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -2.75 |
| annual return, net of 5 bps | -1.21% |
| daily turnover | 13.3% |
| cost-model cost a year | 5.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.81 | -0.71 |
| residual Sharpe after momentum and reversal | 0.46 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.24 |
| rank IC x 100 | -0.08 | -0.11 |
| IC t-stat | -0.65 | -0.64 |
| P&L t-stat, gross, unsmoothed | -1.23 | -0.99 |
| Sharpe, gross, best-net half-life | 0.45 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 | -0.76 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.46** | 0.03 | -0.06 | 0.04 |
| unsmoothed (h0) | -0.81 | -0.80 | -0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | -0.10 | 0.06 | 0.09 | -0.08 | 0.09 | 0.15 | -0.05 | 0.07 | -0.06 | -0.08 | 0.09 | -0.08 | -0.03 | 0.08 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.21 | -0.81 | -12.28% | 10.96% | 87.0% |
| 2 | -5.88 | -0.32 | -8.28% | 7.58% | 60.2% |
| 5 | -4.11 | -0.43 | -6.10% | 5.22% | 41.4% |
| 10 | -2.89 | -0.25 | -4.42% | 3.79% | 30.1% |
| 20 | -1.77 | 0.16 | -2.73% | 2.72% | 21.6% |
| 40 | -1.04 | 0.38 | -1.63% | 1.98% | 15.7% |
| 60 | -0.75 | 0.45 | -1.21% | 1.68% | 13.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | 0.04 | -0.00 | -0.14 | -0.21 | -0.20 | -0.16 | 0.23 | 0.08 | -0.22 | -0.05 | 0.04 | -0.02 | 0.02 | 0.19 | -0.08 | 0.08 | 0.22 | -0.12 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.14 | 0.40 | -0.81 | -0.63 | -8.83 | 0.40 | -0.81 |
| 2023 | -0.03 | 0.50 | -0.69 | -1.00 | -9.59 | 0.50 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: -66% of the gross P&L (15% of the absolute contributions); top 10 names: -97%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.82% against 0.72%).
- Against the market: long side 0.32% a year (Sharpe 0.25), short side 0.36% (Sharpe 0.27; positive = its names lagged the market); long share 47%. Raw: long 1.25%, short -0.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.43% | 0.39 | 0.34 |
| mid | -36% | -0.26% | -0.24 | 0.33 |
| high | 76% | 0.55% | 0.60 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RSVA@2021-01-05 | ENVX | 0.254% | 35.5% | 373 |
| RXDX@2021-03-12 |  | -0.242% | -33.8% | 60 |
| BLI@2020-07-17 | BLI | -0.206% | -28.7% | 83 |
| HCAT@2019-07-25 | HCAT | -0.197% | -27.5% | 353 |
| UPST@2020-12-16 | UPST | 0.179% | 25.0% | 395 |
| STPK@2020-10-08 | STEM | -0.166% | -23.2% | 353 |
| KRTX@2019-06-28 | KRTX | -0.163% | -22.7% | 353 |
| COIN@2021-04-14 | COIN | -0.160% | -22.4% | 311 |
| EVA@2015-04-29 | EVA | 0.158% | 22.0% | 251 |
| IPI@2008-04-22 | IPI | -0.153% | -21.4% | 291 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00582 | 69.7% | -0.4059% | -28.5% |  |
| 2022-08-05 | HCAT@2019-07-25 | HCAT | 0.01010 | -37.9% | -0.3825% | -26.9% |  |
| 2022-08-16 | DMYI@2021-01-04 | IONQ | 0.00949 | 31.8% | 0.3016% | 21.2% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00391 | 71.8% | -0.2806% | -19.7% |  |
| 2022-01-06 | BLI@2020-07-17 | BLI | 0.00711 | -39.3% | -0.2792% | -19.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00122 | 198.9% | 0.2432% | 17.1% |  |
| 2022-11-03 | IPI@2008-04-22 | IPI | 0.00968 | -20.5% | -0.1985% | -13.9% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00201 | 93.9% | 0.1884% | 13.2% |  |
| 2022-06-13 | UPST@2020-12-16 | UPST | -0.01556 | -10.3% | 0.1610% | 11.3% |  |
| 2022-10-31 | TSP@2021-04-15 | TSP | -0.00346 | -45.6% | 0.1578% | 11.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.81

- Top 1% of name-days: 43% of the gross P&L (11% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe -0.75 (return a year -0.95% against -1.07%).
- Against the market: long side -1.11% a year (Sharpe -0.98), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 103%. Raw: long -0.18%, short -0.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | -0.58% | -0.70 | 0.33 |
| mid | 16% | -0.17% | -0.20 | 0.32 |
| high | 30% | -0.32% | -0.42 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CDLX@2018-02-09 | CDLX | 0.119% | -11.1% | 231 |
| ROAD@2018-05-04 | ROAD | 0.115% | -10.7% | 501 |
| NOVA@2019-07-25 | NOVA | 0.107% | -10.0% | 501 |
| PACB@2010-10-27 | PACB | -0.106% | 9.9% | 457 |
| KAMNA@2004-01-02 | KAMN | 0.102% | -9.5% | 501 |
| CYTK@2004-04-29 | CYTK | -0.101% | 9.5% | 496 |
| CCXI@2012-02-08 | CCXI | -0.099% | 9.3% | 161 |
| SCSS@2004-01-02 | SNBR | -0.097% | 9.1% | 501 |
| AERI@2013-10-25 | AERI | 0.094% | -8.8% | 174 |
| QTRX@2017-12-07 | QTRX | 0.091% | -8.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00076 | 198.9% | -0.1508% | 7.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00111 | 109.2% | -0.1215% | 5.7% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00156 | 69.4% | -0.1082% | 5.1% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00146 | 69.7% | -0.1019% | 4.8% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00082 | 118.4% | -0.0971% | 4.6% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00121 | 79.2% | 0.0955% | -4.5% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00121 | -74.6% | 0.0906% | -4.3% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00108 | 82.5% | -0.0894% | 4.2% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00102 | -80.6% | -0.0821% | 3.9% | yes |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00121 | -67.2% | 0.0813% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.06 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **6,602**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
