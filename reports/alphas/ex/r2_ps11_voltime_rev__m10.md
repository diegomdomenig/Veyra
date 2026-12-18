# r2_ps11_voltime_rev__m10

PS11 main with m = 10 ADV-days.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 11% / -2% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 13.0% |
| cost-model cost a year | 3.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 1.02% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.58 |
| residual Sharpe after momentum and reversal | 0.27 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.60 |
| rank IC x 100 | 0.01 | 0.03 |
| IC t-stat | 0.06 | 0.16 |
| P&L t-stat, gross, unsmoothed | 2.03 | 1.60 |
| Sharpe, gross, best-net half-life | 0.68 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.52 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.27** | -0.03 | 0.84 | 0.82 |
| unsmoothed (h0) | 0.81 | 0.27 | -0.03 | 0.84 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.36 | 0.05 | -0.14 | 0.07 | 0.28 | -0.30 | -0.52 | -0.08 | -0.30 | 0.18 | 0.28 | 0.18 | 0.19 | -0.04 | 0.52 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.81 | -2.58% | 5.11% | 40.6% |
| 2 | -0.18 | 0.74 | -0.61% | 2.84% | 22.5% |
| 5 | 0.04 | 0.73 | 0.13% | 2.11% | 16.7% |
| 10 | 0.15 | 0.68 | 0.52% | 1.63% | 13.0% |
| 20 | 0.08 | 0.48 | 0.30% | 1.25% | 9.9% |
| 40 | -0.08 | 0.22 | -0.31% | 0.96% | 7.6% |
| 60 | -0.18 | 0.08 | -0.75% | 0.83% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | -0.00 | -0.06 | -0.04 | -0.01 | -0.03 | -0.02 | -0.03 | 0.03 | 0.06 | -0.02 | -0.05 | -0.13 | -0.09 | -0.03 | -0.04 | -0.05 | -0.07 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 1.70 | -1.70 | 1.70 | -1.70 | 1.94 | 1.06 |
| 2013 | -0.02 | 1.05 | -2.83 | 1.05 | -2.83 | -0.39 | -1.44 |
| 2014 | -0.31 | -0.80 | -3.13 | -0.80 | -3.13 | -0.70 | -1.39 |
| 2015 | -0.29 | 0.05 | -2.06 | 0.05 | -2.06 | -0.69 | -1.29 |
| 2016 | -0.01 | 0.27 | -2.07 | 0.27 | -2.07 | 1.83 | 1.12 |
| 2017 | 0.49 | 1.22 | -1.73 | 1.22 | -1.73 | 0.95 | 0.04 |
| 2018 | 0.22 | 1.79 | -1.00 | 1.79 | -1.00 | 0.11 | -0.68 |
| 2019 | -0.12 | 0.67 | -1.69 | 0.67 | -1.69 | 2.15 | 1.43 |
| 2020 | 0.29 | 1.84 | 1.16 | 1.84 | 1.16 | 0.86 | 0.61 |
| 2021 | -0.12 | 0.59 | -0.76 | 0.59 | -0.76 | 1.38 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: 74% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.80% against 2.78%).
- Against the market: long side 1.44% a year (Sharpe 0.78), short side 1.34% (Sharpe 0.80; positive = its names lagged the market); long share 52%. Raw: long 9.32%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.39% | 0.31 | 0.33 |
| mid | 47% | 1.31% | 0.94 | 0.34 |
| high | 39% | 1.09% | 0.77 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAVL@2014-07-31 | ADVM | 0.030% | 1.1% | 650 |
| CLF@2004-01-02 | CLF | -0.026% | -0.9% | 2223 |
| VECO@2004-01-02 | VECO | 0.025% | 0.9% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.025% | -0.9% | 2517 |
| GME@2004-01-02 | GME | -0.025% | -0.9% | 2285 |
| INSM@2004-01-02 | INSM | 0.025% | 0.9% | 2054 |
| MXWL@2004-01-02 | MXWL | -0.024% | -0.9% | 901 |
| UNFI@2004-01-02 | UNFI | -0.024% | -0.9% | 2517 |
| FATE@2013-10-01 | FATE | 0.023% | 0.8% | 775 |
| MED@2004-01-02 | MED | -0.023% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00076 | 281.1% | -0.2130% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1444% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00072 | 168.1% | -0.1218% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00079 | 145.0% | 0.1144% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00097 | 108.0% | -0.1046% | -0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00052 | 199.7% | -0.1042% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00106 | 95.1% | -0.1006% | -0.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00116 | -84.5% | 0.0984% | 0.4% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00095 | 99.8% | 0.0943% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00074 | 124.5% | 0.0922% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | 0.06 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **8,948**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
