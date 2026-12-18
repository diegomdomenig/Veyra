# r2_ow46_press_levered_hf__mf

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; control: mutual-fund advisers' pressure.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.34** |
| Sharpe, gross, unsmoothed | 1.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.50 / 1.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.36 / 1.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 15% / 13% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 3.38 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.27 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 1.39% |
| daily turnover | 5.9% |
| cost-model cost a year | 2.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 1.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.34 | 0.96 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.34 | 0.96 |
| residual Sharpe after momentum and reversal | 1.50 | 1.32 |
| Sharpe, gross, returns clipped at ±30% | 1.36 | 0.96 |
| rank IC x 100 | 0.33 | 0.38 |
| IC t-stat | 3.38 | 2.56 |
| P&L t-stat, gross, unsmoothed | 3.53 | 2.69 |
| Sharpe, gross, best-net half-life | 1.05 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.28 |
| best-net half-life | 60 | 40 |
| style R² | 0.25 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.34 | **1.50** | -0.01 | -0.10 | 0.03 |
| unsmoothed (h0) | 1.34 | 1.50 | -0.01 | -0.10 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | 0.17 | 0.03 | -0.08 | 0.11 | 0.32 | 0.03 | 0.25 | 0.03 | -0.28 | -0.29 | -0.32 | -0.24 | 0.26 | 0.25 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | 1.34 | -2.84% | 5.57% | 44.2% |
| 2 | -0.13 | 1.25 | -0.27% | 2.73% | 21.7% |
| 5 | 0.07 | 1.11 | 0.14% | 1.97% | 15.6% |
| 10 | 0.23 | 1.05 | 0.49% | 1.50% | 11.9% |
| 20 | 0.48 | 1.12 | 1.04% | 1.13% | 8.9% |
| 40 | 0.60 | 1.10 | 1.33% | 0.85% | 6.7% |
| 60 | 0.61 | 1.05 | 1.39% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.30 | 0.22 | 0.26 | 0.20 | 0.16 | 0.14 | 0.14 | 0.20 | 0.13 | 0.15 | 0.13 | 0.17 | 0.17 | 0.06 | 0.01 | 0.02 | -0.00 | -0.04 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -0.19 | -4.54 | -0.19 | -4.54 | 0.28 | -0.52 |
| 2013 | 0.26 | 0.89 | -4.05 | 0.89 | -4.05 | 1.52 | 0.74 |
| 2014 | 0.64 | 3.15 | -1.09 | 3.15 | -1.09 | 2.12 | 1.52 |
| 2015 | 0.49 | 2.19 | -0.76 | 2.19 | -0.76 | 1.71 | 1.21 |
| 2016 | 0.33 | 1.69 | -0.98 | 1.69 | -0.98 | -0.28 | -0.93 |
| 2017 | 0.01 | 0.80 | -2.58 | 0.80 | -2.58 | 0.01 | -0.52 |
| 2018 | 0.63 | 0.99 | -1.65 | 0.99 | -1.65 | 2.34 | 1.93 |
| 2019 | 0.27 | 1.59 | -0.98 | 1.59 | -0.98 | 1.45 | 1.00 |
| 2020 | 0.19 | 0.53 | -1.12 | 0.53 | -1.12 | 1.96 | 1.73 |
| 2021 | 0.47 | 2.43 | 0.53 | 2.43 | 0.53 | -0.31 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.34

- Top 1% of name-days: 52% of the gross P&L (15% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.36 (return a year 2.97% against 2.97%).
- Against the market: long side 1.28% a year (Sharpe 0.81), short side 1.70% (Sharpe 1.06; positive = its names lagged the market); long share 43%. Raw: long 9.16%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.89% | 0.63 | 0.36 |
| mid | 49% | 1.47% | 1.11 | 0.34 |
| high | 21% | 0.62% | 0.53 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.078% | 2.6% | 583 |
| UNT@2004-01-02 | UNT | 0.052% | 1.7% | 1929 |
| TRGP@2010-12-07 | TRGP | 0.048% | 1.6% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.046% | -1.6% | 1590 |
| TREE@2008-08-21 | TREE | 0.045% | 1.5% | 1737 |
| APA@2004-01-02 | APA | 0.044% | 1.5% | 2496 |
| AVII@2004-01-02 | SRPT | 0.043% | 1.4% | 2320 |
| LPSN@2004-01-02 | LPSN | 0.040% | 1.4% | 2517 |
| NNBR@2004-02-06 | NNBR | 0.039% | 1.3% | 1153 |
| PRLB@2012-02-24 | PRLB | 0.039% | 1.3% | 2221 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00228 | 130.4% | 0.2968% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00152 | 170.8% | 0.2601% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00110 | 230.9% | 0.2539% | 0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00220 | 112.2% | -0.2469% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00157 | 134.8% | -0.2119% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00168 | 112.4% | -0.1893% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00195 | 95.2% | -0.1856% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1833% | -0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00174 | 103.9% | 0.1805% | 0.6% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00214 | 81.6% | -0.1746% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.34 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **41,162**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
