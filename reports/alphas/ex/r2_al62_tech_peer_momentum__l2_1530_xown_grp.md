# r2_al62_tech_peer_momentum__l2_1530_xown_grp

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 2 sessions ending at 15:30 of t (row t-1 plus the partial day), similarity on CPC groups, all peers, residual on own.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.11** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.07 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.03 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 14% / 143% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.47 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -1.73 |
| annual return, net of 5 bps | -3.48% |
| daily turnover | 15.5% |
| cost-model cost a year | 9.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.98% / -3.26% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.11 | -0.08 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.25 | -0.19 |
| residual Sharpe after momentum and reversal | -0.07 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.06 |
| rank IC x 100 | 0.15 | 0.20 |
| IC t-stat | 1.16 | 1.47 |
| P&L t-stat, gross, unsmoothed | -0.85 | -0.63 |
| Sharpe, gross, best-net half-life | -0.20 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.54 |
| best-net half-life | 60 | 40 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.11 | **-0.07** | -0.05 | -0.03 | 0.00 |
| unsmoothed (h0) | -0.25 | -0.22 | -0.04 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.05 | -0.01 | -0.00 | 0.02 | -0.02 | -0.02 | 0.00 | 0.03 | -0.05 | -0.05 | -0.03 | -0.03 | -0.03 | 0.03 | 0.02 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.98 | -0.25 | -13.41% | 12.30% | 97.6% |
| 2 | -2.32 | -0.21 | -8.29% | 7.28% | 57.8% |
| 5 | -1.47 | -0.11 | -5.75% | 5.05% | 40.1% |
| 10 | -1.05 | -0.14 | -4.64% | 3.76% | 29.9% |
| 20 | -0.72 | -0.13 | -3.76% | 2.84% | 22.5% |
| 40 | -0.55 | -0.15 | -3.36% | 2.21% | 17.5% |
| 60 | -0.55 | -0.20 | -3.48% | 1.95% | 15.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | -0.17 | -0.06 | -0.05 | 0.02 | 0.03 | 0.20 | 0.05 | 0.06 | 0.03 | 0.07 | 0.23 | -0.06 | -0.08 | -0.10 | -0.10 | -0.01 | 0.13 | 0.00 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | -0.98 | -1.74 | -0.70 | -3.37 | -1.00 | -1.15 |
| 2013 | 0.84 | 0.34 | -1.35 | 1.35 | -3.39 | 0.05 | -0.63 |
| 2014 | -0.46 | 0.37 | -1.45 | -1.40 | -5.39 | 0.53 | -0.14 |
| 2015 | -0.83 | -1.13 | -2.93 | -2.50 | -6.88 | -0.87 | -1.37 |
| 2016 | 0.69 | -0.66 | -2.29 | 0.18 | -3.69 | -0.34 | -0.96 |
| 2017 | 0.75 | -0.10 | -1.92 | 1.46 | -2.55 | -0.30 | -0.93 |
| 2018 | 0.08 | 1.75 | 0.13 | 0.42 | -3.65 | 0.89 | 0.33 |
| 2019 | -0.39 | -1.26 | -2.74 | -0.80 | -4.69 | 0.47 | -0.15 |
| 2020 | 0.13 | 1.23 | 0.02 | 0.15 | -3.23 | 0.98 | 0.48 |
| 2021 | 0.21 | -0.07 | -1.67 | -0.41 | -4.08 | -0.52 | -1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.11

- Top 1% of name-days: 25% of the gross P&L (14% of the absolute contributions); top 10 names: 143%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.11% against -0.45%).
- Against the market: long side 2.51% a year (Sharpe 0.54), short side -2.96% (Sharpe -0.59; positive = its names lagged the market); long share -557%. Raw: long 10.36%, short -10.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 201% | -0.90% | -0.47 | 0.20 |
| mid | 90% | -0.40% | -0.13 | 0.27 |
| high | -190% | 0.85% | 0.42 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.654% | 145.8% | 1592 |
| MGNX@2013-10-10 | MGNX | 0.284% | -63.4% | 1742 |
| EXEL@2004-01-02 | EXEL | 0.190% | -42.4% | 1533 |
| INHX@2004-06-04 |  | -0.167% | 37.3% | 40 |
| ACAD@2004-05-27 | ACAD | -0.160% | 35.7% | 1971 |
| ARWR@2004-09-03 | ARWR | 0.159% | -35.4% | 1020 |
| VNDA@2006-04-12 | VNDA | -0.153% | 34.1% | 1469 |
| XLRN@2013-09-19 |  | 0.152% | -33.9% | 1741 |
| ITCI@2014-01-31 | ITCI | -0.148% | 33.0% | 1595 |
| MU@2004-01-02 | MU | -0.146% | 32.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.03332 | 199.7% | -6.6548% | 148.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00749 | 230.9% | 1.7302% | -38.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.01075 | 140.1% | -1.5059% | 33.6% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.01352 | -63.6% | -0.8598% | 19.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00415 | 193.5% | 0.8037% | -17.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00285 | 281.1% | -0.8020% | 17.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00799 | 97.6% | 0.7805% | -17.4% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.01243 | 57.2% | 0.7108% | -15.9% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00887 | 78.7% | -0.6979% | 15.6% |  |
| 2018-01-04 | INSY@2013-05-02 | INSY | 0.02451 | -26.3% | -0.6447% | 14.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: 188% of the gross P&L (13% of the absolute contributions); top 10 names: 130%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.25% against -0.86%).
- Against the market: long side 2.44% a year (Sharpe 0.55), short side -3.30% (Sharpe -0.70; positive = its names lagged the market); long share -284%. Raw: long 10.31%, short -11.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 229% | -1.96% | -1.06 | 0.20 |
| mid | 21% | -0.18% | -0.08 | 0.27 |
| high | -150% | 1.28% | 0.66 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.660% | 76.9% | 1552 |
| RIMM@2004-01-02 | BB | -0.216% | 25.2% | 2307 |
| BMRN@2004-01-02 | BMRN | 0.191% | -22.3% | 2517 |
| ACAD@2004-05-27 | ACAD | -0.163% | 19.0% | 1951 |
| OMER@2009-10-08 | OMER | 0.161% | -18.8% | 1742 |
| ANAC@2010-11-24 |  | -0.150% | 17.4% | 565 |
| ITCI@2014-01-31 | ITCI | -0.144% | 16.8% | 1595 |
| MYGN@2004-01-02 | MYGN | -0.139% | 16.2% | 2115 |
| ALNY@2004-05-28 | ALNY | 0.133% | -15.5% | 2207 |
| SWIR@2004-01-02 | SWIR | -0.131% | 15.3% | 1051 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.02025 | 199.7% | -4.0439% | 47.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00383 | 281.1% | -1.0759% | 12.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00569 | 140.1% | -0.7978% | 9.3% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.01372 | 57.2% | 0.7849% | -9.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.01081 | 64.9% | 0.7010% | -8.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00666 | 101.1% | -0.6729% | 7.9% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00882 | -73.9% | 0.6518% | -7.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00498 | 130.4% | -0.6496% | 7.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00423 | 145.0% | 0.6127% | -7.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00265 | 230.9% | -0.6120% | 7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | 0.11 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **57,346**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
