# rx_stat_lagbeta_peer

Lag beta on the correlation-peer basket (top 10 corr peers): gamma of r_i,t on the peer mean return at t-1 times the peer mean return today (propagate).

Family B, catalogue idea B2,B4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 12% / 17% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 2.05 |
| IC t-stat (Newey-West, 10 lags) | 6.16 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 6.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.56 |
| Sharpe, net, traded one session later | -1.94 |
| Sharpe, net of the cost model ($100M) | -4.66 |
| annual return, net of 5 bps | -2.18% |
| daily turnover | 15.9% |
| cost-model cost a year | 6.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 92% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **1.08** | -0.00 | -0.07 | 0.02 |
| unsmoothed (h0) | 0.95 | 1.08 | -0.00 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | -0.06 | 0.00 | -0.04 | 0.02 | -0.09 | 0.16 | -0.03 | -0.07 | 0.05 | -0.01 | 0.02 | 0.03 | -0.11 | 0.06 | -1.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.56 | 0.95 | -14.14% | 15.64% | 124.1% |
| 2 | -5.60 | 0.86 | -9.44% | 10.62% | 84.3% |
| 5 | -4.25 | 0.66 | -6.39% | 7.13% | 56.6% |
| 10 | -3.12 | 0.53 | -4.55% | 5.07% | 40.2% |
| 20 | -2.21 | 0.37 | -3.18% | 3.47% | 27.6% |
| 40 | -1.70 | 0.15 | -2.44% | 2.41% | 19.1% |
| 60 | -1.52 | 0.05 | -2.18% | 2.01% | 15.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | -0.07 | -0.00 | -0.02 | -0.01 | -0.04 | 0.08 | 0.14 | 0.01 | 0.06 | -0.00 | 0.01 | -0.11 | -0.06 | -0.06 | 0.02 | 0.08 | 0.06 | -0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.73 | 2.56 | -10.47 | 2.56 | -10.47 | 2.07 | -0.31 |
| 2013 | 0.94 | 4.56 | -11.63 | 4.56 | -11.63 | 0.67 | -0.87 |
| 2014 | 0.64 | 4.01 | -9.85 | 4.01 | -9.85 | -0.83 | -2.59 |
| 2015 | 0.57 | 3.11 | -10.15 | 3.11 | -10.15 | -0.33 | -2.20 |
| 2016 | 0.35 | 0.99 | -10.65 | 0.99 | -10.65 | -0.55 | -1.98 |
| 2017 | 0.54 | 2.33 | -15.64 | 2.33 | -15.64 | 2.50 | 0.22 |
| 2018 | 0.27 | 1.25 | -13.98 | 1.25 | -13.98 | -1.26 | -3.04 |
| 2019 | 0.35 | 1.61 | -11.55 | 1.61 | -11.55 | -0.44 | -2.12 |
| 2020 | -0.14 | -0.82 | -4.18 | -0.82 | -4.18 | -1.00 | -1.86 |
| 2021 | -0.18 | -0.09 | -13.31 | -0.09 | -13.31 | 1.27 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: -5% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.71% against 1.75%).
- Against the market: long side 0.85% a year (Sharpe 0.72), short side 0.90% (Sharpe 0.65; positive = its names lagged the market); long share 49%. Raw: long 8.71%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.96% | 1.05 | 0.34 |
| mid | 39% | 0.68% | 0.69 | 0.33 |
| high | 7% | 0.12% | 0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXU@2004-01-02 | LXU | 0.048% | 2.8% | 1592 |
| TSRO@2012-06-28 |  | -0.040% | -2.3% | 1146 |
| BAS@2005-12-09 | BAS | 0.039% | 2.2% | 1123 |
| SGMS@2004-01-02 | SGMS | 0.037% | 2.1% | 2517 |
| AMBA@2012-10-10 | AMBA | 0.037% | 2.1% | 1818 |
| KMRT@2004-01-02 | SHLD | 0.035% | 2.0% | 1490 |
| GHQ@2008-03-20 | IRDM | 0.034% | 2.0% | 2322 |
| EGRX@2014-02-12 | EGRX | 0.033% | 1.9% | 1419 |
| LCI@2004-01-02 | LCI | 0.033% | 1.9% | 1366 |
| AIMT@2015-08-06 |  | 0.031% | 1.8% | 685 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00113 | 230.9% | 0.2611% | 1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00105 | 168.1% | -0.1762% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1474% | 0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00109 | 120.1% | -0.1311% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00102 | 124.5% | -0.1267% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00112 | 108.0% | -0.1215% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00107 | 112.2% | 0.1205% | 0.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00104 | 114.4% | -0.1188% | -0.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00126 | 92.4% | 0.1164% | 0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00071 | 146.0% | -0.1038% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.45 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **88,167**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
