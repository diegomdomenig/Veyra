# r2_xs19_ea_drift_short_response__disagree_rev_hold63

As __disagree_rev, held flat 63 sessions.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.80 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 17% / 9% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 4.61 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0071 / 5.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.39 |
| annual return, net of 5 bps | 1.59% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.12% / 0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.56 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.63 | 0.50 |
| residual Sharpe after momentum and reversal | 0.59 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.59 |
| rank IC x 100 | 0.33 | 0.38 |
| IC t-stat | 4.61 | 4.58 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.56 |
| Sharpe, gross, best-net half-life | 0.73 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.73 | **0.59** | 0.43 | 0.04 | 0.43 |
| unsmoothed (h0) | 0.63 | 0.44 | 0.46 | 0.06 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.26 | 0.05 | -0.07 | 0.12 | 0.60 | -0.06 | 0.54 | 0.01 | -0.44 | -0.42 | -0.32 | -0.34 | 0.54 | 0.68 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 0.63 | 0.80% | 1.02% | 8.1% |
| 2 | 0.39 | 0.69 | 1.25% | 0.72% | 5.7% |
| 5 | 0.45 | 0.71 | 1.42% | 0.59% | 4.7% |
| 10 | 0.48 | 0.72 | 1.48% | 0.50% | 4.0% |
| 20 | 0.50 | 0.72 | 1.51% | 0.42% | 3.3% |
| 40 | 0.52 | 0.72 | 1.55% | 0.35% | 2.8% |
| 60 | 0.54 | 0.73 | 1.59% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.34 | 0.34 | 0.33 | 0.33 | 0.33 | 0.30 | 0.30 | 0.27 | 0.26 | 0.23 | 0.25 | 0.24 | 0.23 | 0.24 | 0.25 | 0.26 | 0.27 | 0.25 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.91 | 0.64 | 1.05 | 0.48 | 0.91 | 0.64 |
| 2013 | -0.15 | -1.31 | -1.67 | -1.08 | -1.70 | -1.31 | -1.67 |
| 2014 | 0.20 | 1.47 | 1.18 | 2.40 | 1.73 | 1.47 | 1.18 |
| 2015 | 0.39 | 1.17 | 0.95 | 1.03 | 0.64 | 1.17 | 0.95 |
| 2016 | 0.08 | -1.47 | -1.67 | -1.43 | -1.79 | -1.47 | -1.67 |
| 2017 | 0.86 | 2.65 | 2.42 | 3.96 | 3.42 | 2.65 | 2.42 |
| 2018 | 0.31 | 2.14 | 1.93 | 1.10 | 0.50 | 2.14 | 1.93 |
| 2019 | 0.23 | -0.40 | -0.61 | -0.71 | -1.11 | -0.40 | -0.61 |
| 2020 | 0.55 | 1.55 | 1.41 | 1.10 | 0.87 | 1.55 | 1.41 |
| 2021 | 0.68 | 0.37 | 0.22 | 0.10 | -0.20 | 0.37 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.73

- Top 1% of name-days: -8% of the gross P&L (17% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.34% against 2.16%).
- Against the market: long side 2.12% a year (Sharpe 0.86), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 99%. Raw: long 9.99%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.14% | 0.12 | 0.28 |
| mid | 63% | 1.37% | 0.91 | 0.33 |
| high | 30% | 0.66% | 0.42 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.197% | -9.1% | 2256 |
| FTNT@2009-11-18 | FTNT | 0.112% | 5.2% | 2371 |
| HUBS@2014-10-09 | HUBS | 0.082% | 3.8% | 1480 |
| ANGI@2011-11-17 | ANGI | -0.075% | -3.5% | 1916 |
| TTD@2016-09-21 | TTD | 0.075% | 3.5% | 1038 |
| SKUL@2011-07-20 | SKUL | -0.074% | -3.4% | 813 |
| VEEV@2013-10-16 | VEEV | 0.069% | 3.2% | 1658 |
| EPAM@2012-02-08 | EPAM | 0.067% | 3.1% | 1929 |
| DXCM@2005-04-14 | DXCM | 0.067% | 3.1% | 2429 |
| DVAX@2004-02-19 | DVAX | 0.067% | 3.1% | 947 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00498 | 103.9% | -0.5180% | -2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00343 | 134.8% | -0.4631% | -2.1% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00534 | -69.4% | -0.3702% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00337 | 92.7% | -0.3127% | -1.5% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.00583 | -50.7% | -0.2957% | -1.4% |  |
| 2018-05-11 | TTD@2016-09-21 | TTD | 0.00582 | 43.4% | 0.2525% | 1.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00360 | 67.9% | -0.2440% | -1.1% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00377 | -60.0% | 0.2264% | 1.0% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.00426 | 52.7% | -0.2247% | -1.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00256 | 85.3% | 0.2183% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: -13% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.23% against 2.07%).
- Against the market: long side 1.91% a year (Sharpe 0.70), short side 0.14% (Sharpe 0.09; positive = its names lagged the market); long share 93%. Raw: long 9.78%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.19% | -0.14 | 0.28 |
| mid | 89% | 1.85% | 1.06 | 0.34 |
| high | 20% | 0.41% | 0.23 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.262% | -12.7% | 1184 |
| FTNT@2009-11-18 | FTNT | 0.136% | 6.6% | 1471 |
| IMMU@2004-01-02 |  | 0.079% | 3.8% | 527 |
| ABMD@2004-01-02 | ABMD | 0.076% | 3.7% | 1149 |
| NFLX@2004-01-02 | NFLX | 0.075% | 3.6% | 1401 |
| SPLK@2012-04-19 | SPLK | 0.073% | 3.5% | 1414 |
| SQ@2015-11-19 | SQ | 0.072% | 3.5% | 625 |
| PLCM@2004-01-02 |  | -0.072% | -3.5% | 602 |
| ANGI@2011-11-17 | ANGI | -0.071% | -3.4% | 1090 |
| ULTI@2004-01-02 | ULTI | 0.069% | 3.3% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00860 | 103.9% | -0.8936% | -4.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00831 | 98.0% | 0.8141% | 3.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00518 | 134.8% | -0.6991% | -3.4% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00758 | -69.4% | -0.5256% | -2.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00512 | 92.7% | -0.4751% | -2.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00552 | 85.3% | 0.4710% | 2.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00606 | 67.9% | -0.4115% | -2.0% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.00715 | -50.7% | -0.3627% | -1.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00601 | -60.0% | 0.3608% | 1.7% |  |
| 2018-05-11 | TTD@2016-09-21 | TTD | 0.00790 | 43.4% | 0.3430% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.48 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **35,898**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
