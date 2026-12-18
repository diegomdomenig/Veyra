# r2_fl73_surprisal_warning_score__brd4p

FL73 breadth bucket: -1 for a firm with 4 or more distinct warning kinds (the full set of the main) with an event known on rows t-251 .. t; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.16 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.03 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 52% / 11% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -1.24 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0253 / -3.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.09 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.99 |
| Sharpe, net, traded one session later | 0.99 |
| Sharpe, net of the cost model ($100M) | 0.67 |
| annual return, net of 5 bps | 5.27% |
| daily turnover | 3.9% |
| cost-model cost a year | 2.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 5.69% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.85 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.03 | 0.77 |
| residual Sharpe after momentum and reversal | 1.16 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.77 |
| rank IC x 100 | -0.25 | -0.01 |
| IC t-stat | -1.24 | -0.08 |
| P&L t-stat, gross, unsmoothed | 3.09 | 2.39 |
| Sharpe, gross, best-net half-life | 1.13 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.99 | 0.76 |
| best-net half-life | 5 | 5 |
| style R² | 0.06 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.13 | **1.16** | 0.14 | -0.11 | 0.02 |
| unsmoothed (h0) | 1.03 | 1.06 | 0.14 | -0.11 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | -0.10 | 0.07 | -0.03 | -0.07 | 0.08 | 0.13 | 0.04 | 0.10 | -0.07 | -0.07 | -0.09 | -0.06 | 0.04 | 0.06 | 1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.86 | 1.03 | 4.65% | 0.70% | 5.5% |
| 2 | 0.96 | 1.10 | 5.17% | 0.55% | 4.3% |
| 5 | 0.99 | 1.13 | 5.27% | 0.49% | 3.9% |
| 10 | 0.94 | 1.08 | 4.90% | 0.45% | 3.6% |
| 20 | 0.83 | 0.96 | 4.12% | 0.41% | 3.2% |
| 40 | 0.68 | 0.81 | 3.10% | 0.37% | 3.0% |
| 60 | 0.57 | 0.71 | 2.42% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.28 | -0.23 | -0.22 | -0.22 | -0.19 | -0.20 | -0.23 | -0.21 | -0.19 | -0.19 | -0.15 | -0.15 | -0.14 | -0.16 | -0.18 | -0.19 | -0.17 | -0.14 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.69 | -1.09 | -1.29 | -1.21 | -1.48 | -1.09 | -1.29 |
| 2013 | -0.25 | 2.85 | 2.65 | 2.64 | 2.39 | 2.85 | 2.65 |
| 2014 | -0.91 | 1.82 | 1.66 | 1.95 | 1.76 | 1.82 | 1.66 |
| 2015 | 0.40 | 0.91 | 0.73 | 0.91 | 0.70 | 0.91 | 0.73 |
| 2016 | -0.17 | 0.21 | 0.04 | 0.20 | -0.01 | 0.21 | 0.04 |
| 2017 | -0.17 | 1.21 | 1.04 | 0.95 | 0.74 | 1.21 | 1.04 |
| 2018 | 0.45 | 2.12 | 1.98 | 2.20 | 2.02 | 2.12 | 1.98 |
| 2019 | -0.03 | 0.16 | 0.02 | 0.09 | -0.10 | 0.16 | 0.02 |
| 2020 | 0.55 | 1.54 | 1.44 | 1.16 | 1.05 | 1.54 | 1.44 |
| 2021 | -0.66 | 1.55 | 1.44 | 1.48 | 1.34 | 1.55 | 1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.13

