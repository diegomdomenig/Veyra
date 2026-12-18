# r2_ma16_foreign_overnight_gap__for_o1530

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: ``__for`` orthogonal to the stock's residual move to 15:30.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 11% / 25% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.91 |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -2.87 |
| annual return, net of 5 bps | -1.56% |
| daily turnover | 13.9% |
| cost-model cost a year | 5.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / -0.64% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.24 |
| residual Sharpe after momentum and reversal | 0.55 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.22 |
| rank IC x 100 | 0.20 | 0.19 |
| IC t-stat | 2.06 | 1.25 |
| P&L t-stat, gross, unsmoothed | 1.69 | 0.79 |
| Sharpe, gross, best-net half-life | 0.24 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 | -0.81 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.55** | -0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.51 | 0.55 | -0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.14 | -0.05 | -0.02 | 0.01 | -0.15 | 0.07 | 0.12 | 0.05 | 0.06 | 0.00 | -0.12 | -0.09 | -0.08 | -0.01 | 0.07 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.91 | 0.51 | -12.44% | 13.01% | 103.3% |
| 2 | -4.92 | 0.24 | -9.13% | 9.30% | 73.8% |
| 5 | -3.58 | -0.03 | -6.63% | 6.33% | 50.3% |
| 10 | -2.65 | -0.11 | -4.91% | 4.46% | 35.4% |
| 20 | -1.69 | 0.15 | -3.17% | 3.21% | 25.4% |
| 40 | -1.18 | 0.15 | -2.24% | 2.28% | 18.1% |
| 60 | -0.86 | 0.24 | -1.56% | 1.75% | 13.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.14 | 0.02 | -0.05 | -0.08 | -0.18 | 0.08 | 0.02 | 0.08 | 0.09 | 0.05 | -0.01 | 0.08 | -0.10 | -0.02 | 0.03 | -0.01 | 0.07 | 0.05 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.70 | -9.06 | 0.70 | -9.06 | -0.33 | -1.49 |
| 2013 | -0.00 | 0.89 | -10.16 | 0.89 | -10.16 | 0.14 | -1.20 |
| 2014 | -0.16 | -0.27 | -10.01 | -0.27 | -10.01 | 0.83 | -0.10 |
| 2015 | 0.31 | 0.53 | -7.60 | 0.53 | -7.60 | 2.31 | 1.06 |
| 2016 | 0.05 | -0.14 | -5.56 | -0.14 | -5.56 | -0.98 | -1.80 |
| 2017 | 0.29 | 0.29 | -7.12 | 0.29 | -7.12 | 0.01 | -1.40 |
| 2018 | 0.34 | 1.30 | -7.13 | 1.30 | -7.13 | 0.31 | -1.29 |
| 2019 | 0.90 | 1.59 | -4.63 | 1.59 | -4.63 | -0.12 | -1.73 |
| 2020 | 0.37 | 0.93 | -4.69 | 0.93 | -4.69 | 1.71 | 0.69 |
| 2021 | -0.34 | -0.75 | -8.51 | -0.75 | -8.51 | -0.90 | -1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 22% of the gross P&L (11% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.77% against 0.82%).
- Against the market: long side 1.06% a year (Sharpe 0.93), short side -0.23% (Sharpe -0.20; positive = its names lagged the market); long share 128%. Raw: long 8.94%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.45% | 0.56 | 0.29 |
| mid | 11% | 0.09% | 0.11 | 0.33 |
| high | 34% | 0.28% | 0.30 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| YELP@2012-03-02 | YELP | 0.035% | 4.3% | 1908 |
| ACM@2007-05-10 | ACM | -0.030% | -3.6% | 2517 |
| TSE@2014-06-12 | TSE | 0.028% | 3.4% | 1152 |
| MELI@2007-08-10 | MELI | 0.028% | 3.4% | 2517 |
| USNA@2004-01-02 | USNA | 0.025% | 3.0% | 2517 |
| BWA@2004-01-02 | BWA | 0.024% | 2.9% | 2517 |
| JOYG@2004-01-02 |  | 0.024% | 2.9% | 1324 |
| MGNX@2013-10-10 | MGNX | 0.023% | 2.8% | 1425 |
| KRA@2009-12-17 | KRA | 0.023% | 2.8% | 2475 |
| ERI@2014-09-22 | CZR | 0.022% | 2.7% | 858 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 230.9% | 0.2162% | 2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00120 | 171.6% | 0.2063% | 2.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00141 | 121.7% | -0.1716% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00054 | 193.5% | -0.1043% | -1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00077 | 134.8% | 0.1037% | 1.3% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00156 | -61.3% | 0.0956% | 1.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00100 | 92.6% | -0.0929% | -1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00100 | 92.4% | 0.0928% | 1.1% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00144 | 62.5% | 0.0903% | 1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00099 | 89.7% | 0.0892% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.17 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **33,322**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
