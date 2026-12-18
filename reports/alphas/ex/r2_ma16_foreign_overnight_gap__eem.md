# r2_ma16_foreign_overnight_gap__eem

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: EEM alone (OLS exposure to purged EEM) times its overnight shock, orthogonal to e_on.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 11% / 26% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.02 |
| Sharpe, net, traded one session later | -1.54 |
| Sharpe, net of the cost model ($100M) | -3.51 |
| annual return, net of 5 bps | -2.24% |
| daily turnover | 15.3% |
| cost-model cost a year | 5.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / -0.80% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.08 |
| residual Sharpe after momentum and reversal | 0.31 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.08 |
| rank IC x 100 | 0.11 | 0.11 |
| IC t-stat | 1.12 | 0.77 |
| P&L t-stat, gross, unsmoothed | 0.85 | 0.27 |
| Sharpe, gross, best-net half-life | -0.03 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.33 | -0.95 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.31** | -0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.26 | 0.31 | -0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.13 | -0.03 | 0.04 | -0.11 | -0.04 | -0.01 | 0.01 | 0.01 | 0.02 | -0.03 | 0.01 | -0.02 | -0.10 | 0.05 | -1.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.02 | 0.26 | -12.88% | 13.06% | 103.6% |
| 2 | -4.89 | 0.09 | -9.55% | 9.45% | 75.0% |
| 5 | -3.91 | -0.12 | -7.11% | 6.65% | 52.7% |
| 10 | -3.15 | -0.26 | -5.56% | 4.87% | 38.6% |
| 20 | -2.40 | -0.22 | -4.10% | 3.48% | 27.6% |
| 40 | -1.62 | -0.06 | -2.70% | 2.35% | 18.7% |
| 60 | -1.33 | -0.03 | -2.24% | 1.93% | 15.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.02 | 0.11 | 0.05 | -0.02 | -0.04 | 0.02 | -0.07 | 0.01 | -0.00 | 0.12 | 0.03 | -0.09 | -0.07 | -0.02 | 0.03 | 0.05 | 0.01 | 0.05 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.75 | -10.49 | 0.75 | -10.49 | -0.02 | -1.65 |
| 2013 | 0.03 | 0.27 | -11.17 | 0.27 | -11.17 | 0.36 | -1.51 |
| 2014 | 0.04 | 0.73 | -9.73 | 0.73 | -9.73 | 1.42 | -0.93 |
| 2015 | 0.20 | -0.02 | -7.02 | -0.02 | -7.02 | 2.34 | 0.85 |
| 2016 | -0.04 | 0.07 | -4.92 | 0.07 | -4.92 | -1.42 | -2.21 |
| 2017 | 0.43 | 0.14 | -6.85 | 0.14 | -6.85 | -0.14 | -2.57 |
| 2018 | -0.15 | 0.19 | -8.14 | 0.19 | -8.14 | 1.04 | -0.05 |
| 2019 | 0.62 | 0.97 | -5.92 | 0.97 | -5.92 | -0.92 | -1.66 |
| 2020 | 0.38 | 1.17 | -4.20 | 1.17 | -4.20 | -0.82 | -1.78 |
| 2021 | -0.59 | -1.24 | -8.19 | -1.24 | -8.19 | -0.30 | -1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 10% of the gross P&L (11% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.38% against 0.43%).
- Against the market: long side 0.72% a year (Sharpe 0.60), short side -0.29% (Sharpe -0.25; positive = its names lagged the market); long share 168%. Raw: long 8.60%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.11% | 0.13 | 0.30 |
| mid | 26% | 0.11% | 0.14 | 0.33 |
| high | 49% | 0.21% | 0.24 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VPRT@2005-09-30 | CMPR | 0.031% | 7.3% | 2517 |
| RGS@2004-01-02 | RGS | -0.030% | -7.1% | 2390 |
| SINA@2004-01-02 |  | 0.030% | 6.9% | 2321 |
| RCII@2004-01-02 | RCII | 0.028% | 6.6% | 2517 |
| CNS@2004-08-13 | CNS | 0.026% | 6.1% | 2517 |
| CRUS@2004-01-02 | CRUS | 0.026% | 6.1% | 2517 |
| HOC@2004-01-02 | HFC | -0.026% | -6.1% | 2517 |
| HUN@2005-02-11 | HUN | 0.026% | 6.0% | 2517 |
| BWA@2004-01-02 | BWA | 0.025% | 5.9% | 2517 |
| INFN@2007-06-07 | INFN | -0.024% | -5.6% | 1909 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1774% | 4.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1482% | 3.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00072 | 172.2% | 0.1238% | 2.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00060 | 193.5% | -0.1152% | -2.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00082 | 121.7% | 0.1001% | 2.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00081 | 114.4% | -0.0930% | -2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00052 | 170.8% | -0.0888% | -2.1% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00142 | -61.3% | 0.0869% | 2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 130.4% | -0.0835% | -2.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00130 | -64.1% | 0.0833% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.13 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **33,434**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
