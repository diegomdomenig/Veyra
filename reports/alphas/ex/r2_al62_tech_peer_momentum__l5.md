# r2_al62_tech_peer_momentum__l5

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 5 sessions, all peers.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.23 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.27 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -37% / 15% / 36% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 8.8% |
| cost-model cost a year | 3.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.68% / -0.86% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | -0.07 |
| residual Sharpe after momentum and reversal | 0.23 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.07 |
| rank IC x 100 | -0.02 | -0.06 |
| IC t-stat | -0.15 | -0.43 |
| P&L t-stat, gross, unsmoothed | -0.19 | -0.23 |
| Sharpe, gross, best-net half-life | 0.27 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.23** | 0.20 | -0.06 | 0.10 |
| unsmoothed (h0) | -0.06 | 0.23 | -0.02 | -0.23 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | 0.09 | -0.01 | 0.03 | -0.03 | 0.30 | 0.06 | 0.14 | 0.06 | -0.15 | -0.15 | -0.16 | -0.17 | 0.13 | 0.12 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.15 | -0.06 | -7.98% | 7.58% | 60.2% |
| 2 | -2.00 | -0.22 | -5.02% | 4.20% | 33.4% |
| 5 | -1.47 | -0.20 | -3.78% | 3.01% | 23.9% |
| 10 | -1.00 | -0.06 | -2.66% | 2.26% | 18.0% |
| 20 | -0.59 | 0.11 | -1.63% | 1.69% | 13.4% |
| 40 | -0.28 | 0.24 | -0.82% | 1.28% | 10.1% |
| 60 | -0.17 | 0.27 | -0.53% | 1.10% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.09 | -0.05 | -0.00 | -0.03 | -0.02 | -0.04 | -0.12 | -0.12 | -0.13 | -0.09 | -0.06 | 0.05 | 0.07 | 0.14 | 0.02 | 0.05 | -0.13 | -0.19 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -0.28 | -0.72 | -0.07 | -3.96 | -0.28 | -0.72 |
| 2013 | -0.24 | 2.34 | 1.80 | 0.68 | -3.64 | 2.34 | 1.80 |
| 2014 | 0.47 | 0.62 | 0.22 | 1.47 | -2.03 | 0.62 | 0.22 |
| 2015 | 0.03 | 0.96 | 0.60 | 0.68 | -2.54 | 0.96 | 0.60 |
| 2016 | 0.07 | -1.93 | -2.47 | 0.44 | -2.49 | -1.93 | -2.47 |
| 2017 | 0.19 | -0.62 | -1.15 | -0.24 | -3.49 | -0.62 | -1.15 |
| 2018 | -0.32 | 0.63 | 0.16 | -0.89 | -4.30 | 0.63 | 0.16 |
| 2019 | 0.29 | 0.11 | -0.46 | 1.54 | -1.55 | 0.11 | -0.46 |
| 2020 | -0.34 | 0.31 | -0.03 | -1.69 | -3.81 | 0.31 | -0.03 |
| 2021 | -0.37 | 0.71 | 0.27 | -1.31 | -4.23 | 0.71 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: -37% of the gross P&L (15% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.74% against 0.83%).
- Against the market: long side 1.68% a year (Sharpe 0.52), short side -0.86% (Sharpe -0.32; positive = its names lagged the market); long share 205%. Raw: long 9.55%, short -8.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.37% | 0.24 | 0.27 |
| mid | -27% | -0.22% | -0.12 | 0.30 |
| high | 82% | 0.68% | 0.47 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.211% | 25.5% | 1911 |
| AVII@2004-01-02 | SRPT | -0.176% | -21.3% | 2328 |
| TROX@2012-06-18 | TROX | 0.133% | 16.1% | 1342 |
| SPWRA@2008-09-30 | SPWR | 0.123% | 14.9% | 2331 |
| TDSC@2004-01-02 | DDD | 0.093% | 11.3% | 2434 |
| CARA@2014-01-31 | CARA | -0.091% | -11.0% | 802 |
| CGEN@2004-01-02 | CGEN | 0.087% | 10.6% | 421 |
| GERN@2004-01-02 | GERN | -0.081% | -9.8% | 81 |
| NPTN@2011-02-02 | NPTN | -0.081% | -9.8% | 1261 |
| HUN@2005-02-11 | HUN | 0.079% | 9.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01243 | 199.7% | -2.4822% | -30.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00804 | 295.4% | 2.3748% | 28.8% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | -0.03271 | 30.8% | -1.0066% | -12.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00418 | 230.9% | 0.9661% | 11.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.01359 | -48.4% | -0.6584% | -8.0% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00678 | 72.7% | -0.4926% | -6.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00519 | 86.9% | 0.4506% | 5.5% |  |
| 2017-08-04 | PI@2016-07-21 | PI | 0.02062 | -21.7% | -0.4476% | -5.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00150 | 281.1% | -0.4230% | -5.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00212 | 193.5% | 0.4097% | 5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: -159% of the gross P&L (12% of the absolute contributions); top 10 names: 259%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.29% against -0.14%).
- Against the market: long side 1.45% a year (Sharpe 0.53), short side -1.59% (Sharpe -0.59; positive = its names lagged the market); long share -1059%. Raw: long 9.31%, short -9.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -333% | 0.48% | 0.39 | 0.25 |
| mid | 138% | -0.20% | -0.15 | 0.30 |
| high | 295% | -0.43% | -0.34 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.120% | -82.6% | 1742 |
| PTLA@2013-05-22 |  | -0.090% | 62.1% | 1446 |
| JUNO@2014-12-19 |  | -0.079% | 54.4% | 545 |
| SSYS@2004-01-02 | SSYS | -0.075% | 51.6% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.069% | 47.8% | 1826 |
| SABR@2014-04-17 | SABR | -0.067% | 46.3% | 1050 |
| ICPT@2012-10-11 | ICPT | 0.065% | -44.8% | 2014 |
| WATT@2014-03-28 | WATT | -0.061% | 42.4% | 669 |
| KMRT@2004-01-02 | SHLD | -0.060% | 41.6% | 357 |
| TSLA@2010-06-29 | TSLA | -0.059% | 40.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00377 | 281.1% | 1.0606% | -73.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00357 | 199.7% | -0.7133% | 49.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00404 | 168.1% | -0.6799% | 47.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00251 | 230.9% | 0.5790% | -40.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00359 | 120.1% | 0.4310% | -29.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00295 | 130.0% | -0.3835% | 26.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00123 | 295.4% | 0.3646% | -25.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00273 | 130.4% | 0.3558% | -24.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00172 | 193.5% | 0.3334% | -23.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00177 | 172.2% | 0.3054% | -21.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.14 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **53,342**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