- Top 1% of name-days: 11% of the gross P&L (52% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 5.30% against 6.01%).
- Against the market: long side 0.25% a year (Sharpe 0.11), short side 5.69% (Sharpe 0.99; positive = its names lagged the market); long share 4%. Raw: long 8.12%, short -2.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 2.02% | 0.41 | 0.38 |
| mid | 32% | 1.93% | 0.55 | 0.32 |
| high | 34% | 2.05% | 0.62 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PUMP@2017-03-17 | PUMP | 0.675% | 11.2% | 525 |
| GVA@2004-01-02 | GVA | -0.574% | -9.6% | 2517 |
| FLR@2004-01-02 | FLR | -0.498% | -8.3% | 2517 |
| XON@2013-08-08 |  | 0.492% | 8.2% | 1343 |
| CRON@2018-02-27 | CRON | -0.454% | -7.6% | 695 |
| SOLR@2008-07-24 |  | 0.373% | 6.2% | 506 |
| CIR@2004-01-02 | CIR | -0.366% | -6.1% | 2454 |
| DOW@2004-01-02 | DD | 0.332% | 5.5% | 2517 |
| GPAC@2015-10-29 | PRPL | 0.330% | 5.5% | 442 |
| GME@2004-01-02 | GME | 0.328% | 5.5% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.06772 | 39.7% | -2.6910% | -4.5% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.06099 | -41.8% | 2.5473% | 4.2% |  |
| 2020-03-16 | PUMP@2017-03-17 | PUMP | -0.07003 | -33.5% | 2.3467% | 3.9% |  |
| 2020-03-18 | CIR@2004-01-02 | CIR | -0.07164 | -32.2% | 2.3053% | 3.8% |  |
| 2020-03-18 | ARC@2004-02-12 | HTH | -0.07385 | -26.5% | 1.9587% | 3.3% |  |
| 2020-03-18 | NANO@2004-01-02 | ONTO | -0.07269 | -26.5% | 1.9269% | 3.2% |  |
| 2020-06-01 | CIR@2004-01-02 | CIR | -0.06279 | 30.2% | -1.8938% | -3.2% |  |
| 2020-03-16 | CIR@2004-01-02 | CIR | -0.07561 | -24.2% | 1.8283% | 3.0% |  |
| 2020-03-18 | PUMP@2017-03-17 | PUMP | -0.06784 | -24.9% | 1.6875% | 2.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01753 | -92.8% | 1.6260% | 2.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 5% of the gross P&L (52% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 4.90% against 5.60%).
- Against the market: long side -0.06% a year (Sharpe -0.03), short side 5.54% (Sharpe 0.93; positive = its names lagged the market); long share -1%. Raw: long 7.81%, short -2.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 2.13% | 0.42 | 0.38 |
| mid | 30% | 1.66% | 0.46 | 0.32 |
| high | 32% | 1.80% | 0.53 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PUMP@2017-03-17 | PUMP | 0.920% | 16.4% | 525 |
| GVA@2004-01-02 | GVA | -0.629% | -11.2% | 2517 |
| FLR@2004-01-02 | FLR | -0.547% | -9.8% | 2517 |
| CIR@2004-01-02 | CIR | -0.459% | -8.2% | 2454 |
| XON@2013-08-08 |  | 0.439% | 7.8% | 1343 |
| CRON@2018-02-27 | CRON | -0.395% | -7.0% | 695 |
| SOLR@2008-07-24 |  | 0.391% | 7.0% | 506 |
| BE@2018-07-25 | BE | -0.348% | -6.2% | 547 |
| MWK@2019-06-12 | ATER | 0.336% | 6.0% | 169 |
| CWH@2016-10-07 | CWH | 0.336% | 6.0% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.07879 | -41.8% | 3.2906% | 5.9% |  |
| 2020-03-16 | PUMP@2017-03-17 | PUMP | -0.08003 | -33.5% | 2.6817% | 4.8% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.06589 | 39.7% | -2.6182% | -4.7% |  |
| 2020-03-18 | CIR@2004-01-02 | CIR | -0.06499 | -32.2% | 2.0915% | 3.7% |  |
| 2020-06-01 | CIR@2004-01-02 | CIR | -0.06522 | 30.2% | -1.9671% | -3.5% |  |
| 2020-03-16 | CIR@2004-01-02 | CIR | -0.07941 | -24.2% | 1.9202% | 3.4% |  |
| 2020-03-18 | ARC@2004-02-12 | HTH | -0.06687 | -26.5% | 1.7735% | 3.2% |  |
| 2020-03-18 | NANO@2004-01-02 | ONTO | -0.06597 | -26.5% | 1.7488% | 3.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01797 | -92.8% | 1.6667% | 3.0% | yes |
| 2020-03-18 | PUMP@2017-03-17 | PUMP | -0.06563 | -24.9% | 1.6325% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.22 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **64,360**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
