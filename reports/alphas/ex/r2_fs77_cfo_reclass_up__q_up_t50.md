# r2_fs77_cfo_reclass_up__q_up_t50

Interim upward leg, threshold 0.5% of assets.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.69 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.60 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 51% / 96% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -0.84 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0036 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 1.62% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.66% / 2.69% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 52% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.63 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.61 | 0.59 |
| residual Sharpe after momentum and reversal | 0.69 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.62 |
| rank IC x 100 | -0.22 | 0.07 |
| IC t-stat | -0.84 | 0.34 |
| P&L t-stat, gross, unsmoothed | 1.79 | 1.77 |
| Sharpe, gross, best-net half-life | 0.63 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.54 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.63 | **0.69** | 0.01 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.61 | 0.62 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | -0.02 | 0.01 | -0.01 | -0.03 | 0.05 | 0.13 | 0.05 | 0.02 | 0.02 | -0.01 | -0.03 | 0.03 | -0.01 | 0.03 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.46 | 0.61 | 1.33% | 0.29% | 2.3% |
| 2 | 0.49 | 0.62 | 1.41% | 0.24% | 1.9% |
| 5 | 0.47 | 0.59 | 1.39% | 0.23% | 1.8% |
| 10 | 0.51 | 0.63 | 1.62% | 0.23% | 1.8% |
| 20 | 0.45 | 0.56 | 1.44% | 0.23% | 1.8% |
| 40 | 0.30 | 0.42 | 0.98% | 0.24% | 1.9% |
| 60 | 0.20 | 0.32 | 0.67% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.22 | -0.18 | -0.16 | -0.13 | -0.11 | -0.12 | -0.14 | -0.16 | -0.14 | -0.11 | -0.09 | -0.09 | -0.07 | -0.09 | -0.07 | -0.03 | -0.07 | -0.01 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.59 | 0.46 | 0.63 | 0.47 | 0.59 | 0.46 |
| 2013 | -0.55 | 2.19 | 2.02 | 2.51 | 2.31 | 2.19 | 2.02 |
| 2014 | -0.77 | -0.06 | -0.25 | -0.13 | -0.34 | -0.06 | -0.25 |
| 2015 | -0.48 | 1.04 | 0.90 | 0.82 | 0.65 | 1.04 | 0.90 |
| 2016 | -0.07 | 0.65 | 0.50 | 0.69 | 0.51 | 0.65 | 0.50 |
| 2017 | 1.16 | 0.59 | 0.40 | 1.21 | 0.98 | 0.59 | 0.40 |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | 1.41 | -0.37 | -0.47 | -0.36 | -0.46 | -0.37 | -0.47 |
| 2020 | -3.96 | 0.46 | 0.39 | -1.00 | -1.08 | 0.46 | 0.39 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.63

