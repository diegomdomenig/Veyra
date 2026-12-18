# r2_ps11_voltime_rev__1530_pre

Today's move to 15:30 counted whole plus the close-panel volume clock of 5 ADV-days on t-1, t-2, ..., over sigma(t)*sqrt 6.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.38 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.89 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 16.8% |
| cost-model cost a year | 5.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.73% / 1.25% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.63 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.83 | 0.58 |
| residual Sharpe after momentum and reversal | 0.38 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.66 |
| rank IC x 100 | 0.28 | 0.35 |
| IC t-stat | 1.72 | 1.76 |
| P&L t-stat, gross, unsmoothed | 2.23 | 1.68 |
| Sharpe, gross, best-net half-life | 0.77 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.64 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.86 | **0.38** | -0.02 | 0.94 | 0.86 |
| unsmoothed (h0) | 0.83 | 0.28 | 0.02 | 0.87 | 0.77 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.37 | 0.07 | -0.12 | 0.07 | 0.27 | -0.24 | -0.68 | -0.04 | -0.28 | 0.14 | 0.25 | 0.15 | 0.17 | -0.01 | 0.64 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | 0.83 | -3.84% | 6.66% | 52.8% |
| 2 | -0.22 | 0.86 | -0.83% | 3.84% | 30.5% |
| 5 | 0.03 | 0.82 | 0.10% | 2.79% | 22.1% |
| 10 | 0.16 | 0.77 | 0.61% | 2.12% | 16.8% |
| 20 | 0.12 | 0.58 | 0.47% | 1.58% | 12.5% |
| 40 | -0.02 | 0.32 | -0.09% | 1.19% | 9.4% |
| 60 | -0.11 | 0.18 | -0.49% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.02 | -0.01 | -0.06 | -0.16 | -0.12 | -0.09 | -0.06 | -0.04 | -0.01 | 0.06 | 0.07 | 0.00 | -0.08 | -0.14 | -0.08 | -0.03 | -0.04 | -0.06 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.56 | -0.84 | 1.63 | -2.59 | 1.91 | 0.80 |
| 2013 | 0.33 | 1.77 | -1.05 | 1.54 | -3.26 | 0.49 | -0.84 |
| 2014 | 0.07 | -0.15 | -1.81 | -0.23 | -3.28 | -0.53 | -1.35 |
| 2015 | 0.18 | 0.26 | -1.20 | 0.71 | -2.03 | -0.54 | -1.26 |
| 2016 | 0.08 | 0.34 | -1.25 | 0.45 | -2.14 | 1.41 | 0.53 |
| 2017 | 0.58 | 1.21 | -0.91 | 0.92 | -2.77 | 1.22 | 0.10 |
| 2018 | 0.55 | 1.75 | -0.24 | 1.94 | -1.45 | 0.52 | -0.49 |
| 2019 | -0.26 | 0.30 | -1.34 | -0.56 | -3.35 | 2.02 | 1.08 |
| 2020 | 1.04 | 1.79 | 1.33 | 1.95 | 1.14 | 1.23 | 0.95 |
| 2021 | 0.09 | 0.68 | -0.19 | 0.39 | -1.08 | 1.03 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.86

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.27% against 3.26%).
- Against the market: long side 1.84% a year (Sharpe 0.87), short side 1.42% (Sharpe 0.80; positive = its names lagged the market); long share 56%. Raw: long 9.71%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.75% | 0.55 | 0.33 |
| mid | 43% | 1.41% | 0.95 | 0.34 |
| high | 33% | 1.09% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.034% | -1.0% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.032% | -1.0% | 2014 |
| UNFI@2004-01-02 | UNFI | -0.030% | -0.9% | 2517 |
| X@2004-01-02 | X | -0.028% | -0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.028% | 0.8% | 2055 |
| NX@2008-04-24 | NX | 0.027% | 0.8% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.026% | 0.8% | 1742 |
| SUPN@2012-05-01 | SUPN | 0.026% | 0.8% | 1638 |
| GCO@2004-01-02 | GCO | 0.024% | 0.7% | 2517 |
| CRC@2014-12-01 | CRC | 0.024% | 0.7% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00095 | 281.1% | -0.2665% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00106 | 171.6% | 0.1816% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00128 | 134.8% | -0.1728% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1383% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00122 | 95.1% | -0.1158% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00091 | 124.5% | 0.1128% | 0.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00074 | 151.2% | -0.1122% | -0.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00117 | 95.2% | -0.1115% | -0.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00097 | 109.7% | 0.1065% | 0.3% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00135 | 78.6% | -0.1064% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 3.07% against 3.06%).
- Against the market: long side 1.51% a year (Sharpe 0.75), short side 1.56% (Sharpe 0.88; positive = its names lagged the market); long share 49%. Raw: long 9.39%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.34% | 0.98 | 0.33 |
| mid | 34% | 1.05% | 0.70 | 0.34 |
| high | 22% | 0.67% | 0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.047% | -1.5% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.045% | -1.5% | 2012 |
| CWEI@2004-01-02 |  | -0.034% | -1.1% | 1336 |
| GCO@2004-01-02 | GCO | 0.033% | 1.1% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.028% | 0.9% | 2390 |
| NX@2008-04-24 | NX | 0.026% | 0.9% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.026% | 0.8% | 2517 |
| STRP@2013-08-01 |  | -0.026% | -0.8% | 564 |
| KOP@2006-02-01 | KOP | 0.025% | 0.8% | 2501 |
| BLUE@2013-06-19 | BLUE | -0.025% | -0.8% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00069 | 281.1% | -0.1938% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00130 | 134.8% | -0.1749% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00156 | 95.2% | -0.1486% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1397% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1393% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00044 | 295.4% | 0.1308% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00087 | 151.2% | -0.1308% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1279% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00096 | 124.5% | 0.1190% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00054 | 193.5% | 0.1045% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.20 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **7,926**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
