# r2_ps11_voltime_rev__1530_pre

Today's move to 15:30 counted whole plus the close-panel volume clock of 5 ADV-days on t-1, t-2, ..., over sigma(t)*sqrt 6.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.41 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.87 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 16.8% |
| cost-model cost a year | 5.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.71% / 1.22% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.63 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.82 | 0.58 |
| residual Sharpe after momentum and reversal | 0.41 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.65 |
| rank IC x 100 | 0.29 | 0.37 |
| IC t-stat | 1.79 | 1.85 |
| P&L t-stat, gross, unsmoothed | 2.23 | 1.70 |
| Sharpe, gross, best-net half-life | 0.75 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.64 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.84 | **0.41** | -0.02 | 0.94 | 0.87 |
| unsmoothed (h0) | 0.82 | 0.32 | 0.02 | 0.87 | 0.77 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.08 | -0.12 | 0.07 | 0.25 | -0.24 | -0.69 | -0.06 | -0.26 | 0.12 | 0.25 | 0.15 | 0.05 | -0.02 | 0.64 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | 0.82 | -3.84% | 6.66% | 52.8% |
| 2 | -0.23 | 0.84 | -0.89% | 3.84% | 30.5% |
| 5 | 0.01 | 0.80 | 0.04% | 2.79% | 22.1% |
| 10 | 0.14 | 0.75 | 0.56% | 2.12% | 16.8% |
| 20 | 0.11 | 0.57 | 0.44% | 1.58% | 12.6% |
| 40 | -0.02 | 0.32 | -0.10% | 1.19% | 9.4% |
| 60 | -0.12 | 0.17 | -0.52% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.03 | -0.02 | -0.07 | -0.16 | -0.13 | -0.10 | -0.06 | -0.06 | -0.02 | 0.05 | 0.07 | 0.00 | -0.08 | -0.14 | -0.09 | -0.04 | -0.05 | -0.07 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.52 | -0.88 | 1.74 | -2.46 | 1.73 | 0.62 |
| 2013 | 0.38 | 1.70 | -1.13 | 1.59 | -3.22 | 0.49 | -0.85 |
| 2014 | 0.11 | -0.19 | -1.83 | -0.21 | -3.24 | -0.61 | -1.42 |
| 2015 | 0.19 | 0.27 | -1.21 | 0.70 | -2.05 | -0.45 | -1.18 |
| 2016 | 0.13 | 0.38 | -1.21 | 0.50 | -2.11 | 1.39 | 0.51 |
| 2017 | 0.59 | 1.16 | -0.96 | 0.87 | -2.84 | 1.18 | 0.06 |
| 2018 | 0.53 | 1.73 | -0.26 | 1.87 | -1.53 | 0.48 | -0.52 |
| 2019 | -0.26 | 0.26 | -1.38 | -0.55 | -3.36 | 1.93 | 1.00 |
| 2020 | 1.02 | 1.76 | 1.30 | 1.92 | 1.12 | 1.21 | 0.94 |
| 2021 | 0.10 | 0.66 | -0.20 | 0.38 | -1.09 | 1.08 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.84

- Top 1% of name-days: 71% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 3.22% against 3.20%).
- Against the market: long side 1.80% a year (Sharpe 0.85), short side 1.40% (Sharpe 0.78; positive = its names lagged the market); long share 56%. Raw: long 9.65%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.77% | 0.54 | 0.33 |
| mid | 43% | 1.39% | 0.95 | 0.34 |
| high | 32% | 1.04% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.034% | -1.1% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.032% | -1.0% | 2014 |
| UNFI@2004-01-02 | UNFI | -0.030% | -0.9% | 2517 |
| X@2004-01-02 | X | -0.027% | -0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.027% | 0.9% | 2055 |
| NX@2004-01-02 | NX | 0.026% | 0.8% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.026% | 0.8% | 1742 |
| SUPN@2012-05-01 | SUPN | 0.025% | 0.8% | 1638 |
| CENX@2004-01-02 | CENX | 0.025% | 0.8% | 2078 |
| GCO@2004-01-02 | GCO | 0.024% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00094 | 281.1% | -0.2637% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00106 | 171.6% | 0.1819% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00130 | 134.8% | -0.1750% | -0.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00075 | 229.0% | -0.1723% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1358% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00120 | 95.1% | -0.1140% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00119 | 95.2% | -0.1136% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00089 | 124.5% | 0.1107% | 0.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00098 | 109.7% | 0.1070% | 0.3% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00132 | 78.6% | -0.1039% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 3.08% against 3.07%).
- Against the market: long side 1.48% a year (Sharpe 0.74), short side 1.59% (Sharpe 0.89; positive = its names lagged the market); long share 48%. Raw: long 9.34%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.39% | 0.99 | 0.33 |
| mid | 34% | 1.05% | 0.71 | 0.34 |
| high | 21% | 0.63% | 0.44 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.046% | -1.5% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.044% | -1.4% | 2012 |
| CWEI@2004-01-02 |  | -0.034% | -1.1% | 1336 |
| GCO@2004-01-02 | GCO | 0.033% | 1.1% | 2517 |
| NAHC@2005-04-21 | HOLI | 0.028% | 0.9% | 2390 |
| NX@2004-01-02 | NX | 0.026% | 0.9% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.026% | 0.8% | 2517 |
| BLUE@2013-06-19 | BLUE | -0.025% | -0.8% | 1868 |
| KOP@2006-02-01 | KOP | 0.025% | 0.8% | 2496 |
| CENX@2004-01-02 | CENX | 0.024% | 0.8% | 2078 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00068 | 281.1% | -0.1925% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00130 | 134.8% | -0.1750% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00156 | 95.2% | -0.1481% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00082 | 171.6% | 0.1400% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1380% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00044 | 295.4% | 0.1287% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1277% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1170% | 0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00048 | 229.0% | -0.1110% | -0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00072 | 151.2% | -0.1083% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.19 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **4,426**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
