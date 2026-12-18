# r2_lc59_own_rev_ctrl__w3

Control: minus own 3-session standardised residual move (no peers), same timing.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.88 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.03 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 17.0% |
| cost-model cost a year | 5.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / 0.85% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.77 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.98 | 0.71 |
| residual Sharpe after momentum and reversal | 0.62 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.79 |
| rank IC x 100 | 0.14 | 0.14 |
| IC t-stat | 0.88 | 0.75 |
| P&L t-stat, gross, unsmoothed | 2.43 | 1.99 |
| Sharpe, gross, best-net half-life | 0.59 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.63 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **0.62** | -0.01 | 0.78 | 0.76 |
| unsmoothed (h0) | 0.98 | 0.62 | -0.01 | 0.78 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.36 | -0.01 | -0.11 | 0.07 | 0.23 | -0.46 | -0.53 | -0.14 | -0.33 | 0.23 | 0.32 | 0.24 | 0.24 | -0.10 | 0.63 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | 0.98 | -6.80% | 9.82% | 78.0% |
| 2 | -0.68 | 0.96 | -2.47% | 5.69% | 45.1% |
| 5 | -0.24 | 0.89 | -0.88% | 3.96% | 31.4% |
| 10 | -0.02 | 0.82 | -0.07% | 2.92% | 23.2% |
| 20 | -0.01 | 0.59 | -0.04% | 2.14% | 17.0% |
| 40 | -0.14 | 0.29 | -0.59% | 1.59% | 12.6% |
| 60 | -0.23 | 0.13 | -1.02% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.06 | -0.06 | -0.14 | -0.04 | 0.03 | -0.14 | -0.18 | -0.13 | 0.04 | 0.20 | 0.04 | -0.09 | -0.12 | -0.07 | 0.04 | 0.02 | 0.07 | -0.12 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.77 | 3.99 | -2.40 | 3.99 | -2.40 | 2.22 | 1.30 |
| 2013 | 0.34 | 2.17 | -5.59 | 2.17 | -5.59 | 0.30 | -0.86 |
| 2014 | -0.13 | -0.07 | -4.91 | -0.07 | -4.91 | -0.56 | -1.34 |
| 2015 | 0.33 | 1.13 | -3.38 | 1.13 | -3.38 | -0.92 | -1.56 |
| 2016 | -0.43 | -0.00 | -4.57 | -0.00 | -4.57 | 1.25 | 0.38 |
| 2017 | 0.11 | 0.76 | -4.92 | 0.76 | -4.92 | 0.62 | -0.31 |
| 2018 | 0.31 | 1.74 | -3.28 | 1.74 | -3.28 | -0.32 | -1.16 |
| 2019 | -0.55 | -0.93 | -5.58 | -0.93 | -5.58 | 1.76 | 0.94 |
| 2020 | 0.94 | 2.23 | 0.93 | 2.23 | 0.93 | 0.86 | 0.58 |
| 2021 | -0.29 | 0.20 | -2.24 | 0.20 | -2.24 | 1.18 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 3.25% against 3.28%).
- Against the market: long side 1.67% a year (Sharpe 0.97), short side 1.61% (Sharpe 0.94; positive = its names lagged the market); long share 51%. Raw: long 9.55%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.08% | 0.85 | 0.34 |
| mid | 37% | 1.21% | 0.88 | 0.34 |
| high | 30% | 0.99% | 0.71 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLCA@2012-02-01 | SLCA | 0.035% | 1.1% | 1740 |
| GME@2004-01-02 | GME | -0.032% | -1.0% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.031% | 0.9% | 1951 |
| VRX@2004-01-02 | BHC | 0.027% | 0.8% | 2517 |
| QSII@2004-01-02 | NXGN | 0.027% | 0.8% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.027% | -0.8% | 2517 |
| XONE@2013-02-07 |  | -0.027% | -0.8% | 1186 |
| BAS@2005-12-09 | BAS | 0.026% | 0.8% | 1383 |
| CSTM@2013-05-23 | CSTM | 0.026% | 0.8% | 1702 |
| CAKE@2004-01-02 | CAKE | 0.024% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00101 | 295.4% | 0.2970% | 0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00069 | 281.1% | -0.1933% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00093 | 193.5% | 0.1793% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00074 | 230.9% | -0.1711% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1532% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00107 | 140.1% | 0.1494% | 0.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00078 | 172.2% | 0.1338% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00073 | 171.6% | 0.1245% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00101 | 121.7% | 0.1229% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00117 | 99.8% | 0.1167% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.15 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **9,074**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
