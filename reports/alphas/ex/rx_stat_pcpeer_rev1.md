# rx_stat_pcpeer_rev1

Residual-correlation peers (top 10 by PCA-residual corr): minus own 1d return minus the peers' mean 1d return (revert).

Family B, catalogue idea B*; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.56** |
| Sharpe, gross, unsmoothed | 1.50 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.49 / 1.34 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.64 / 1.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 14% / -0% |
| rank IC (1 session ahead), mean | 0.0086 |
| IC information ratio, annualised | 2.50 |
| IC t-stat (Newey-West, 10 lags) | 5.80 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0086 / 5.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.62 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.63 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -2.16 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 29.6% |
| cost-model cost a year | 10.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.00% / 1.69% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 92% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.56 | **1.49** | 0.00 | 0.67 | 0.59 |
| unsmoothed (h0) | 1.50 | 1.34 | 0.03 | 0.16 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.39 | 0.05 | -0.09 | 0.07 | 0.27 | -0.35 | -0.68 | -0.07 | -0.31 | 0.17 | 0.30 | 0.17 | 0.20 | -0.05 | 0.71 | -1.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.44 | 1.50 | -13.31% | 16.73% | 132.8% |
| 2 | -1.63 | 1.56 | -5.34% | 10.21% | 81.0% |
| 5 | -0.66 | 1.41 | -2.30% | 7.00% | 55.6% |
| 10 | -0.25 | 1.29 | -0.88% | 5.12% | 40.6% |
| 20 | -0.09 | 1.06 | -0.30% | 3.73% | 29.6% |
| 40 | -0.10 | 0.74 | -0.35% | 2.76% | 21.9% |
| 60 | -0.15 | 0.56 | -0.54% | 2.37% | 18.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.86 | -0.03 | -0.05 | 0.08 | -0.20 | -0.19 | 0.04 | -0.03 | -0.06 | -0.18 | -0.06 | 0.11 | 0.08 | 0.11 | -0.05 | -0.06 | 0.11 | 0.09 | -0.04 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 3.11 | -3.12 | 1.55 | -10.01 | 2.94 | 1.02 |
| 2013 | 1.13 | 2.98 | -4.25 | 2.41 | -10.06 | 1.21 | -1.22 |
| 2014 | 0.99 | 0.89 | -3.68 | 1.51 | -8.21 | 0.15 | -1.32 |
| 2015 | 1.18 | 1.94 | -3.05 | 2.37 | -7.17 | -0.14 | -1.48 |
| 2016 | 1.42 | 2.50 | -2.06 | 3.91 | -4.04 | 2.22 | 0.55 |
| 2017 | 1.17 | 2.84 | -2.93 | 2.87 | -7.41 | 1.61 | -0.25 |
| 2018 | 0.45 | 2.83 | -2.75 | 1.97 | -8.64 | 0.63 | -1.10 |
| 2019 | 0.61 | -0.21 | -4.95 | 0.62 | -8.46 | 1.19 | -0.39 |
| 2020 | 0.62 | 2.16 | 0.77 | 0.67 | -2.67 | 1.53 | 1.03 |
| 2021 | 0.70 | 0.78 | -1.70 | 1.09 | -4.27 | 0.86 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.56

- Top 1% of name-days: 38% of the gross P&L (14% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.64 (return a year 5.20% against 5.12%).
- Against the market: long side 2.52% a year (Sharpe 1.34), short side 2.61% (Sharpe 1.59; positive = its names lagged the market); long share 49%. Raw: long 10.39%, short -5.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 2.12% | 1.49 | 0.34 |
| mid | 34% | 1.73% | 1.28 | 0.34 |
| high | 25% | 1.27% | 1.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.058% | -1.1% | 1340 |
| ZAGG@2009-11-10 | ZAGG | 0.042% | 0.8% | 778 |
| SUPN@2012-05-01 | SUPN | 0.039% | 0.8% | 1418 |
| UIS@2004-01-02 | UIS | -0.038% | -0.7% | 2517 |
| SCTY@2012-12-13 |  | -0.036% | -0.7% | 536 |
| MTRX@2004-01-02 | MTRX | 0.033% | 0.6% | 2181 |
| HOLI@2008-08-01 | HOLI | 0.033% | 0.6% | 2278 |
| MBI@2004-01-02 | MBI | -0.032% | -0.6% | 2517 |
| CD@2004-01-02 | CAR | -0.032% | -0.6% | 2517 |
| GDOT@2010-07-22 | GDOT | 0.032% | 0.6% | 2405 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00168 | 146.0% | 0.2448% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 230.9% | -0.2343% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00176 | 130.4% | 0.2292% | 0.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00226 | 84.4% | 0.1902% | 0.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00107 | 172.2% | 0.1844% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00142 | 119.6% | 0.1695% | 0.3% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | 0.00300 | -55.6% | -0.1668% | -0.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00126 | 130.0% | -0.1645% | -0.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00153 | 96.0% | -0.1473% | -0.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00161 | 91.1% | -0.1467% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.50

- Top 1% of name-days: 12% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.55 (return a year 3.73% against 3.68%).
- Against the market: long side 1.54% a year (Sharpe 1.11), short side 2.14% (Sharpe 1.59; positive = its names lagged the market); long share 42%. Raw: long 9.42%, short -5.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 2.35% | 2.01 | 0.34 |
| mid | 21% | 0.78% | 0.66 | 0.34 |
| high | 15% | 0.55% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.055% | -1.5% | 1986 |
| PCG@2004-01-02 | PCG | -0.039% | -1.0% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.037% | 1.0% | 1691 |
| PENN@2004-01-02 | PENN | -0.035% | -1.0% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.033% | 0.9% | 778 |
| BAS@2005-12-09 | BAS | -0.032% | -0.9% | 1164 |
| CWEI@2004-01-02 |  | -0.032% | -0.9% | 1337 |
| INCY@2004-01-02 | INCY | -0.030% | -0.8% | 2517 |
| PETS@2004-01-23 | PETS | 0.029% | 0.8% | 2517 |
| IRBT@2005-11-09 | IRBT | 0.029% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00103 | 230.9% | -0.2384% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00189 | 108.0% | 0.2038% | 0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00110 | 172.2% | 0.1899% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00125 | 151.2% | -0.1891% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1809% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00098 | 168.1% | -0.1646% | -0.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00121 | 114.4% | 0.1384% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00113 | 119.6% | 0.1352% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00069 | 193.5% | 0.1339% | 0.4% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00137 | 92.4% | -0.1267% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.15 | 0.63 | 0.83 |

## Trials

Trials in this window, every evaluation counted: **78,759**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
