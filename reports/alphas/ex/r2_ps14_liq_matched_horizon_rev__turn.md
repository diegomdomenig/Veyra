# r2_ps14_liq_matched_horizon_rev__turn

PS14 main with slow from turnover only: U(R(-turnover)).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.51 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.88 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 15.7% |
| cost-model cost a year | 4.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 1.24% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.57 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.66 | 0.47 |
| residual Sharpe after momentum and reversal | 0.51 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.61 |
| rank IC x 100 | 0.01 | 0.07 |
| IC t-stat | 0.06 | 0.39 |
| P&L t-stat, gross, unsmoothed | 1.68 | 1.33 |
| Sharpe, gross, best-net half-life | 0.79 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.09 |
| best-net half-life | 10 | 20 |
| style R² | 0.57 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.83 | **0.51** | -0.16 | 0.71 | 0.64 |
| unsmoothed (h0) | 0.66 | -0.01 | -0.04 | 0.81 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.38 | 0.03 | -0.12 | 0.07 | 0.26 | -0.31 | -0.58 | -0.07 | -0.31 | 0.18 | 0.28 | 0.19 | 0.20 | -0.04 | 0.57 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.85 | 0.66 | -6.45% | 8.49% | 67.4% |
| 2 | -0.43 | 0.81 | -1.51% | 4.07% | 32.3% |
| 5 | -0.02 | 0.83 | -0.08% | 2.69% | 21.4% |
| 10 | 0.16 | 0.79 | 0.55% | 1.98% | 15.7% |
| 20 | 0.13 | 0.59 | 0.47% | 1.47% | 11.7% |
| 40 | -0.03 | 0.31 | -0.11% | 1.11% | 8.8% |
| 60 | -0.13 | 0.15 | -0.56% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.09 | 0.04 | -0.07 | 0.01 | 0.03 | 0.03 | -0.02 | -0.05 | 0.09 | 0.19 | 0.12 | -0.04 | -0.13 | -0.04 | 0.03 | 0.02 | 0.01 | -0.00 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.45 | -0.07 | 2.02 | -3.49 | 1.76 | 0.75 |
| 2013 | -0.03 | 0.41 | -1.43 | 0.97 | -5.20 | 0.15 | -1.11 |
| 2014 | -0.22 | -0.16 | -1.33 | -1.13 | -5.08 | -0.40 | -1.22 |
| 2015 | -0.12 | -0.50 | -1.57 | -0.31 | -3.98 | -0.77 | -1.50 |
| 2016 | -0.22 | 1.28 | 0.05 | 0.11 | -3.74 | 1.60 | 0.70 |
| 2017 | 0.30 | 1.28 | -0.18 | 1.12 | -3.70 | 1.11 | 0.08 |
| 2018 | 0.19 | 0.53 | -0.88 | 1.57 | -2.88 | 0.18 | -0.77 |
| 2019 | -0.37 | 1.72 | 0.47 | -0.42 | -4.37 | 2.18 | 1.28 |
| 2020 | 0.83 | 1.43 | 1.05 | 2.18 | 1.10 | 1.20 | 0.90 |
| 2021 | -0.43 | 1.17 | 0.43 | -0.28 | -2.39 | 1.38 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.83

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.99% against 2.86%).
- Against the market: long side 1.57% a year (Sharpe 0.93), short side 1.29% (Sharpe 0.68; positive = its names lagged the market); long share 55%. Raw: long 9.44%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.52% | 0.41 | 0.37 |
| mid | 37% | 1.06% | 0.82 | 0.32 |
| high | 45% | 1.28% | 0.85 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.042% | -1.5% | 2014 |
| INSM@2004-01-02 | INSM | 0.034% | 1.2% | 2055 |
| PPC@2009-12-29 | PPC | -0.028% | -1.0% | 2493 |
| OSTK@2004-01-02 | OSTK | -0.026% | -0.9% | 2181 |
| GLNG@2004-01-02 | GLNG | 0.025% | 0.9% | 2517 |
| INCR@2014-11-07 | SYNH | 0.024% | 0.8% | 1552 |
| SDRL@2010-04-15 | SDRL | -0.023% | -0.8% | 1151 |
| PCR@2004-01-02 | TPC | 0.023% | 0.8% | 2517 |
| VECO@2004-01-02 | VECO | 0.023% | 0.8% | 2517 |
| BTE@2006-03-27 | BTE | -0.022% | -0.8% | 984 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00135 | 281.1% | -0.3795% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00103 | 193.5% | -0.2001% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00139 | 130.4% | 0.1811% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00090 | 199.7% | -0.1804% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00123 | 140.1% | 0.1724% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00094 | 171.6% | 0.1619% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00097 | 134.8% | -0.1305% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00116 | 109.7% | 0.1267% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00111 | 112.4% | -0.1251% | -0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00073 | 168.1% | -0.1223% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: 54% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.36% against 2.29%).
- Against the market: long side 1.06% a year (Sharpe 0.57), short side 1.23% (Sharpe 0.72; positive = its names lagged the market); long share 46%. Raw: long 8.94%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.47% | 0.39 | 0.34 |
| mid | 42% | 0.96% | 0.67 | 0.33 |
| high | 38% | 0.87% | 0.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.075% | -3.3% | 2285 |
| AVII@2004-01-02 | SRPT | -0.034% | -1.5% | 2327 |
| OSTK@2004-01-02 | OSTK | -0.033% | -1.4% | 2180 |
| SLCA@2012-02-01 | SLCA | 0.030% | 1.3% | 1740 |
| INSM@2004-01-02 | INSM | 0.029% | 1.3% | 2054 |
| PBYI@2012-10-19 | PBYI | 0.028% | 1.2% | 1951 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.2% | 2013 |
| CSTM@2013-05-23 | CSTM | 0.026% | 1.1% | 1702 |
| CAKE@2004-01-02 | CAKE | 0.026% | 1.1% | 2517 |
| SPPI@2004-01-02 | SPPI | 0.026% | 1.1% | 1592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00077 | 281.1% | -0.2156% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00062 | 295.4% | 0.1828% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1600% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00110 | 145.0% | 0.1600% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00117 | 134.8% | -0.1571% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 130.4% | 0.1230% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00060 | 199.7% | -0.1206% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1163% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00103 | 103.9% | -0.1073% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00108 | 95.1% | -0.1023% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.01 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **5,196**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
