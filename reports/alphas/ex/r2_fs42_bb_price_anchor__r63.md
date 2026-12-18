# r2_fs42_bb_price_anchor__r63

The main score residualised each session on the 63-session return through t-1 among anchor names (is it reversal?).

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.17 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 137% / 13% / 85% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.62 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0024 / -1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / -1.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | 0.21 |
| residual Sharpe after momentum and reversal | 0.33 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.19 |
| rank IC x 100 | -0.07 | -0.06 |
| IC t-stat | -1.62 | -1.26 |
| P&L t-stat, gross, unsmoothed | 0.62 | 0.66 |
| Sharpe, gross, best-net half-life | 0.04 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.23 |
| best-net half-life | 5 | 5 |
| style R² | 0.13 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **0.33** | -0.20 | 0.01 | 0.12 |
| unsmoothed (h0) | 0.19 | 0.33 | -0.20 | 0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.08 | -0.03 | -0.03 | -0.00 | 0.01 | -0.34 | -0.01 | -0.08 | -0.08 | 0.15 | 0.13 | 0.07 | 0.07 | -0.10 | 0.13 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.19 | -1.89% | 2.15% | 17.1% |
| 2 | -0.39 | 0.11 | -1.01% | 1.05% | 8.3% |
| 5 | -0.35 | 0.04 | -0.90% | 0.75% | 6.0% |
| 10 | -0.39 | -0.05 | -0.98% | 0.59% | 4.7% |
| 20 | -0.43 | -0.13 | -1.05% | 0.47% | 3.8% |
| 40 | -0.46 | -0.18 | -1.04% | 0.39% | 3.1% |
| 60 | -0.47 | -0.20 | -1.04% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.06 | -0.08 | -0.11 | -0.11 | -0.12 | -0.12 | -0.16 | -0.11 | -0.12 | -0.08 | -0.09 | -0.11 | -0.10 | -0.08 | -0.09 | -0.10 | -0.08 | -0.08 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 0.51 | -0.57 | 0.51 | -0.57 | 0.08 | -0.36 |
| 2013 | -0.22 | -1.65 | -2.87 | -1.65 | -2.87 | -2.59 | -3.10 |
| 2014 | 0.07 | 0.25 | -0.98 | 0.25 | -0.98 | -0.37 | -0.90 |
| 2015 | -0.04 | -0.01 | -0.99 | -0.01 | -0.99 | -0.38 | -0.79 |
| 2016 | -0.10 | -0.61 | -1.69 | -0.61 | -1.69 | -0.64 | -1.10 |
| 2017 | -0.03 | 0.42 | -0.57 | 0.42 | -0.57 | 0.55 | 0.13 |
| 2018 | -0.10 | 0.04 | -0.86 | 0.04 | -0.86 | -0.62 | -0.99 |
| 2019 | -0.02 | 1.25 | 0.24 | 1.25 | 0.24 | 1.42 | 1.02 |
| 2020 | 0.07 | 0.28 | -0.31 | 0.28 | -0.31 | 0.72 | 0.44 |
| 2021 | -0.08 | 0.84 | 0.02 | 0.84 | 0.02 | 0.92 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: 137% of the gross P&L (13% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.45% against 0.51%).
- Against the market: long side 1.33% a year (Sharpe 0.52), short side -0.84% (Sharpe -0.33; positive = its names lagged the market); long share 268%. Raw: long 9.22%, short -8.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.14% | -0.10 | 0.22 |
| mid | 127% | 0.65% | 0.39 | 0.32 |
| high | 1% | 0.00% | 0.00 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRTS@2009-01-02 | VRTS | -0.152% | -29.9% | 1526 |
| QCOM@2004-01-02 | QCOM | 0.130% | 25.5% | 1493 |
| KLIC@2004-01-02 | KLIC | -0.129% | -25.3% | 1248 |
| CFR@2004-01-02 | CFR | 0.120% | 23.5% | 1405 |
| AEIS@2004-01-02 | AEIS | 0.118% | 23.2% | 466 |
| KMRT@2004-01-02 | SHLD | 0.116% | 22.8% | 104 |
| QLYS@2012-09-28 | QLYS | 0.113% | 22.3% | 461 |
| MYGN@2004-01-02 | MYGN | 0.111% | 21.8% | 1018 |
| STMP@2004-01-02 | STMP | 0.108% | 21.3% | 532 |
| MRC@2012-04-12 | MRC | -0.101% | -20.0% | 408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01101 | -51.4% | -0.5657% | -11.1% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00944 | 59.8% | 0.5643% | 11.1% |  |
| 2020-03-24 | DXC@2017-04-03 | DXC | -0.01371 | 40.2% | -0.5514% | -10.9% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.01037 | -48.9% | 0.5076% | 10.0% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.00975 | 51.9% | 0.5059% | 10.0% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | -0.01478 | 33.9% | -0.5018% | -9.9% |  |
| 2013-08-15 | VLTR@2004-07-29 | VLTR | 0.00888 | 54.8% | 0.4867% | 9.6% |  |
| 2020-10-12 | DDS@2004-01-02 | DDS | 0.01611 | 27.0% | 0.4354% | 8.6% |  |
| 2018-12-10 | TSRA@2004-01-02 | XPER | 0.00983 | 43.7% | 0.4301% | 8.5% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | -0.00846 | 50.4% | -0.4270% | -8.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.03 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **20,582**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
