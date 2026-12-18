# r2_ps11_voltime_rev__1530_m10

__1530 with m = 10 ADV-days.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.27 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 12.7% |
| cost-model cost a year | 3.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 1.12% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.53 |
| residual Sharpe after momentum and reversal | 0.22 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.55 |
| rank IC x 100 | 0.20 | 0.22 |
| IC t-stat | 1.27 | 1.12 |
| P&L t-stat, gross, unsmoothed | 2.08 | 1.50 |
| Sharpe, gross, best-net half-life | 0.73 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.09 |
| best-net half-life | 10 | 10 |
| style R² | 0.57 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.22** | -0.01 | 0.87 | 0.76 |
| unsmoothed (h0) | 0.78 | 0.22 | -0.01 | 0.87 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.06 | -0.13 | 0.07 | 0.28 | -0.27 | -0.59 | -0.06 | -0.29 | 0.16 | 0.27 | 0.17 | 0.18 | -0.02 | 0.57 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 0.78 | -2.38% | 5.06% | 40.2% |
| 2 | -0.06 | 0.78 | -0.20% | 2.79% | 22.1% |
| 5 | 0.13 | 0.77 | 0.48% | 2.07% | 16.4% |
| 10 | 0.23 | 0.73 | 0.83% | 1.60% | 12.7% |
| 20 | 0.14 | 0.53 | 0.55% | 1.23% | 9.7% |
| 40 | -0.03 | 0.26 | -0.12% | 0.94% | 7.5% |
| 60 | -0.13 | 0.12 | -0.56% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.00 | 0.02 | -0.01 | -0.05 | -0.05 | -0.02 | -0.02 | -0.03 | -0.01 | 0.04 | 0.04 | -0.00 | -0.08 | -0.13 | -0.09 | -0.03 | -0.05 | -0.05 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 1.20 | -2.00 | 1.20 | -2.00 | 2.07 | 1.20 |
| 2013 | 0.15 | 1.29 | -2.43 | 1.29 | -2.43 | -0.08 | -1.11 |
| 2014 | -0.00 | -0.50 | -2.68 | -0.50 | -2.68 | -0.73 | -1.38 |
| 2015 | -0.06 | 0.13 | -1.87 | 0.13 | -1.87 | -0.68 | -1.26 |
| 2016 | 0.26 | 0.69 | -1.42 | 0.69 | -1.42 | 1.84 | 1.15 |
| 2017 | 0.72 | 1.22 | -1.74 | 1.22 | -1.74 | 1.01 | 0.13 |
| 2018 | 0.48 | 2.26 | -0.48 | 2.26 | -0.48 | 0.29 | -0.49 |
| 2019 | 0.03 | 0.28 | -1.88 | 0.28 | -1.88 | 2.12 | 1.41 |
| 2020 | 0.62 | 1.71 | 1.09 | 1.71 | 1.09 | 1.02 | 0.79 |
| 2021 | -0.03 | 0.41 | -0.77 | 0.41 | -0.77 | 1.24 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.97% against 2.93%).
- Against the market: long side 1.42% a year (Sharpe 0.70), short side 1.51% (Sharpe 0.84; positive = its names lagged the market); long share 48%. Raw: long 9.30%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.91% | 0.68 | 0.33 |
| mid | 41% | 1.21% | 0.80 | 0.34 |
| high | 28% | 0.81% | 0.55 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.027% | -0.9% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.027% | -0.9% | 2013 |
| KOP@2006-02-01 | KOP | 0.027% | 0.9% | 2501 |
| GME@2004-01-02 | GME | -0.027% | -0.9% | 2285 |
| PLCE@2004-01-02 | PLCE | -0.027% | -0.9% | 2517 |
| CWEI@2004-01-02 |  | -0.025% | -0.8% | 1336 |
| AAVL@2014-07-31 | ADVM | 0.024% | 0.8% | 650 |
| GES@2004-01-02 | GES | 0.024% | 0.8% | 2517 |
| STRP@2013-08-01 |  | -0.024% | -0.8% | 564 |
| X@2004-01-02 | X | -0.023% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00064 | 281.1% | -0.1808% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1403% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00076 | 168.1% | -0.1279% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00073 | 171.6% | 0.1258% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00092 | 124.5% | 0.1148% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00107 | 99.8% | 0.1067% | 0.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00117 | 87.7% | -0.1028% | -0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00079 | 130.0% | -0.1023% | -0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00105 | 95.1% | -0.0999% | -0.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00058 | 170.8% | 0.0996% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.16 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **7,604**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
