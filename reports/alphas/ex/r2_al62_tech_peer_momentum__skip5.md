# r2_al62_tech_peer_momentum__skip5

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; rows t-21 .. t-6 (the latest week left out), all peers.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 14% / 36% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.31 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.41% / -0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.46 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.00 |
| residual Sharpe after momentum and reversal | 0.59 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.36 |
| rank IC x 100 | -0.04 | -0.09 |
| IC t-stat | -0.31 | -0.69 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.01 |
| Sharpe, gross, best-net half-life | 0.67 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.67 | **0.59** | 0.27 | -0.02 | 0.18 |
| unsmoothed (h0) | 0.15 | 0.13 | 0.06 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | 0.15 | -0.02 | 0.03 | 0.00 | 0.39 | 0.03 | 0.17 | 0.10 | -0.19 | -0.20 | -0.24 | -0.20 | 0.19 | 0.21 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.70 | 0.15 | -4.23% | 4.35% | 34.5% |
| 2 | -0.91 | 0.01 | -2.29% | 2.08% | 16.5% |
| 5 | -0.63 | 0.06 | -1.62% | 1.52% | 12.1% |
| 10 | -0.27 | 0.28 | -0.72% | 1.20% | 9.5% |
| 20 | 0.08 | 0.52 | 0.23% | 0.94% | 7.5% |
| 40 | 0.30 | 0.65 | 0.85% | 0.74% | 5.9% |
| 60 | 0.36 | 0.67 | 1.03% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.09 | -0.11 | -0.10 | -0.11 | -0.10 | -0.07 | -0.08 | -0.02 | -0.00 | -0.00 | 0.07 | 0.09 | 0.17 | 0.19 | 0.21 | 0.17 | 0.21 | 0.37 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.45 | 0.10 | -0.12 | -2.36 | 0.45 | 0.10 |
| 2013 | 0.33 | 2.59 | 2.22 | 2.00 | -0.41 | 2.59 | 2.22 |
| 2014 | 0.27 | 0.34 | 0.01 | 0.93 | -0.96 | 0.34 | 0.01 |
| 2015 | -0.02 | 1.04 | 0.79 | -0.30 | -1.98 | 1.04 | 0.79 |
| 2016 | -0.95 | -1.30 | -1.69 | -2.66 | -4.42 | -1.30 | -1.69 |
| 2017 | -0.01 | 0.26 | -0.10 | 0.61 | -1.36 | 0.26 | -0.10 |
| 2018 | 0.65 | 1.16 | 0.84 | 1.25 | -0.74 | 1.16 | 0.84 |
| 2019 | -0.53 | 0.16 | -0.24 | -0.48 | -2.50 | 0.16 | -0.24 |
| 2020 | -0.19 | 0.85 | 0.62 | 0.46 | -0.87 | 0.85 | 0.62 |
| 2021 | 0.10 | 1.20 | 0.92 | 0.36 | -1.62 | 1.20 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.67

- Top 1% of name-days: 63% of the gross P&L (14% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.57% against 1.94%).
- Against the market: long side 2.41% a year (Sharpe 0.74), short side -0.49% (Sharpe -0.20; positive = its names lagged the market); long share 126%. Raw: long 10.28%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.17% | 0.83 | 0.27 |
| mid | -4% | -0.08% | -0.05 | 0.30 |
| high | 44% | 0.84% | 0.61 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.143% | 7.4% | 1342 |
| SPWRA@2008-09-30 | SPWR | 0.130% | 6.7% | 2331 |
| PBYI@2012-10-19 | PBYI | 0.120% | 6.2% | 1911 |
| MODI@2004-01-02 | MOD | 0.112% | 5.8% | 2025 |
| DVAX@2004-02-19 | DVAX | -0.105% | -5.4% | 1029 |
| IDIX@2004-07-22 |  | 0.101% | 5.2% | 229 |
| INHX@2004-06-04 |  | 0.092% | 4.7% | 40 |
| TDSC@2004-01-02 | DDD | 0.090% | 4.6% | 2434 |
| MRNA@2018-12-07 | MRNA | 0.089% | 4.6% | 525 |
| ARVN@2018-09-27 | ARVN | -0.083% | -4.3% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00405 | 295.4% | 1.1961% | 6.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00430 | 230.9% | 0.9920% | 5.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00624 | 140.1% | 0.8748% | 4.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00317 | 199.7% | 0.6334% | 3.3% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00782 | 72.7% | -0.5682% | -2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00334 | 168.1% | 0.5616% | 2.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00426 | 120.1% | -0.5115% | -2.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00467 | 95.1% | -0.4443% | -2.3% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00585 | -69.4% | 0.4057% | 2.1% |  |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | 0.01076 | 37.0% | 0.3984% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: 251% of the gross P&L (12% of the absolute contributions); top 10 names: 171%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.08% against 0.36%).
- Against the market: long side 1.65% a year (Sharpe 0.59), short side -1.27% (Sharpe -0.49; positive = its names lagged the market); long share 439%. Raw: long 9.49%, short -9.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | -0.13% | -0.11 | 0.25 |
| mid | 72% | 0.26% | 0.20 | 0.30 |
| high | 64% | 0.23% | 0.19 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.164% | 45.1% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.156% | 42.8% | 2014 |
| SGMS@2004-01-02 | SGMS | -0.107% | -29.5% | 2517 |
| VRX@2004-01-02 | BHC | 0.093% | 25.6% | 2348 |
| AVAV@2007-01-23 | AVAV | 0.092% | 25.3% | 2517 |
| EDIT@2016-02-03 | EDIT | 0.088% | 24.1% | 735 |
| ZONA@2004-01-02 | RPRX | 0.069% | 19.0% | 674 |
| ITCI@2014-01-31 | ITCI | 0.067% | 18.4% | 1595 |
| TDSC@2004-01-02 | DDD | 0.066% | 18.2% | 2434 |
| PTLA@2013-05-22 |  | -0.065% | -17.9% | 1446 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00330 | 295.4% | 0.9753% | 26.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00293 | 168.1% | 0.4934% | 13.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00252 | 193.5% | 0.4880% | 13.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00205 | 230.9% | 0.4741% | 13.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00296 | 119.6% | -0.3540% | -9.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00205 | 171.6% | 0.3521% | 9.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00307 | 112.2% | -0.3449% | -9.5% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00339 | 82.2% | -0.2784% | -7.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00230 | 120.1% | 0.2767% | 7.6% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00518 | 51.9% | -0.2684% | -7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.05 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **54,504**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
