# r2_ps11_voltime_rev__1530_m10

__1530 with m = 10 ADV-days.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 12.7% |
| cost-model cost a year | 3.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / 1.09% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.52 |
| residual Sharpe after momentum and reversal | 0.25 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.55 |
| rank IC x 100 | 0.21 | 0.23 |
| IC t-stat | 1.31 | 1.16 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.49 |
| Sharpe, gross, best-net half-life | 0.72 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.08 |
| best-net half-life | 10 | 10 |
| style R² | 0.56 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.25** | -0.01 | 0.88 | 0.76 |
| unsmoothed (h0) | 0.77 | 0.25 | -0.01 | 0.88 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.07 | -0.13 | 0.06 | 0.26 | -0.28 | -0.60 | -0.07 | -0.27 | 0.15 | 0.27 | 0.16 | 0.07 | -0.04 | 0.56 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 0.77 | -2.40% | 5.06% | 40.2% |
| 2 | -0.07 | 0.76 | -0.24% | 2.79% | 22.1% |
| 5 | 0.12 | 0.75 | 0.44% | 2.07% | 16.4% |
| 10 | 0.22 | 0.72 | 0.80% | 1.61% | 12.7% |
| 20 | 0.14 | 0.52 | 0.53% | 1.23% | 9.7% |
| 40 | -0.03 | 0.26 | -0.12% | 0.94% | 7.5% |
| 60 | -0.13 | 0.11 | -0.58% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.00 | 0.01 | -0.02 | -0.06 | -0.05 | -0.02 | -0.03 | -0.04 | -0.02 | 0.03 | 0.03 | -0.01 | -0.08 | -0.14 | -0.09 | -0.03 | -0.06 | -0.05 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 1.23 | -1.97 | 1.23 | -1.97 | 1.92 | 1.06 |
| 2013 | 0.18 | 1.24 | -2.51 | 1.24 | -2.51 | -0.14 | -1.17 |
| 2014 | 0.01 | -0.48 | -2.65 | -0.48 | -2.65 | -0.79 | -1.44 |
| 2015 | -0.05 | 0.12 | -1.90 | 0.12 | -1.90 | -0.57 | -1.16 |
| 2016 | 0.31 | 0.74 | -1.38 | 0.74 | -1.38 | 1.80 | 1.11 |
| 2017 | 0.72 | 1.14 | -1.82 | 1.14 | -1.82 | 0.99 | 0.10 |
| 2018 | 0.48 | 2.29 | -0.45 | 2.29 | -0.45 | 0.28 | -0.49 |
| 2019 | 0.02 | 0.27 | -1.89 | 0.27 | -1.89 | 2.04 | 1.33 |
| 2020 | 0.61 | 1.67 | 1.06 | 1.67 | 1.06 | 1.00 | 0.77 |
| 2021 | -0.03 | 0.39 | -0.78 | 0.39 | -0.78 | 1.32 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 57% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.95% against 2.91%).
- Against the market: long side 1.39% a year (Sharpe 0.69), short side 1.52% (Sharpe 0.83; positive = its names lagged the market); long share 48%. Raw: long 9.25%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.96% | 0.69 | 0.33 |
| mid | 41% | 1.19% | 0.80 | 0.34 |
| high | 26% | 0.76% | 0.52 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.027% | -0.9% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.026% | -0.9% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.026% | -0.9% | 2013 |
| KOP@2006-02-01 | KOP | 0.026% | 0.9% | 2496 |
| GME@2004-01-02 | GME | -0.026% | -0.9% | 2285 |
| CWEI@2004-01-02 |  | -0.025% | -0.9% | 1336 |
| AAVL@2014-07-31 | ADVM | 0.024% | 0.8% | 650 |
| GES@2004-01-02 | GES | 0.024% | 0.8% | 2517 |
| X@2004-01-02 | X | -0.023% | -0.8% | 2517 |
| NAHC@2005-04-21 | HOLI | 0.022% | 0.8% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00063 | 281.1% | -0.1763% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1378% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00074 | 171.6% | 0.1269% | 0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00074 | 168.1% | -0.1248% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00090 | 124.5% | 0.1125% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00105 | 99.8% | 0.1052% | 0.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00116 | 87.7% | -0.1013% | -0.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00078 | 130.0% | -0.1012% | -0.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00058 | 170.8% | 0.0994% | 0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00103 | 95.1% | -0.0983% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.16 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **3,908**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
