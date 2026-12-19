# rx_stat_lagbeta_ind

Industry lag beta: gamma of r_i,t on the SIC2 mean return at t-1 (contemporaneous partialled out, 252d) times today's industry return (propagate).

Family B, catalogue idea B2,B15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.28** |
| Sharpe, gross, unsmoothed | 1.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.41 / 1.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.36 / 1.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 12% / 15% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.18 |
| IC t-stat (Newey-West, 10 lags) | 6.49 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 6.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.77 |
| Sharpe, net, traded one session later | -1.55 |
| Sharpe, net of the cost model ($100M) | -3.84 |
| annual return, net of 5 bps | -2.28% |
| daily turnover | 15.2% |
| cost-model cost a year | 6.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / -0.38% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.28 | **1.41** | -0.00 | -0.09 | 0.02 |
| unsmoothed (h0) | 1.28 | 1.41 | -0.00 | -0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.06 | -0.10 | 0.05 | -0.08 | 0.04 | -0.17 | 0.11 | -0.16 | -0.02 | 0.11 | 0.07 | 0.06 | 0.13 | -0.15 | 0.08 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.77 | 1.28 | -12.80% | 15.37% | 122.0% |
| 2 | -4.23 | 1.00 | -8.69% | 10.49% | 83.2% |
| 5 | -3.31 | 0.64 | -6.06% | 6.97% | 55.3% |
| 10 | -2.49 | 0.40 | -4.43% | 4.90% | 38.9% |
| 20 | -1.85 | 0.17 | -3.27% | 3.33% | 26.4% |
| 40 | -1.43 | -0.01 | -2.56% | 2.30% | 18.2% |
| 60 | -1.26 | -0.07 | -2.28% | 1.91% | 15.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | -0.10 | -0.14 | -0.05 | -0.05 | -0.09 | -0.01 | 0.13 | 0.00 | 0.04 | -0.14 | 0.03 | -0.18 | -0.10 | -0.05 | 0.08 | -0.01 | 0.04 | 0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.38 | 3.95 | -5.86 | 3.95 | -5.86 | 1.03 | -0.63 |
| 2013 | 1.07 | 4.13 | -9.88 | 4.13 | -9.88 | 0.42 | -0.59 |
| 2014 | 0.93 | 3.89 | -8.90 | 3.89 | -8.90 | -1.90 | -3.48 |
| 2015 | 0.77 | 2.88 | -6.68 | 2.88 | -6.68 | -1.50 | -3.21 |
| 2016 | 0.58 | 1.50 | -7.40 | 1.50 | -7.40 | -0.43 | -1.59 |
| 2017 | 0.50 | 2.32 | -10.03 | 2.32 | -10.03 | 1.91 | 0.23 |
| 2018 | 0.47 | 2.02 | -9.46 | 2.02 | -9.46 | -0.58 | -1.87 |
| 2019 | 0.34 | 2.04 | -8.10 | 2.04 | -8.10 | -0.17 | -1.62 |
| 2020 | -0.20 | -0.74 | -3.73 | -0.74 | -3.73 | -0.10 | -0.80 |
| 2021 | -0.09 | 0.68 | -7.64 | 0.68 | -7.64 | 0.41 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.28

- Top 1% of name-days: 13% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 1.36 (return a year 2.82% against 2.81%).
- Against the market: long side 1.60% a year (Sharpe 1.25), short side 1.21% (Sharpe 0.80; positive = its names lagged the market); long share 57%. Raw: long 9.47%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.68% | 1.51 | 0.34 |
| mid | 22% | 0.62% | 0.50 | 0.33 |
| high | 18% | 0.51% | 0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNTA@2004-06-22 |  | 0.059% | 2.1% | 2224 |
| OSTK@2004-01-02 | OSTK | 0.052% | 1.9% | 2181 |
| VNDA@2006-04-12 | VNDA | 0.047% | 1.7% | 2098 |
| BAS@2005-12-09 | BAS | 0.044% | 1.6% | 1383 |
| ACAD@2004-05-27 | ACAD | 0.038% | 1.3% | 1994 |
| XNCR@2013-12-03 | XNCR | 0.035% | 1.2% | 968 |
| PETD@2004-01-02 | PDCE | 0.034% | 1.2% | 2517 |
| EGRX@2014-02-12 | EGRX | 0.034% | 1.2% | 1429 |
| NLNK@2011-11-11 | NLNK | 0.033% | 1.2% | 798 |
| ECYT@2011-02-04 |  | 0.033% | 1.2% | 734 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00140 | 134.8% | 0.1892% | 0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00107 | 172.2% | 0.1842% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00107 | 168.1% | -0.1796% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00098 | 171.6% | 0.1677% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00123 | 130.0% | 0.1593% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00128 | 120.1% | -0.1540% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00078 | 193.5% | -0.1500% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00117 | 124.5% | -0.1453% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00100 | 145.0% | -0.1447% | -0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00108 | 103.9% | -0.1128% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 0.42 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **86,179**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
