# r2_ma31_homebuilt_surprise_index_cyclical__mkt_d15

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: ``__mkt`` with decay 15.

Family MA, catalogue idea MA31; neutralisation: market+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.15** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.26 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.15 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 10% / 8% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 0.92 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 0.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.87 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 4.48% |
| daily turnover | 9.7% |
| cost-model cost a year | 4.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.23% / 2.71% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.59.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.62 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.69 | 0.19 |
| residual Sharpe after momentum and reversal | 1.26 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.64 |
| rank IC x 100 | 0.55 | 0.42 |
| IC t-stat | 0.92 | 0.54 |
| P&L t-stat, gross, unsmoothed | 0.93 | 0.26 |
| Sharpe, gross, best-net half-life | 1.15 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 | 0.39 |
| best-net half-life | 5 | 5 |
| style R² | 0.11 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.15 | **1.26** | -0.16 | -0.01 | 0.04 |
| unsmoothed (h0) | 0.69 | 0.79 | -0.16 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | 0.09 | 0.00 | -0.00 | -0.04 | -0.11 | -0.00 | 0.18 | -0.14 | -0.10 | -0.16 | -0.10 | -0.19 | 0.03 | 0.11 | 1.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.69 | 1.41% | 1.93% | 15.3% |
| 2 | 0.02 | 0.35 | 0.10% | 1.53% | 12.1% |
| 5 | 0.87 | 1.15 | 4.48% | 1.22% | 9.7% |
| 10 | 0.12 | 0.38 | 0.63% | 1.09% | 8.7% |
| 20 | -0.18 | 0.05 | -0.91% | 0.92% | 7.3% |
| 40 | -0.37 | -0.17 | -1.74% | 0.68% | 5.4% |
| 60 | -0.20 | -0.03 | -0.92% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | 0.38 | 0.49 | 0.46 | 0.66 | 0.07 | 0.04 | 0.23 | 0.20 | -0.00 | -0.27 | -0.32 | -0.32 | -0.50 | -0.32 | -0.01 | 0.25 | -0.37 | -0.08 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.06 | 1.03 | 0.78 | 0.39 | -0.05 | 1.03 | 0.78 |
| 2023 | 1.16 | 1.32 | 1.00 | 1.11 | 0.70 | 1.32 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.15

- Top 1% of name-days: 21% of the gross P&L (10% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 5.92% against 5.94%).
- Against the market: long side 3.23% a year (Sharpe 1.22), short side 2.71% (Sharpe 0.94; positive = its names lagged the market); long share 54%. Raw: long 4.14%, short 1.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 2.63% | 1.35 | 0.31 |
| mid | 35% | 2.09% | 1.01 | 0.32 |
| high | 20% | 1.22% | 0.60 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.132% | 2.2% | 210 |
| NOVA@2019-07-25 | NOVA | 0.127% | 2.1% | 498 |
| TWST@2018-10-31 | TWST | 0.123% | 2.1% | 501 |
| YMAB@2018-09-21 | YMAB | 0.123% | 2.1% | 210 |
| MSGE@2020-04-20 | SPHR | 0.103% | 1.7% | 267 |
| PETQ@2017-07-21 | PETQ | -0.097% | -1.6% | 501 |
| FSLY@2019-05-17 | FSLY | -0.091% | -1.5% | 501 |
| AMC@2013-12-18 | AMC | 0.085% | 1.4% | 417 |
| WTW@2004-01-02 | WW | -0.082% | -1.4% | 309 |
| PRTA@2012-12-21 | PRTA | 0.078% | 1.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00130 | 135.8% | 0.1769% | 1.5% |  |
| 2023-06-02 | WTW@2004-01-02 | WW | -0.01710 | 9.1% | -0.1557% | -1.3% |  |
| 2022-04-08 | LBRT@2018-01-12 | LBRT | 0.02854 | 4.5% | 0.1281% | 1.1% |  |
| 2022-04-08 | FRAC@2017-01-20 | NEX | 0.01474 | 8.2% | 0.1203% | 1.0% |  |
| 2022-12-07 | MSGE@2020-04-20 | MSGE | -0.00965 | -12.0% | 0.1154% | 1.0% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00082 | 118.4% | 0.0966% | 0.8% |  |
| 2023-11-13 | WTW@2004-01-02 | WW | -0.01203 | -7.1% | 0.0850% | 0.7% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | 0.00185 | 44.9% | 0.0829% | 0.7% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | -0.00122 | 67.7% | -0.0826% | -0.7% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00083 | 93.9% | -0.0781% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 31% of the gross P&L (10% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 3.71% against 3.59%).
- Against the market: long side 2.07% a year (Sharpe 0.78), short side 1.52% (Sharpe 0.53; positive = its names lagged the market); long share 58%. Raw: long 2.98%, short 0.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.39% | 0.72 | 0.31 |
| mid | 46% | 1.64% | 0.78 | 0.32 |
| high | 16% | 0.56% | 0.27 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLY@2019-05-17 | FSLY | -0.146% | -4.1% | 501 |
| TWOU@2014-03-28 | TWOU | -0.142% | -4.0% | 355 |
| AMC@2013-12-18 | AMC | 0.136% | 3.8% | 417 |
| PETQ@2017-07-21 | PETQ | -0.123% | -3.4% | 501 |
| TWST@2018-10-31 | TWST | 0.109% | 3.0% | 501 |
| IMGN@2004-01-02 | IMGN | 0.094% | 2.6% | 210 |
| BBIO@2019-06-27 | BBIO | -0.088% | -2.5% | 477 |
| NOVA@2019-07-25 | NOVA | 0.085% | 2.4% | 498 |
| CYRX@2015-07-24 | CYRX | 0.077% | 2.2% | 501 |
| GSHD@2018-04-27 | GSHD | -0.072% | -2.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00108 | 135.8% | 0.1465% | 2.1% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00080 | 118.4% | 0.0948% | 1.3% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | -0.00120 | 67.7% | -0.0812% | -1.1% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00082 | 93.9% | -0.0773% | -1.1% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | 0.00168 | 44.9% | 0.0756% | 1.1% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00124 | -59.6% | -0.0738% | -1.0% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00105 | 69.4% | 0.0729% | 1.0% |  |
| 2023-08-01 | TGTX@2013-05-30 | TGTX | -0.00137 | -49.3% | 0.0673% | 0.9% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00077 | 87.5% | -0.0670% | -0.9% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00079 | 82.5% | -0.0655% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.69 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **5,216**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
