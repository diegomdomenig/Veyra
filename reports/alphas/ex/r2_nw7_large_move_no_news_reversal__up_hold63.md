# r2_nw7_large_move_no_news_reversal__up_hold63

Up leg held flat for 63 sessions (the event study's up-move reversal is still running over k+43 .. k+63).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.17 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 13% / 6% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -0.98 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.08 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.84% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 0.86 |
| residual Sharpe after momentum and reversal | 0.79 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.94 |
| rank IC x 100 | -0.09 | 0.19 |
| IC t-stat | -0.98 | 2.17 |
| P&L t-stat, gross, unsmoothed | 3.08 | 2.59 |
| Sharpe, gross, best-net half-life | 1.04 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.42 |
| best-net half-life | 2 | 5 |
| style R² | 0.25 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.08 | **0.79** | 0.03 | 0.17 | 0.20 |
| unsmoothed (h0) | 1.08 | 0.79 | 0.03 | 0.17 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.05 | 0.08 | -0.09 | 0.04 | 0.33 | 0.10 | -0.32 | 0.16 | -0.17 | -0.09 | -0.03 | 0.02 | -0.00 | 0.17 | 0.25 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 1.08 | 0.56% | 0.73% | 5.8% |
| 2 | 0.42 | 1.04 | 0.55% | 0.58% | 4.6% |
| 5 | 0.38 | 1.00 | 0.47% | 0.52% | 4.1% |
| 10 | 0.32 | 0.91 | 0.39% | 0.47% | 3.8% |
| 20 | 0.23 | 0.78 | 0.28% | 0.43% | 3.4% |
| 40 | 0.17 | 0.67 | 0.21% | 0.39% | 3.1% |
| 60 | 0.13 | 0.60 | 0.18% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.08 | -0.10 | -0.12 | -0.12 | -0.13 | -0.14 | -0.14 | -0.16 | -0.15 | -0.15 | -0.15 | -0.15 | -0.15 | -0.15 | -0.18 | -0.19 | -0.21 | -0.23 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 1.28 | 0.30 | 1.28 | 0.30 | 1.23 | 0.38 |
| 2013 | -0.01 | 0.02 | -1.02 | 0.02 | -1.02 | 0.22 | -0.65 |
| 2014 | -0.24 | 1.64 | 0.51 | 1.64 | 0.51 | 1.65 | 0.66 |
| 2015 | 0.38 | 1.76 | 0.80 | 1.76 | 0.80 | 1.61 | 0.79 |
| 2016 | -0.01 | -0.99 | -1.82 | -0.99 | -1.82 | -0.98 | -1.65 |
| 2017 | -0.12 | 1.66 | 0.81 | 1.66 | 0.81 | 1.70 | 0.98 |
| 2018 | -0.11 | 1.38 | 0.42 | 1.38 | 0.42 | 0.95 | 0.12 |
| 2019 | 0.02 | 1.85 | 1.04 | 1.85 | 1.04 | 1.87 | 1.18 |
| 2020 | -0.20 | 1.46 | 1.03 | 1.46 | 1.03 | 1.30 | 0.89 |
| 2021 | -0.32 | 1.63 | 0.99 | 1.63 | 0.99 | 1.64 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.08

- Top 1% of name-days: 22% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 1.60% against 1.54%).
- Against the market: long side 0.56% a year (Sharpe 0.71), short side 0.99% (Sharpe 0.98; positive = its names lagged the market); long share 36%. Raw: long 8.42%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.51% | 0.64 | 0.37 |
| mid | 37% | 0.56% | 0.71 | 0.34 |
| high | 30% | 0.47% | 0.57 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.044% | 2.9% | 2328 |
| PRTA@2012-12-21 | PRTA | 0.037% | 2.4% | 1911 |
| CWH@2016-10-07 | CWH | 0.034% | 2.2% | 1070 |
| MWK@2019-06-12 | ATER | 0.029% | 1.9% | 169 |
| NVAX@2004-01-02 | NVAX | 0.029% | 1.9% | 985 |
| SM@2004-01-02 | SM | -0.029% | -1.9% | 2307 |
| GLNG@2004-01-02 | GLNG | -0.029% | -1.9% | 2517 |
| GME@2004-01-02 | GME | -0.028% | -1.8% | 2285 |
| ANGI@2011-11-17 | ANGI | -0.026% | -1.7% | 2034 |
| GMRK@2004-01-02 | GLF | 0.026% | 1.7% | 1007 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00174 | 193.5% | -0.3358% | -2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00150 | 140.1% | -0.2096% | -1.4% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00200 | 85.3% | -0.1704% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00119 | 120.1% | -0.1423% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00107 | 130.0% | 0.1396% | 0.9% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | -0.00238 | 58.5% | -0.1394% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00049 | 281.1% | 0.1376% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00058 | 230.9% | -0.1347% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00137 | 95.2% | -0.1306% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00069 | 172.2% | -0.1194% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.04 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **55,470**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
