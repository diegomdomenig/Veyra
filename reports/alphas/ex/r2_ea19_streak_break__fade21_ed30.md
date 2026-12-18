# r2_ea19_streak_break__fade21_ed30

EA19 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): __fade21 on records last edited within 30 days of the release.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 121% / 47% / 27% |
| rank IC (1 session ahead), mean | -0.0054 |
| IC information ratio, annualised | -1.00 |
| IC t-stat (Newey-West, 10 lags) | -1.94 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0045 / 0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -1.94 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 7.4% |
| cost-model cost a year | 5.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / -0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.30 |
| residual Sharpe after momentum and reversal | 0.56 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.31 |
| rank IC x 100 | -0.54 | -0.65 |
| IC t-stat | -1.94 | -2.75 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.01 |
| Sharpe, gross, best-net half-life | 0.46 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.05 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.56** | -0.02 | -0.06 | 0.01 |
| unsmoothed (h0) | 0.46 | 0.56 | -0.02 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.02 | -0.11 | 0.09 | -0.04 | -0.01 | -0.03 | 0.17 | -0.01 | 0.01 | 0.04 | 0.02 | 0.06 | 0.04 | -0.05 | 0.05 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.46 | -0.08% | 0.94% | 7.4% |
| 2 | -0.32 | 0.09 | -0.64% | 0.72% | 5.7% |
| 5 | -0.27 | 0.13 | -0.53% | 0.66% | 5.2% |
| 10 | -0.34 | 0.05 | -0.69% | 0.64% | 5.1% |
| 20 | -0.56 | -0.26 | -1.26% | 0.48% | 3.8% |
| 40 | -0.57 | -0.29 | -1.08% | 0.33% | 2.6% |
| 60 | -0.56 | -0.28 | -1.05% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.54 | -0.35 | -0.41 | -0.35 | -0.35 | -0.39 | -0.31 | -0.31 | -0.32 | -0.33 | -0.36 | -0.29 | -0.22 | -0.27 | -0.12 | -0.11 | -0.29 | -0.33 | -0.34 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 1.01 | -0.63 | -0.81 | -0.63 | -0.81 | -0.63 | -0.81 |
| 2014 | -0.77 | -1.38 | -1.99 | -1.38 | -1.99 | -1.38 | -1.99 |
| 2015 | -0.18 | 1.12 | 0.38 | 1.12 | 0.38 | 1.12 | 0.38 |
| 2016 | -0.07 | -0.90 | -1.56 | -0.90 | -1.56 | -0.90 | -1.56 |
| 2017 | -1.13 | 0.85 | 0.25 | 0.85 | 0.25 | 0.85 | 0.25 |
| 2018 | -1.28 | 0.70 | -0.01 | 0.70 | -0.01 | 0.70 | -0.01 |
| 2019 | -1.74 | 0.36 | -0.43 | 0.36 | -0.43 | 0.36 | -0.43 |
| 2020 | 0.99 | 1.66 | 1.33 | 1.66 | 1.33 | 1.66 | 1.33 |
| 2021 | -0.39 | 0.36 | -0.29 | 0.36 | -0.29 | 0.36 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 121% of the gross P&L (47% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.89% against 0.94%).
- Against the market: long side 0.99% a year (Sharpe 0.58), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 3.17%, short -2.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.46% | 0.32 | 0.11 |
| mid | 89% | 0.84% | 0.60 | 0.11 |
| high | -37% | -0.35% | -0.41 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.117% | 12.5% | 756 |
| CXO@2007-08-03 | CXO | 0.097% | 10.3% | 709 |
| GPRE@2006-03-15 | GPRE | 0.092% | 9.8% | 711 |
| GKOS@2015-06-25 | GKOS | 0.090% | 9.6% | 586 |
| REVG@2017-01-27 | REVG | 0.089% | 9.5% | 260 |
| DYN@2012-10-03 | DYN | 0.089% | 9.4% | 386 |
| PTEN@2004-01-02 | PTEN | -0.085% | -9.1% | 636 |
| KNL@2004-12-14 |  | -0.084% | -8.9% | 766 |
| NKTR@2004-01-02 | NKTR | -0.083% | -8.8% | 820 |
| PBA@2012-04-02 | PBA | -0.071% | -7.5% | 765 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01639 | 74.1% | 1.2150% | 12.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.01519 | 65.2% | -0.9900% | -10.5% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.01515 | 60.8% | -0.9215% | -9.8% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | 0.01145 | -60.5% | -0.6935% | -7.4% |  |
| 2020-03-24 | TOL@2004-01-02 | TOL | 0.01756 | 39.1% | 0.6859% | 7.3% |  |
| 2020-03-17 | PCR@2004-01-02 | TPC | -0.01459 | -45.4% | 0.6625% | 7.1% |  |
| 2020-03-20 | GCA@2005-09-23 | EVRI | 0.01453 | 45.3% | 0.6578% | 7.0% |  |
| 2020-03-24 | PBA@2012-04-02 | PBA | 0.01777 | 35.4% | 0.6291% | 6.7% |  |
| 2020-03-24 | AGS@2018-01-26 | AGS | -0.01551 | 39.1% | -0.6070% | -6.5% |  |
| 2018-08-29 | GKOS@2015-06-25 | GKOS | 0.01470 | 40.3% | 0.5928% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | -0.39 | -0.99 |

## Trials

Trials in this window, every evaluation counted: **51,382**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
