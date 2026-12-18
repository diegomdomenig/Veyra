# r2_fs90_fourteen_week_quarter__e20

As the main score, entry 20 sessions before the expected release.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.43 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.46 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 55% / 5% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 1.82% |
| daily turnover | 7.2% |
| cost-model cost a year | 3.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.96% / 1.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.41 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.24 | 0.22 |
| residual Sharpe after momentum and reversal | 0.43 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.46 |
| rank IC x 100 | 0.14 | 0.21 |
| IC t-stat | 0.59 | 1.48 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.73 |
| Sharpe, gross, best-net half-life | 0.41 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.30 |
| best-net half-life | 10 | 10 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.41 | **0.43** | -0.05 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.24 | 0.20 | -0.01 | 0.15 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.00 | -0.01 | -0.00 | 0.01 | -0.01 | -0.02 | 0.02 | -0.00 | -0.02 | 0.03 | 0.01 | 0.01 | 0.02 | -0.03 | 0.01 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.24 | 0.12% | 2.05% | 16.3% |
| 2 | 0.14 | 0.33 | 1.35% | 1.53% | 12.1% |
| 5 | 0.18 | 0.35 | 1.56% | 1.19% | 9.4% |
| 10 | 0.25 | 0.41 | 1.82% | 0.91% | 7.2% |
| 20 | 0.14 | 0.31 | 0.77% | 0.67% | 5.3% |
| 40 | -0.17 | 0.01 | -0.73% | 0.50% | 4.0% |
| 60 | -0.30 | -0.12 | -1.16% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.04 | -0.01 | 0.03 | 0.08 | 0.22 | 0.05 | 0.07 | -0.09 | -0.11 | -0.29 | -0.34 | -0.37 | -0.28 | -0.24 | -0.19 | -0.25 | -0.32 | -0.29 | -0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 1.36 | 1.17 | 2.36 | 2.05 | 1.36 | 1.17 |
| 2013 | 0.19 | 1.61 | 1.40 | 0.70 | 0.38 | 1.61 | 1.40 |
| 2014 | 0.01 | -0.90 | -0.99 | -0.37 | -0.54 | -0.90 | -0.99 |
| 2015 | 0.96 | 1.55 | 1.36 | 0.26 | -0.06 | 1.55 | 1.36 |
| 2016 | 0.56 | -0.51 | -0.71 | -0.72 | -0.95 | -0.51 | -0.71 |
| 2017 | -0.22 | 0.76 | 0.54 | -0.22 | -0.45 | 0.76 | 0.54 |
| 2018 | 0.02 | 0.08 | -0.03 | -0.14 | -0.35 | 0.08 | -0.03 |
| 2019 | -1.13 | -0.48 | -0.67 | -1.03 | -1.22 | -0.48 | -0.67 |
| 2020 | 0.86 | 0.78 | 0.64 | 0.64 | 0.45 | 0.78 | 0.64 |
| 2021 | -0.68 | 1.19 | 0.99 | 1.66 | 1.39 | 1.19 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.41

- Top 1% of name-days: 48% of the gross P&L (55% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 3.16% against 2.97%).
- Against the market: long side 1.96% a year (Sharpe 0.39), short side 1.03% (Sharpe 0.16; positive = its names lagged the market); long share 65%. Raw: long 9.49%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.33% | 0.25 | 0.29 |
| mid | 39% | 1.16% | 0.26 | 0.30 |
| high | 16% | 0.49% | 0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.047% | -35.2% | 764 |
| SONO@2018-08-02 | SONO | 0.510% | 17.1% | 596 |
| DBRN@2004-01-02 | ASNA | -0.453% | -15.2% | 1241 |
| LIZ@2004-01-02 |  | 0.405% | 13.6% | 1393 |
| SKY@2004-01-02 | SKY | 0.367% | 12.3% | 745 |
| RECN@2004-01-02 | RGP | 0.363% | 12.2% | 2206 |
| LW@2016-11-10 | LW | 0.358% | 12.0% | 938 |
| LRCX@2004-01-02 | LRCX | -0.356% | -12.0% | 2396 |
| NTAP@2004-01-02 | NTAP | -0.350% | -11.8% | 2396 |
| RI@2004-01-02 | RT | 0.350% | 11.8% | 1078 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.21374 | 47.2% | -10.0916% | -34.0% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.19449 | 25.7% | 4.9966% | 16.8% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.13511 | -29.9% | -4.0433% | -13.6% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.16969 | 18.9% | 3.2016% | 10.8% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.09934 | 29.8% | 2.9646% | 10.0% |  |
| 2021-07-27 | LW@2016-11-10 | LW | -0.21632 | -13.5% | 2.9258% | 9.8% |  |
| 2014-07-18 | RECN@2004-01-02 | RECN | 0.18132 | 15.3% | 2.7767% | 9.3% |  |
| 2013-07-25 | RI@2004-01-02 | RT | -0.19045 | -13.7% | 2.6009% | 8.8% |  |
| 2015-08-25 | DAKT@2004-01-02 | DAKT | -0.12574 | -20.3% | 2.5488% | 8.6% |  |
| 2012-11-28 | GMCR@2004-01-02 | GMCR | 0.09248 | 27.3% | 2.5268% | 8.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 21% of the gross P&L (59% of the absolute contributions); top 10 names: -57%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 2.43% against 2.39%).
- Against the market: long side 3.00% a year (Sharpe 0.41), short side -0.61% (Sharpe -0.08; positive = its names lagged the market); long share 126%. Raw: long 10.36%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 2.10% | 0.29 | 0.27 |
| mid | 61% | 1.46% | 0.26 | 0.27 |
| high | -49% | -1.17% | -0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DBRN@2004-01-02 | ASNA | -0.903% | -37.8% | 1145 |
| SKY@2004-01-02 | SKY | 0.877% | 36.7% | 657 |
| IRF@2004-01-02 |  | -0.816% | -34.1% | 695 |
| BOOT@2014-10-30 | BOOT | -0.767% | -32.1% | 1223 |
| SONO@2018-08-02 | SONO | 0.700% | 29.3% | 540 |
| IMKTA@2004-01-02 | IMKTA | 0.676% | 28.3% | 1436 |
| LZB@2004-01-02 | LZB | -0.566% | -23.7% | 2168 |
| LRCX@2004-01-02 | LRCX | -0.555% | -23.2% | 2168 |
| KORS@2011-12-15 | CPRI | -0.528% | -22.1% | 1967 |
| GMCR@2004-01-02 |  | 0.526% | 22.0% | 963 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.19410 | 47.2% | -9.1644% | -38.4% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | -0.41235 | 22.1% | -9.1284% | -38.3% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42966 | 18.9% | 8.1065% | 34.0% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.19381 | -29.9% | -5.7999% | -24.3% |  |
| 2014-05-28 | DAKT@2004-01-02 | DAKT | 0.30189 | -18.5% | -5.5704% | -23.4% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.16710 | 29.8% | 4.9865% | 20.9% |  |
| 2016-03-14 | TFM@2010-11-05 | TFM | 0.19137 | 23.5% | 4.5053% | 18.9% |  |
| 2012-11-28 | GMCR@2004-01-02 | GMCR | 0.15366 | 27.3% | 4.1984% | 17.6% |  |
| 2020-04-06 | LRCX@2004-01-02 | LRCX | -0.27996 | 14.9% | -4.1837% | -17.5% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.15503 | 25.7% | 3.9827% | 16.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.03 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **61,672**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
