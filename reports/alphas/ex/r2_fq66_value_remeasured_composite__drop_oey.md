# r2_fq66_value_remeasured_composite__drop_oey

As the main score without owner earnings / EV.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.14 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 150% / 11% / -91% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.53 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.38% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.16 |
| residual Sharpe after momentum and reversal | 0.50 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.18 |
| rank IC x 100 | -0.11 | 0.06 |
| IC t-stat | -0.53 | 0.25 |
| P&L t-stat, gross, unsmoothed | 0.39 | 0.49 |
| Sharpe, gross, best-net half-life | 0.08 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.00 |
| best-net half-life | 2 | 0 |
| style R² | 0.81 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.50** | -0.62 | 0.05 | 0.50 |
| unsmoothed (h0) | 0.13 | 0.50 | -0.62 | 0.05 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.11 | -0.40 | -0.03 | 0.08 | -0.14 | -0.66 | 0.00 | -0.51 | 0.01 | 0.48 | 0.48 | 0.57 | 0.41 | -0.44 | 0.81 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.13 | -0.33% | 0.60% | 4.7% |
| 2 | -0.08 | 0.08 | -0.31% | 0.37% | 2.9% |
| 5 | -0.10 | 0.04 | -0.42% | 0.32% | 2.5% |
| 10 | -0.13 | 0.01 | -0.50% | 0.29% | 2.3% |
| 20 | -0.15 | -0.02 | -0.59% | 0.28% | 2.2% |
| 40 | -0.17 | -0.04 | -0.67% | 0.28% | 2.2% |
| 60 | -0.18 | -0.04 | -0.69% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.12 | -0.13 | -0.15 | -0.15 | -0.16 | -0.16 | -0.17 | -0.18 | -0.18 | -0.18 | -0.18 | -0.20 | -0.20 | -0.20 | -0.20 | -0.22 | -0.22 | -0.23 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.55 | 0.13 | 0.55 | 0.13 | 0.44 | 0.14 |
| 2013 | 0.46 | 0.43 | -0.00 | 0.43 | -0.00 | 0.37 | 0.06 |
| 2014 | 0.43 | 0.34 | -0.02 | 0.34 | -0.02 | 0.31 | 0.05 |
| 2015 | -0.61 | -0.41 | -0.63 | -0.41 | -0.63 | -0.47 | -0.63 |
| 2016 | 1.21 | 2.22 | 1.99 | 2.22 | 1.99 | 2.16 | 1.99 |
| 2017 | -0.51 | -1.05 | -1.31 | -1.05 | -1.31 | -1.13 | -1.32 |
| 2018 | -0.75 | -0.70 | -0.95 | -0.70 | -0.95 | -0.77 | -0.96 |
| 2019 | -0.71 | 0.19 | -0.02 | 0.19 | -0.02 | 0.18 | 0.03 |
| 2020 | -1.63 | -0.94 | -1.07 | -0.94 | -1.07 | -1.08 | -1.17 |
| 2021 | 0.80 | 1.49 | 1.33 | 1.49 | 1.33 | 1.52 | 1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: 150% of the gross P&L (11% of the absolute contributions); top 10 names: -91%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.55% against 0.52%).
- Against the market: long side 0.82% a year (Sharpe 0.41), short side -0.29% (Sharpe -0.12; positive = its names lagged the market); long share 155%. Raw: long 8.70%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 233% | 1.21% | 0.90 | 0.31 |
| mid | -75% | -0.39% | -0.23 | 0.33 |
| high | -58% | -0.30% | -0.18 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | -0.059% | -11.2% | 2479 |
| TSLA@2010-06-29 | TSLA | -0.056% | -10.7% | 2478 |
| MPWR@2004-11-19 | MPWR | -0.050% | -9.6% | 2468 |
| IMMU@2004-01-02 |  | -0.047% | -8.9% | 921 |
| STRP@2013-08-01 |  | -0.046% | -8.9% | 565 |
| WST@2004-01-02 | WST | -0.044% | -8.5% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.044% | -8.4% | 989 |
| BOOT@2014-10-30 | BOOT | -0.043% | -8.3% | 1471 |
| DPZ@2004-07-13 | DPZ | -0.043% | -8.3% | 2477 |
| PODD@2007-05-15 | PODD | -0.043% | -8.2% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00105 | 230.9% | -0.2416% | -4.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00112 | 168.1% | -0.1877% | -3.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00115 | 151.2% | -0.1745% | -3.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00143 | 114.4% | -0.1639% | -3.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00174 | 87.7% | 0.1524% | 2.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00129 | 98.0% | -0.1266% | -2.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00094 | 130.0% | -0.1220% | -2.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00140 | 83.0% | 0.1160% | 2.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00136 | 84.2% | 0.1145% | 2.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00157 | 71.9% | 0.1132% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | -0.22 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **76,848**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
