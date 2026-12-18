# r2_al62_tech_peer_momentum__strict

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, all peers; patents matched by exact name only (catalogue D7).

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.04 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.06 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -138% / 13% / 128% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.71 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.76% / -1.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.19 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.09 | -0.21 |
| residual Sharpe after momentum and reversal | -0.04 | -0.25 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.34 |
| rank IC x 100 | -0.10 | -0.21 |
| IC t-stat | -0.71 | -1.37 |
| P&L t-stat, gross, unsmoothed | -0.30 | -0.73 |
| Sharpe, gross, best-net half-life | 0.05 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.07 | **-0.04** | 0.20 | -0.01 | 0.08 |
| unsmoothed (h0) | -0.09 | 0.02 | 0.02 | -0.13 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.13 | -0.03 | 0.03 | 0.02 | 0.29 | 0.00 | 0.11 | 0.06 | -0.14 | -0.16 | -0.16 | -0.16 | 0.12 | 0.12 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.42 | -0.09 | -4.44% | 3.91% | 31.1% |
| 2 | -0.90 | -0.23 | -2.79% | 1.83% | 14.5% |
| 5 | -0.73 | -0.21 | -2.23% | 1.33% | 10.6% |
| 10 | -0.53 | -0.10 | -1.63% | 1.06% | 8.4% |
| 20 | -0.37 | -0.02 | -1.15% | 0.85% | 6.7% |
| 40 | -0.23 | 0.07 | -0.73% | 0.69% | 5.5% |
| 60 | -0.22 | 0.05 | -0.71% | 0.62% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.18 | -0.16 | -0.16 | -0.20 | -0.19 | -0.14 | -0.12 | -0.12 | -0.15 | -0.14 | -0.10 | -0.02 | 0.07 | 0.07 | 0.08 | 0.07 | 0.12 | 0.20 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.43 | -0.79 | 0.17 | -1.45 | -0.32 | -0.65 |
| 2013 | 0.34 | 1.13 | 0.79 | 1.29 | -0.42 | 1.13 | 0.81 |
| 2014 | 0.42 | -0.78 | -1.14 | 0.99 | -0.52 | -1.37 | -1.71 |
| 2015 | 0.05 | 1.37 | 1.12 | -0.14 | -1.36 | 1.75 | 1.52 |
| 2016 | -0.74 | -1.37 | -1.72 | -1.32 | -2.59 | -1.92 | -2.25 |
| 2017 | -0.45 | -1.03 | -1.37 | -0.79 | -2.26 | -0.88 | -1.20 |
| 2018 | 0.37 | 0.43 | 0.14 | 0.66 | -0.69 | 0.48 | 0.20 |
| 2019 | -0.90 | -0.27 | -0.61 | -1.07 | -2.48 | -0.36 | -0.67 |
| 2020 | -0.27 | 0.49 | 0.27 | 0.18 | -0.83 | 0.33 | 0.12 |
| 2021 | 0.01 | 0.53 | 0.25 | -0.40 | -1.68 | 0.78 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.07

- Top 1% of name-days: -138% of the gross P&L (13% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.19% against 0.21%).
- Against the market: long side 1.81% a year (Sharpe 0.51), short side -1.60% (Sharpe -0.55; positive = its names lagged the market); long share 884%. Raw: long 9.68%, short -9.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -74% | -0.16% | -0.08 | 0.33 |
| mid | -153% | -0.33% | -0.17 | 0.34 |
| high | 327% | 0.70% | 0.47 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.175% | 82.1% | 1342 |
| UBNT@2011-10-14 | UI | -0.135% | -63.1% | 2184 |
| SPWRA@2008-09-30 | SPWR | 0.128% | 60.1% | 2331 |
| WATT@2014-03-28 | WATT | 0.126% | 59.1% | 669 |
| INGN@2014-02-14 | INGN | -0.122% | -57.1% | 960 |
| INHX@2004-06-04 |  | 0.109% | 51.1% | 40 |
| QDEL@2004-01-02 | QDEL | -0.103% | -48.1% | 2517 |
| PACB@2010-10-27 | PACB | -0.102% | -47.6% | 881 |
| TDSC@2004-01-02 | DDD | 0.100% | 47.1% | 2434 |
| MGNX@2013-10-10 | MGNX | 0.096% | 44.8% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00577 | 230.9% | 1.3317% | 62.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00755 | 168.1% | 1.2696% | 59.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00772 | 140.1% | 1.0815% | 50.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00682 | 76.3% | 0.5210% | 24.4% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00656 | 72.7% | -0.4770% | -22.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00543 | 86.9% | 0.4714% | 22.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00458 | 91.1% | -0.4168% | -19.6% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00481 | 82.2% | -0.3955% | -18.6% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.00918 | 43.1% | 0.3955% | 18.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00390 | 101.1% | -0.3940% | -18.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: -125% of the gross P&L (12% of the absolute contributions); top 10 names: -68%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.43% against -0.28%).
- Against the market: long side 1.09% a year (Sharpe 0.33), short side -1.34% (Sharpe -0.42; positive = its names lagged the market); long share -438%. Raw: long 8.93%, short -9.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | -0.29% | -0.17 | 0.32 |
| mid | 250% | -0.70% | -0.39 | 0.34 |
| high | -255% | 0.71% | 0.51 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.154% | 55.1% | 1677 |
| EDIT@2016-02-03 | EDIT | 0.151% | -54.2% | 735 |
| FNSR@2004-01-02 |  | 0.139% | -49.8% | 1949 |
| FLDM@2011-02-10 | FLDM | -0.132% | 47.3% | 881 |
| TASR@2004-01-02 | AXON | 0.104% | -37.3% | 1845 |
| PTLA@2013-05-22 |  | -0.104% | 37.3% | 1446 |
| UBNT@2011-10-14 | UI | -0.097% | 34.8% | 2184 |
| ITRI@2004-01-02 | ITRI | 0.096% | -34.4% | 2517 |
| PLT@2004-01-02 | POLY | 0.095% | -34.0% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.092% | -32.9% | 1847 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00334 | 230.9% | 0.7701% | -27.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00433 | 168.1% | 0.7275% | -26.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00436 | 130.0% | -0.5666% | 20.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00325 | 170.8% | 0.5556% | -19.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00259 | 193.5% | 0.5009% | -18.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00345 | 140.1% | 0.4837% | -17.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00533 | 87.7% | -0.4678% | 16.8% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00547 | 82.2% | -0.4499% | 16.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00586 | 76.3% | 0.4470% | -16.0% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00534 | 78.7% | -0.4200% | 15.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.29 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **58,564**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
