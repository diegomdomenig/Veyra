# r2_ma31_homebuilt_surprise_index_cyclical

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: decay 30 sessions, z-score over 360 sessions (the catalogue's main; its 1,260 capped by the look-back rule).

Family MA, catalogue idea MA31; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 10% / -37% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 0.87 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0033 / 0.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 9.1% |
| cost-model cost a year | 3.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.13.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.56 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.45 | 0.27 |
| residual Sharpe after momentum and reversal | 0.46 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.54 |
| rank IC x 100 | 0.33 | 0.30 |
| IC t-stat | 0.87 | 0.48 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.38 |
| Sharpe, gross, best-net half-life | 0.42 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.37 |
| best-net half-life | 2 | 20 |
| style R² | 0.16 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.46** | -0.03 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.45 | 0.46 | -0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | 0.15 | 0.01 | -0.04 | -0.01 | 0.01 | 0.05 | 0.25 | -0.14 | -0.06 | -0.21 | -0.14 | -0.23 | 0.09 | 0.16 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.45 | -0.32% | 1.45% | 11.5% |
| 2 | -0.03 | 0.42 | -0.08% | 1.14% | 9.1% |
| 5 | -0.26 | 0.16 | -0.80% | 1.05% | 8.4% |
| 10 | -0.24 | 0.19 | -0.76% | 1.10% | 8.7% |
| 20 | -0.28 | 0.06 | -0.84% | 0.77% | 6.1% |
| 40 | -0.44 | -0.19 | -1.26% | 0.48% | 3.8% |
| 60 | -0.36 | -0.12 | -1.01% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.36 | 0.39 | 0.33 | 0.29 | 0.14 | -0.07 | -0.24 | -0.12 | -0.11 | -0.21 | -0.06 | -0.18 | -0.32 | -0.14 | 0.02 | 0.02 | -0.23 | -0.07 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.23 | 0.35 | -0.11 | 0.35 | -0.11 | 0.36 | -0.01 |
| 2023 | 0.43 | 0.59 | -0.09 | 0.59 | -0.09 | 0.52 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: -21% of the gross P&L (10% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.49% against 1.38%).
- Against the market: long side 1.20% a year (Sharpe 0.69), short side 0.18% (Sharpe 0.09; positive = its names lagged the market); long share 87%. Raw: long 2.12%, short -0.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.35% | 0.26 | 0.31 |
| mid | 72% | 0.99% | 0.67 | 0.33 |
| high | 2% | 0.03% | 0.02 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETQ@2017-07-21 | PETQ | -0.156% | -11.4% | 501 |
| FSLY@2019-05-17 | FSLY | -0.132% | -9.6% | 501 |
| NEO@2012-12-10 | NEO | -0.130% | -9.5% | 501 |
| SNTA@2007-02-06 | MDGL | -0.115% | -8.4% | 501 |
| RETA@2016-05-26 |  | 0.104% | 7.6% | 439 |
| YMAB@2018-09-21 | YMAB | 0.102% | 7.4% | 210 |
| GE@2004-01-02 | GE | 0.100% | 7.3% | 501 |
| TWOU@2014-03-28 | TWOU | -0.099% | -7.2% | 355 |
| DKNG@2020-04-24 | DKNG | -0.093% | -6.8% | 351 |
| PACB@2010-10-27 | PACB | -0.091% | -6.6% | 458 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00075 | 268.1% | -0.2008% | -7.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00048 | 259.7% | 0.1250% | 4.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00056 | 198.9% | 0.1109% | 4.1% |  |
| 2023-11-02 | LMND@2020-07-02 | LMND | -0.00184 | 47.0% | -0.0863% | -3.2% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | 0.00191 | -44.3% | -0.0848% | -3.1% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00070 | 118.4% | 0.0833% | 3.0% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00083 | 93.9% | -0.0780% | -2.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00057 | 135.8% | 0.0772% | 2.8% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | 0.00168 | 44.9% | 0.0755% | 2.8% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | -0.00115 | -59.6% | 0.0686% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.31 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **5,230**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
