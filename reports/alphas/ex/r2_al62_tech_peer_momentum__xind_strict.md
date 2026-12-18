# r2_al62_tech_peer_momentum__xind_strict

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, peers outside own 2-digit SIC; patents matched by exact name only (catalogue D7).

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.12** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.05 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.01 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -33% / 14% / 80% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.46 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.39 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 5.5% |
| cost-model cost a year | 2.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.06% / -1.69% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 20% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | -0.04 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.11 | -0.13 |
| residual Sharpe after momentum and reversal | 0.05 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | -0.15 |
| rank IC x 100 | -0.06 | -0.09 |
| IC t-stat | -0.46 | -0.66 |
| P&L t-stat, gross, unsmoothed | -0.39 | -0.45 |
| Sharpe, gross, best-net half-life | 0.12 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.29 |
| best-net half-life | 40 | 40 |
| style R² | 0.10 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.12 | **0.05** | 0.21 | -0.04 | 0.09 |
| unsmoothed (h0) | -0.11 | -0.03 | 0.04 | -0.12 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.08 | 0.02 | -0.02 | -0.00 | 0.28 | 0.04 | 0.10 | 0.08 | -0.11 | -0.13 | -0.14 | -0.10 | 0.08 | 0.10 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.50 | -0.11 | -4.62% | 4.02% | 31.9% |
| 2 | -1.00 | -0.30 | -3.05% | 1.88% | 14.9% |
| 5 | -0.78 | -0.26 | -2.39% | 1.35% | 10.7% |
| 10 | -0.52 | -0.08 | -1.58% | 1.08% | 8.6% |
| 20 | -0.31 | 0.05 | -0.95% | 0.86% | 6.8% |
| 40 | -0.18 | 0.12 | -0.57% | 0.69% | 5.5% |
| 60 | -0.23 | 0.04 | -0.73% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.16 | -0.14 | -0.16 | -0.17 | -0.21 | -0.18 | -0.13 | -0.12 | -0.14 | -0.10 | -0.10 | -0.02 | 0.06 | 0.03 | -0.01 | 0.06 | 0.11 | 0.14 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -0.04 | -0.32 | -0.28 | -1.85 | -0.04 | -0.32 |
| 2013 | 0.44 | 1.17 | 0.81 | 1.01 | -0.68 | 1.17 | 0.81 |
| 2014 | 0.34 | -0.13 | -0.52 | 1.03 | -0.54 | -0.13 | -0.52 |
| 2015 | -0.24 | 1.44 | 1.18 | -0.26 | -1.58 | 1.44 | 1.18 |
| 2016 | -0.59 | -0.91 | -1.27 | -0.93 | -2.41 | -0.91 | -1.27 |
| 2017 | -0.13 | -0.08 | -0.42 | -0.74 | -2.17 | -0.08 | -0.42 |
| 2018 | 0.33 | -0.59 | -0.89 | 0.39 | -1.08 | -0.59 | -0.89 |
| 2019 | -0.28 | 0.15 | -0.17 | 0.04 | -1.48 | 0.15 | -0.17 |
| 2020 | -0.22 | 0.17 | -0.05 | -0.01 | -1.01 | 0.17 | -0.05 |
| 2021 | -0.15 | -0.01 | -0.29 | -1.03 | -2.40 | -0.01 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.12

- Top 1% of name-days: -33% of the gross P&L (14% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against 0.38%).
- Against the market: long side 2.06% a year (Sharpe 0.58), short side -1.69% (Sharpe -0.57; positive = its names lagged the market); long share 554%. Raw: long 9.93%, short -9.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.02% | 0.01 | 0.32 |
| mid | -13% | -0.05% | -0.02 | 0.33 |
| high | 109% | 0.41% | 0.27 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.191% | 50.8% | 898 |
| QDEL@2004-01-02 | QDEL | -0.163% | -43.4% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.155% | 41.2% | 1122 |
| SPWRA@2008-09-30 | SPWR | 0.125% | 33.3% | 2331 |
| GERN@2004-01-02 | GERN | -0.120% | -31.9% | 81 |
| GPRO@2014-06-26 | GPRO | 0.114% | 30.2% | 1244 |
| CARA@2014-01-31 | CARA | -0.104% | -27.6% | 722 |
| EPZM@2013-05-31 | EPZM | 0.099% | 26.4% | 1697 |
| ZGNX@2010-11-23 | ZGNX | 0.099% | 26.3% | 879 |
| SGMS@2004-01-02 | SGMS | -0.097% | -25.8% | 1757 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00946 | 199.7% | 1.8893% | 50.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00595 | 230.9% | 1.3733% | 36.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.01328 | 68.6% | 0.9113% | 24.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00668 | 130.4% | -0.8709% | -23.2% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.01284 | -62.9% | -0.8077% | -21.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00388 | 140.1% | -0.5440% | -14.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00672 | 74.1% | 0.4980% | 13.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00253 | 193.5% | 0.4888% | 13.0% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00615 | 72.9% | 0.4481% | 11.9% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.01290 | 34.5% | -0.4445% | -11.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 141% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.25% against -0.35%).
- Against the market: long side 1.33% a year (Sharpe 0.41), short side -1.65% (Sharpe -0.53; positive = its names lagged the market); long share -425%. Raw: long 9.17%, short -9.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | -0.39% | -0.22 | 0.32 |
| mid | 149% | -0.52% | -0.30 | 0.33 |
| high | -160% | 0.56% | 0.40 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.151% | -43.2% | 627 |
| SGMS@2004-01-02 | SGMS | -0.147% | 42.0% | 1677 |
| IPGP@2006-12-13 | IPGP | 0.147% | -41.8% | 2432 |
| TASR@2004-01-02 | AXON | 0.140% | -39.9% | 1680 |
| SGMO@2004-01-02 | SGMO | -0.129% | 36.8% | 1871 |
| QDEL@2004-01-02 | QDEL | -0.120% | 34.3% | 2495 |
| AVAN@2008-04-07 | CLDX | -0.111% | 31.7% | 625 |
| PTCT@2013-06-20 | PTCT | 0.106% | -30.3% | 1826 |
| AMCC@2004-01-02 |  | -0.103% | 29.5% | 1279 |
| GTI@2004-01-02 |  | 0.100% | -28.5% | 712 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00716 | 168.1% | 1.2031% | -34.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00448 | 172.2% | -0.7723% | 22.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00251 | 193.5% | 0.4855% | -13.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00489 | 87.7% | -0.4286% | 12.2% |  |
| 2020-12-09 | MTSC@2004-01-02 | MTSC | -0.00811 | 51.8% | -0.4206% | 12.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00205 | 199.7% | 0.4092% | -11.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00177 | 230.9% | 0.4090% | -11.7% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | 0.00709 | -57.4% | -0.4067% | 11.6% |  |
| 2012-01-27 | SOAw@2007-12-20 | SOA | -0.00973 | 41.1% | -0.3993% | 11.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00484 | 82.2% | -0.3974% | 11.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.17 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **58,634**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
