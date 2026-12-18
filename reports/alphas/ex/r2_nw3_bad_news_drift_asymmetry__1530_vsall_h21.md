# r2_nw3_bad_news_drift_asymmetry__1530_vsall_h21

[1530] __1530_vsall held 21 sessions.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.78 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -152% / 20% / -3% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.65% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.73 |
| residual Sharpe after momentum and reversal | 0.78 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.77 |
| rank IC x 100 | 0.04 | -0.05 |
| IC t-stat | 0.30 | -0.41 |
| P&L t-stat, gross, unsmoothed | 2.47 | 2.45 |
| Sharpe, gross, best-net half-life | 0.67 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.24 |
| best-net half-life | 60 | 40 |
| style R² | 0.17 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.78** | -0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.73 | 0.78 | -0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.11 | 0.05 | 0.14 | -0.22 | -0.12 | 0.20 | 0.01 | 0.05 | -0.04 | -0.05 | 0.00 | 0.05 | -0.02 | -0.01 | 0.17 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.73 | -0.56% | 1.53% | 12.1% |
| 2 | -0.17 | 0.67 | -0.28% | 1.08% | 8.6% |
| 5 | -0.09 | 0.68 | -0.14% | 0.93% | 7.4% |
| 10 | -0.03 | 0.67 | -0.04% | 0.78% | 6.2% |
| 20 | 0.08 | 0.68 | 0.12% | 0.61% | 4.9% |
| 40 | 0.20 | 0.69 | 0.29% | 0.48% | 3.8% |
| 60 | 0.22 | 0.67 | 0.33% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.05 | 0.04 | 0.05 | 0.05 | 0.04 | 0.06 | 0.06 | 0.09 | 0.11 | 0.10 | 0.08 | 0.10 | 0.11 | 0.11 | 0.11 | 0.14 | 0.14 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.38 | -0.75 | 0.38 | -0.75 | -0.36 | -0.82 |
| 2013 | -0.30 | 0.71 | -0.60 | 0.71 | -0.60 | -1.94 | -2.49 |
| 2014 | 0.03 | 0.97 | -0.44 | 0.97 | -0.44 | 0.02 | -0.52 |
| 2015 | 0.20 | 0.42 | -0.73 | 0.42 | -0.73 | 0.63 | 0.09 |
| 2016 | -0.59 | 0.48 | -0.50 | 0.48 | -0.50 | 0.83 | 0.43 |
| 2017 | 0.47 | 1.46 | 0.16 | 1.46 | 0.16 | 2.73 | 2.24 |
| 2018 | 0.52 | 1.16 | -0.05 | 1.16 | -0.05 | 1.52 | 1.07 |
| 2019 | 0.37 | -0.67 | -1.73 | -0.67 | -1.73 | 0.18 | -0.30 |
| 2020 | 0.48 | 1.71 | 0.91 | 1.71 | 0.91 | 1.72 | 1.33 |
| 2021 | -0.75 | 0.70 | -0.18 | 0.70 | -0.18 | 0.54 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: -152% of the gross P&L (20% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.23% against 1.22%).
- Against the market: long side -0.13% a year (Sharpe -0.12), short side 1.33% (Sharpe 0.71; positive = its names lagged the market); long share -11%. Raw: long 7.74%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.26% | 0.28 | 0.24 |
| mid | 62% | 0.75% | 0.73 | 0.32 |
| high | 17% | 0.21% | 0.21 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | -0.080% | -6.5% | 926 |
| TSLA@2010-06-29 | TSLA | -0.079% | -6.5% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.063% | 5.2% | 2517 |
| ARWR@2004-09-03 | ARWR | 0.058% | 4.8% | 1429 |
| BCEI@2011-12-15 |  | -0.055% | -4.5% | 1590 |
| MNK@2013-07-01 | MNK | 0.052% | 4.2% | 1302 |
| CSIQ@2006-11-09 | CSIQ | -0.051% | -4.2% | 2142 |
| ITCI@2014-01-31 | ITCI | 0.050% | 4.1% | 1595 |
| CODX@2017-07-12 | CODX | 0.049% | 4.0% | 442 |
| RETA@2016-05-26 | RETA | -0.048% | -3.9% | 838 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00301 | 124.5% | -0.3751% | -3.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00259 | 134.8% | -0.3494% | -2.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00339 | 88.3% | -0.2998% | -2.5% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00341 | 83.9% | -0.2863% | -2.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00320 | 87.0% | -0.2784% | -2.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00334 | 77.5% | -0.2593% | -2.1% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00395 | -61.9% | 0.2447% | 2.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00425 | 57.0% | -0.2422% | -2.0% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00381 | -62.8% | 0.2394% | 2.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00239 | 99.8% | -0.2386% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.00 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **34,848**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
