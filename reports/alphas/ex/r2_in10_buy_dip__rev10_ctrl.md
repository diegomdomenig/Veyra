# r2_in10_buy_dip__rev10_ctrl

IN10 control: minus Z(t - 10, t - 1), the industry-adjusted log return over the 10 sessions through t - 1 / (sigma63 sqrt 10), on every name (reversal over the fall window).

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.40 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.77 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 12% / -5% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.09 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 12.2% |
| cost-model cost a year | 3.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / 1.12% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.41 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.60 | 0.40 |
| residual Sharpe after momentum and reversal | 0.40 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.45 |
| rank IC x 100 | -0.01 | -0.02 |
| IC t-stat | -0.09 | -0.08 |
| P&L t-stat, gross, unsmoothed | 1.57 | 1.15 |
| Sharpe, gross, best-net half-life | 0.66 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.50 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.70 | **0.40** | -0.18 | 0.59 | 0.47 |
| unsmoothed (h0) | 0.60 | -0.10 | -0.06 | 0.85 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.36 | 0.01 | -0.12 | 0.06 | 0.26 | -0.34 | -0.47 | -0.08 | -0.31 | 0.19 | 0.29 | 0.20 | 0.21 | -0.06 | 0.50 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.60 | -3.19% | 5.14% | 40.8% |
| 2 | -0.20 | 0.65 | -0.68% | 2.66% | 21.1% |
| 5 | 0.05 | 0.70 | 0.18% | 1.98% | 15.7% |
| 10 | 0.16 | 0.66 | 0.57% | 1.54% | 12.2% |
| 20 | 0.08 | 0.46 | 0.33% | 1.18% | 9.4% |
| 40 | -0.08 | 0.20 | -0.33% | 0.91% | 7.2% |
| 60 | -0.18 | 0.05 | -0.81% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.03 | 0.03 | 0.01 | -0.01 | -0.01 | 0.01 | 0.03 | 0.05 | 0.10 | 0.11 | -0.03 | -0.08 | -0.10 | -0.04 | -0.00 | -0.06 | -0.06 | -0.06 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 1.64 | 0.50 | 1.17 | -2.12 | 2.01 | 1.21 |
| 2013 | -0.12 | -0.52 | -1.82 | 0.16 | -3.55 | -0.58 | -1.51 |
| 2014 | -0.25 | -0.50 | -1.36 | -0.92 | -3.15 | -0.75 | -1.37 |
| 2015 | -0.50 | -0.69 | -1.45 | -0.68 | -2.71 | -0.86 | -1.40 |
| 2016 | 0.09 | 1.81 | 0.94 | 0.35 | -1.92 | 1.90 | 1.24 |
| 2017 | 0.46 | 1.00 | -0.09 | 1.13 | -1.63 | 0.82 | 0.02 |
| 2018 | 0.15 | 0.16 | -0.87 | 1.64 | -1.20 | -0.08 | -0.80 |
| 2019 | -0.19 | 1.75 | 0.84 | -0.10 | -2.49 | 1.96 | 1.29 |
| 2020 | 0.37 | 1.12 | 0.82 | 1.72 | 1.07 | 1.00 | 0.75 |
| 2021 | -0.02 | 1.26 | 0.70 | 0.62 | -0.63 | 1.33 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.70

- Top 1% of name-days: 81% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 2.59% against 2.42%).
- Against the market: long side 1.20% a year (Sharpe 0.65), short side 1.23% (Sharpe 0.72; positive = its names lagged the market); long share 49%. Raw: long 9.06%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.47% | 0.40 | 0.33 |
| mid | 42% | 1.01% | 0.75 | 0.34 |
| high | 39% | 0.94% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.037% | -1.5% | 2014 |
| INSM@2004-01-02 | INSM | 0.031% | 1.3% | 2055 |
| AMC@2013-12-18 | AMC | -0.030% | -1.2% | 1491 |
| BOOT@2014-10-30 | BOOT | -0.029% | -1.2% | 1471 |
| SDRL@2010-04-15 | SDRL | -0.029% | -1.2% | 1151 |
| INGN@2014-02-14 | INGN | -0.027% | -1.1% | 1616 |
| OSTK@2004-01-02 | OSTK | -0.027% | -1.1% | 2181 |
| TGI@2004-01-02 | TGI | 0.026% | 1.1% | 2517 |
| VECO@2004-01-02 | VECO | 0.024% | 1.0% | 2517 |
| WLT@2004-01-02 | WLT | -0.024% | -1.0% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00130 | 281.1% | -0.3643% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00142 | 193.5% | -0.2742% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1759% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00126 | 130.4% | 0.1640% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00093 | 168.1% | -0.1567% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00164 | 95.2% | -0.1562% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00208 | 74.6% | 0.1552% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00109 | 134.8% | -0.1471% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00050 | 295.4% | -0.1463% | -0.6% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00134 | 108.3% | -0.1453% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 73% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.31% against 2.20%).
- Against the market: long side 1.05% a year (Sharpe 0.55), short side 1.16% (Sharpe 0.64; positive = its names lagged the market); long share 48%. Raw: long 8.91%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.39% | 0.31 | 0.33 |
| mid | 47% | 1.03% | 0.72 | 0.34 |
| high | 35% | 0.78% | 0.50 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.032% | -1.5% | 2285 |
| ITCI@2014-01-31 | ITCI | -0.032% | -1.4% | 1595 |
| INSM@2004-01-02 | INSM | 0.030% | 1.4% | 2055 |
| EROS@2013-11-13 | EROS | -0.025% | -1.2% | 963 |
| PCR@2004-01-02 | TPC | 0.024% | 1.1% | 2517 |
| VECO@2004-01-02 | VECO | 0.023% | 1.1% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.023% | -1.0% | 901 |
| ITG@2004-01-02 |  | -0.022% | -1.0% | 1822 |
| ARNA@2004-01-02 | ARNA | 0.022% | 1.0% | 1614 |
| SIG@2004-11-16 | SIG | 0.022% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2321% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00115 | 193.5% | -0.2224% | -1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00094 | 172.2% | 0.1617% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00089 | 171.6% | 0.1533% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00101 | 145.0% | 0.1470% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00105 | 134.8% | -0.1412% | -0.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00146 | 87.0% | 0.1274% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00102 | 108.0% | -0.1102% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 130.4% | 0.1014% | 0.5% |  |
| 2021-03-08 | GME@2004-01-02 | GME | -0.00246 | 41.2% | -0.1014% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.01 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **40,602**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
