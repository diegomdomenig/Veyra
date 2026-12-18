# r2_nw1_nonews_reversal__ctrl_d5

Control: minus the sum of z over t-5 .. t-1 for every name.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.19 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 14% / -0% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.39 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 16.7% |
| cost-model cost a year | 5.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / 1.20% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.60 |
| residual Sharpe after momentum and reversal | -0.19 | -0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.63 |
| rank IC x 100 | 0.04 | 0.16 |
| IC t-stat | 0.26 | 0.80 |
| P&L t-stat, gross, unsmoothed | 1.76 | 1.51 |
| Sharpe, gross, best-net half-life | 0.69 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.02 |
| best-net half-life | 10 | 20 |
| style R² | 0.57 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **-0.19** | 0.00 | 1.01 | 0.97 |
| unsmoothed (h0) | 0.74 | -0.19 | 0.00 | 1.01 | 0.97 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.36 | 0.01 | -0.11 | 0.06 | 0.25 | -0.27 | -0.60 | -0.05 | -0.30 | 0.16 | 0.27 | 0.19 | 0.20 | -0.03 | 0.57 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.39 | 0.74 | -5.31% | 7.87% | 62.5% |
| 2 | -0.48 | 0.71 | -1.79% | 4.19% | 33.3% |
| 5 | -0.13 | 0.71 | -0.48% | 2.88% | 22.8% |
| 10 | 0.08 | 0.69 | 0.29% | 2.10% | 16.7% |
| 20 | 0.07 | 0.51 | 0.28% | 1.54% | 12.2% |
| 40 | -0.07 | 0.26 | -0.28% | 1.16% | 9.2% |
| 60 | -0.16 | 0.12 | -0.72% | 1.00% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | -0.00 | -0.06 | -0.08 | -0.10 | -0.07 | -0.00 | 0.05 | 0.06 | 0.04 | 0.02 | -0.03 | -0.08 | -0.01 | 0.06 | -0.04 | -0.08 | -0.07 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 2.21 | -2.48 | 2.21 | -2.48 | 1.79 | 0.76 |
| 2013 | 0.33 | 1.60 | -3.62 | 1.60 | -3.62 | -0.35 | -1.56 |
| 2014 | -0.33 | -1.11 | -4.21 | -1.11 | -4.21 | -0.60 | -1.36 |
| 2015 | -0.31 | 0.12 | -2.86 | 0.12 | -2.86 | -0.92 | -1.62 |
| 2016 | -0.53 | -0.64 | -3.74 | -0.64 | -3.74 | 1.26 | 0.39 |
| 2017 | 0.33 | 0.82 | -2.99 | 0.82 | -2.99 | 1.17 | 0.16 |
| 2018 | 0.27 | 1.76 | -1.98 | 1.76 | -1.98 | 0.36 | -0.60 |
| 2019 | -0.59 | -0.60 | -3.84 | -0.60 | -3.84 | 1.87 | 0.99 |
| 2020 | 0.60 | 1.96 | 1.04 | 1.96 | 1.04 | 1.15 | 0.86 |
| 2021 | 0.25 | 0.91 | -0.83 | 0.91 | -0.83 | 1.37 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: 60% of the gross P&L (14% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.83% against 2.81%).
- Against the market: long side 1.54% a year (Sharpe 0.73), short side 1.27% (Sharpe 0.67; positive = its names lagged the market); long share 55%. Raw: long 9.42%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.56% | 0.40 | 0.34 |
| mid | 42% | 1.18% | 0.74 | 0.34 |
| high | 38% | 1.07% | 0.68 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.043% | -1.5% | 2285 |
| CWEI@2004-01-02 |  | -0.036% | -1.3% | 1338 |
| GCO@2004-01-02 | GCO | 0.036% | 1.3% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.031% | 1.1% | 1491 |
| HOLI@2008-08-01 | HOLI | 0.030% | 1.1% | 2390 |
| MXWL@2004-01-02 | MXWL | -0.029% | -1.0% | 901 |
| GTHX@2017-05-17 | GTHX | -0.027% | -1.0% | 861 |
| COKE@2004-01-02 | COKE | -0.027% | -0.9% | 2517 |
| VECO@2004-01-02 | VECO | 0.026% | 0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.025% | 0.9% | 2050 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00282 | 95.2% | -0.2685% | -1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00067 | 281.1% | -0.1893% | -0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00198 | -84.5% | 0.1677% | 0.6% | yes |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00187 | -87.3% | -0.1637% | -0.6% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00089 | 171.6% | 0.1519% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00149 | 95.1% | -0.1416% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00117 | 119.6% | 0.1396% | 0.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00160 | 84.4% | 0.1348% | 0.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00155 | 85.3% | -0.1324% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00097 | 134.8% | -0.1312% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.01 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **16,144**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