- Top 1% of name-days: -24% of the gross P&L (51% of the absolute contributions); top 10 names: 96%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.89% against 1.99%).
- Against the market: long side -0.66% a year (Sharpe -0.43), short side 2.69% (Sharpe 0.74; positive = its names lagged the market); long share -33%. Raw: long 2.16%, short -0.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.67% | 0.30 | 0.20 |
| mid | 67% | 1.33% | 0.58 | 0.20 |
| high | -1% | -0.01% | -0.01 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVN@2004-01-02 | DVN | 0.508% | 25.6% | 1442 |
| BCEI@2011-12-15 | BCEI | 0.476% | 23.9% | 795 |
| CUBI@2013-05-16 | CUBI | 0.407% | 20.4% | 543 |
| PIR@2004-01-02 | PIR | 0.389% | 19.6% | 1152 |
| MTW@2004-01-02 | MTW | 0.285% | 14.3% | 1337 |
| PHM@2004-01-02 | PHM | -0.255% | -12.8% | 1442 |
| ASF@2004-01-02 | NSP | 0.250% | 12.6% | 1442 |
| TPL@2004-01-02 | TPL | 0.199% | 10.0% | 372 |
| STT@2004-01-02 | STT | -0.179% | -9.0% | 1442 |
| CGNX@2004-01-02 | CGNX | -0.169% | -8.5% | 1442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.05812 | -37.4% | 2.1736% | 10.9% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.05596 | 38.8% | -2.1691% | -10.9% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.05698 | -31.0% | 1.7684% | 8.9% |  |
| 2020-03-19 | ASF@2004-01-02 | NSP | -0.05735 | 25.1% | -1.4388% | -7.2% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.04327 | 31.6% | -1.3660% | -6.9% |  |
| 2015-09-14 | RPTP@2009-10-27 | RPTP | -0.03617 | -37.5% | 1.3561% | 6.8% |  |
| 2020-03-24 | RUN@2015-08-05 | RUN | -0.05526 | 23.7% | -1.3111% | -6.6% |  |
| 2020-03-09 | TPL@2004-01-02 | TPL | -0.05148 | -24.9% | 1.2811% | 6.4% |  |
| 2020-03-16 | CUBI@2013-05-16 | CUBI | -0.05673 | -22.6% | 1.2810% | 6.4% |  |
| 2020-03-24 | TPL@2004-01-02 | TPL | -0.04891 | 26.1% | -1.2785% | -6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: -63% of the gross P&L (51% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.68% against 1.76%).
- Against the market: long side -0.25% a year (Sharpe -0.22), short side 2.05% (Sharpe 0.67; positive = its names lagged the market); long share -14%. Raw: long 3.53%, short -1.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.68% | 0.34 | 0.19 |
| mid | 73% | 1.29% | 0.64 | 0.19 |
| high | -12% | -0.21% | -0.15 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 | BCEI | 0.500% | 28.4% | 771 |
| PIR@2004-01-02 | PIR | 0.383% | 21.8% | 1148 |
| PHM@2004-01-02 | PHM | -0.248% | -14.1% | 1398 |
| WWE@2004-01-02 | WWE | -0.193% | -11.0% | 1398 |
| STT@2004-01-02 | STT | -0.168% | -9.6% | 1398 |
| DLLR@2005-01-28 |  | 0.166% | 9.4% | 459 |
| CGNX@2004-01-02 | CGNX | -0.165% | -9.4% | 1398 |
| RUN@2015-08-05 | RUN | -0.164% | -9.3% | 332 |
| DK@2006-05-04 | DK | 0.157% | 9.0% | 1398 |
| AAOI@2013-09-26 | AAOI | -0.156% | -8.9% | 602 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.04598 | 31.6% | -1.4513% | -8.3% |  |
| 2015-09-14 | RPTP@2009-10-27 | RPTP | -0.03655 | -37.5% | 1.3702% | 7.8% |  |
| 2016-03-02 | ADXS@2013-10-17 | ADXS | -0.04593 | 26.6% | -1.2223% | -7.0% |  |
| 2012-10-17 | APOL@2004-01-02 | APOL | -0.04534 | -22.2% | 1.0045% | 5.7% |  |
| 2015-11-03 | BCEI@2011-12-15 | BCEI | -0.03577 | 26.8% | -0.9579% | -5.5% |  |
| 2016-08-02 | ADXS@2013-10-17 | ADXS | -0.02835 | 30.8% | -0.8735% | -5.0% |  |
| 2020-02-12 | ASF@2004-01-02 | NSP | -0.04351 | -19.6% | 0.8518% | 4.9% |  |
| 2014-01-31 | DLLR@2005-01-28 | DLLR | -0.02937 | -28.9% | 0.8475% | 4.8% |  |
| 2015-12-17 | PIR@2004-01-02 | PIR | -0.04200 | -20.2% | 0.8470% | 4.8% |  |
| 2017-04-27 | SNCR@2006-06-15 | SNCR | -0.01756 | -46.0% | 0.8082% | 4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.30 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **32,762**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
