# r2_ps11_voltime_rev__1530_exp

Soft volume clock at 15:30: each day weighted 0.5**(volume traded since / 3 ADV-days).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.52 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.93 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.07 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 14.7% |
| cost-model cost a year | 4.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.82% / 1.33% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.64 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.80 | 0.49 |
| residual Sharpe after momentum and reversal | 0.52 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.67 |
| rank IC x 100 | 0.36 | 0.44 |
| IC t-stat | 2.07 | 2.10 |
| P&L t-stat, gross, unsmoothed | 2.18 | 1.53 |
| Sharpe, gross, best-net half-life | 0.80 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.13 |
| best-net half-life | 10 | 10 |
| style R² | 0.63 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.88 | **0.52** | -0.04 | 0.98 | 0.83 |
| unsmoothed (h0) | 0.80 | 0.32 | 0.01 | 0.86 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.07 | -0.12 | 0.07 | 0.25 | -0.26 | -0.67 | -0.06 | -0.27 | 0.14 | 0.26 | 0.16 | 0.06 | -0.03 | 0.63 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.14 | 0.80 | -4.47% | 7.37% | 58.5% |
| 2 | -0.08 | 0.88 | -0.31% | 3.61% | 28.7% |
| 5 | 0.16 | 0.85 | 0.66% | 2.48% | 19.7% |
| 10 | 0.26 | 0.80 | 1.04% | 1.85% | 14.7% |
| 20 | 0.19 | 0.60 | 0.77% | 1.38% | 11.0% |
| 40 | 0.01 | 0.32 | 0.06% | 1.05% | 8.3% |
| 60 | -0.09 | 0.17 | -0.41% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.04 | 0.03 | -0.01 | -0.14 | -0.09 | -0.04 | -0.06 | -0.11 | -0.09 | 0.04 | 0.11 | 0.07 | -0.05 | -0.13 | -0.09 | -0.03 | -0.04 | -0.05 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 2.02 | -0.16 | 1.76 | -2.57 | 2.11 | 1.15 |
| 2013 | 0.19 | 1.15 | -1.37 | 0.85 | -4.15 | 0.20 | -0.95 |
| 2014 | 0.26 | -0.24 | -1.72 | -0.30 | -3.34 | -0.71 | -1.43 |
| 2015 | 0.27 | 0.21 | -1.15 | 0.42 | -2.45 | -0.36 | -1.01 |
| 2016 | 0.53 | 0.99 | -0.47 | 1.27 | -1.43 | 1.64 | 0.87 |
| 2017 | 0.74 | 1.22 | -0.74 | 1.15 | -2.84 | 1.09 | 0.11 |
| 2018 | 0.57 | 1.75 | -0.08 | 2.20 | -1.42 | 0.43 | -0.43 |
| 2019 | -0.14 | 0.27 | -1.24 | -0.50 | -3.41 | 1.86 | 1.06 |
| 2020 | 1.09 | 1.84 | 1.43 | 1.79 | 0.94 | 1.32 | 1.08 |
| 2021 | 0.02 | 0.58 | -0.21 | 0.18 | -1.35 | 1.11 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.88

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 3.62% against 3.55%).
- Against the market: long side 1.95% a year (Sharpe 0.89), short side 1.60% (Sharpe 0.83; positive = its names lagged the market); long share 55%. Raw: long 9.80%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 1.05% | 0.71 | 0.33 |
| mid | 42% | 1.48% | 0.97 | 0.34 |
| high | 29% | 1.03% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.040% | -1.1% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.031% | -0.9% | 2014 |
| INSM@2004-01-02 | INSM | 0.029% | 0.8% | 2055 |
| CWEI@2004-01-02 |  | -0.028% | -0.8% | 1340 |
| GCO@2004-01-02 | GCO | 0.025% | 0.7% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.025% | -0.7% | 2517 |
| X@2004-01-02 | X | -0.025% | -0.7% | 2517 |
| ITG@2004-01-02 |  | -0.024% | -0.7% | 1805 |
| NX@2004-01-02 | NX | 0.024% | 0.7% | 2517 |
| STRP@2013-08-01 |  | -0.022% | -0.6% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00107 | 281.1% | -0.3005% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00130 | 134.8% | -0.1749% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1512% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00121 | 112.4% | -0.1361% | -0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00059 | 229.0% | -0.1357% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1305% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 130.4% | 0.1254% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00126 | 95.2% | -0.1205% | -0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00119 | 95.1% | -0.1136% | -0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00088 | 124.5% | 0.1098% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: 37% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 3.21% against 3.15%).
- Against the market: long side 1.30% a year (Sharpe 0.62), short side 1.85% (Sharpe 0.96; positive = its names lagged the market); long share 41%. Raw: long 9.15%, short -6.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.71% | 1.16 | 0.34 |
| mid | 32% | 1.02% | 0.65 | 0.34 |
| high | 13% | 0.42% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.047% | -1.5% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.041% | -1.3% | 2013 |
| CWEI@2004-01-02 |  | -0.034% | -1.1% | 1336 |
| GCO@2004-01-02 | GCO | 0.028% | 0.9% | 2517 |
| MBI@2004-01-02 | MBI | -0.027% | -0.9% | 2517 |
| KOP@2006-02-01 | KOP | 0.026% | 0.8% | 2496 |
| STRP@2013-08-01 |  | -0.026% | -0.8% | 564 |
| ZAGG@2009-11-10 | ZAGG | 0.026% | 0.8% | 1087 |
| NAHC@2005-04-21 | HOLI | 0.024% | 0.8% | 2390 |
| GES@2004-01-02 | GES | 0.024% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00085 | 281.1% | -0.2389% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00079 | 230.9% | -0.1813% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00126 | 134.8% | -0.1701% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00172 | 95.2% | -0.1637% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1539% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1432% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1154% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00092 | 124.5% | 0.1147% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 130.4% | 0.1122% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00071 | 151.2% | -0.1077% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.19 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **4,062**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
