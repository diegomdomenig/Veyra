# r2_ps55_rev_gate_illiq_shock__1530_iprev_s3

__1530_gate_iprev with the spread over the 3 newest terms.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.05** |
| Sharpe, gross, unsmoothed | 2.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.10 / 2.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.08 / 2.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 2.85 |
| IC t-stat (Newey-West, 10 lags) | 9.04 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 9.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.15 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -1.94 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 12.8% |
| cost-model cost a year | 4.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.05 | 1.93 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.05 | 1.93 |
| residual Sharpe after momentum and reversal | 2.10 | 2.03 |
| Sharpe, gross, returns clipped at ±30% | 2.08 | 1.93 |
| rank IC x 100 | 0.42 | 0.43 |
| IC t-stat | 9.04 | 8.28 |
| P&L t-stat, gross, unsmoothed | 6.56 | 6.10 |
| Sharpe, gross, best-net half-life | 1.02 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.05 | **2.10** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 2.05 | 2.10 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | 0.12 | -0.05 | 0.00 | -0.02 | 0.21 | 0.13 | 0.00 | 0.15 | -0.04 | -0.08 | -0.06 | -0.05 | 0.05 | 0.10 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.15 | 2.05 | -9.92% | 11.89% | 94.4% |
| 2 | -4.30 | 1.87 | -5.04% | 6.99% | 55.5% |
| 5 | -2.74 | 1.47 | -3.27% | 4.78% | 38.0% |
| 10 | -1.84 | 1.20 | -2.27% | 3.50% | 27.7% |
| 20 | -1.02 | 1.09 | -1.35% | 2.55% | 20.2% |
| 40 | -0.39 | 1.06 | -0.57% | 1.89% | 15.0% |
| 60 | -0.15 | 1.02 | -0.24% | 1.61% | 12.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.22 | 0.13 | 0.03 | 0.02 | 0.01 | 0.04 | 0.02 | -0.02 | -0.07 | 0.04 | 0.01 | -0.07 | -0.09 | -0.03 | -0.00 | -0.01 | 0.02 | 0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 2.18 | -11.43 | 2.18 | -11.43 | 0.56 | -0.45 |
| 2013 | 0.68 | 3.70 | -11.28 | 3.70 | -11.28 | 0.00 | -1.76 |
| 2014 | 0.43 | 2.12 | -11.72 | 2.12 | -11.72 | 1.82 | 0.86 |
| 2015 | 0.42 | 1.53 | -10.52 | 1.53 | -10.52 | -0.47 | -1.88 |
| 2016 | 0.39 | 2.15 | -8.17 | 2.15 | -8.17 | 3.00 | 1.55 |
| 2017 | 0.49 | 3.60 | -11.49 | 3.60 | -11.49 | 0.85 | -0.59 |
| 2018 | 0.23 | 1.55 | -12.30 | 1.55 | -12.30 | 2.79 | 1.41 |
| 2019 | 0.35 | 1.25 | -11.18 | 1.25 | -11.18 | -0.04 | -1.29 |
| 2020 | 0.58 | 2.72 | -4.76 | 2.72 | -4.76 | 0.80 | -0.22 |
| 2021 | 0.19 | 1.02 | -7.36 | 1.02 | -7.36 | 1.03 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.05

- Top 1% of name-days: 26% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 2.08 (return a year 2.17% against 2.22%).
- Against the market: long side 1.04% a year (Sharpe 1.57), short side 1.19% (Sharpe 1.84; positive = its names lagged the market); long share 47%. Raw: long 8.92%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.27% | 1.80 | 0.33 |
| mid | 24% | 0.52% | 0.78 | 0.34 |
| high | 19% | 0.43% | 0.68 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.040% | 1.8% | 2011 |
| NVAX@2004-01-02 | NVAX | -0.037% | -1.7% | 982 |
| OSTK@2004-01-02 | OSTK | 0.032% | 1.4% | 2180 |
| SNTA@2007-02-06 | MDGL | 0.029% | 1.3% | 1319 |
| KSS@2004-01-02 | KSS | 0.029% | 1.3% | 2517 |
| BCEI@2011-12-15 |  | 0.029% | 1.3% | 1570 |
| AVAN@2008-04-07 | CLDX | 0.029% | 1.3% | 921 |
| PAAS@2004-01-02 | PAAS | -0.027% | -1.2% | 2517 |
| SAVE@2011-05-26 | SAVE | 0.026% | 1.2% | 2412 |
| TSRA@2004-01-02 | XPER | 0.025% | 1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00092 | 281.1% | 0.2573% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1622% | -0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00125 | 124.5% | 0.1551% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00080 | 145.0% | 0.1161% | 0.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00106 | 98.0% | -0.1043% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00109 | 95.2% | 0.1036% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00079 | 130.0% | -0.1022% | -0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00101 | 99.8% | -0.1008% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00083 | 119.6% | 0.0988% | 0.4% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00115 | 85.2% | 0.0977% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.39 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **60,244**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
