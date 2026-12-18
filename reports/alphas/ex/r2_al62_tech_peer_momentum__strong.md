# r2_al62_tech_peer_momentum__strong

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, peers with TECHSIM at least 0.4 only (at least 3).

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.49 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 14% / 30% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.09 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.41% / -0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.08 |
| residual Sharpe after momentum and reversal | 0.59 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.25 |
| rank IC x 100 | -0.01 | -0.08 |
| IC t-stat | -0.09 | -0.58 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.26 |
| Sharpe, gross, best-net half-life | 0.62 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.62 | **0.59** | 0.24 | -0.06 | 0.15 |
| unsmoothed (h0) | 0.18 | 0.34 | 0.04 | -0.15 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | 0.14 | -0.01 | 0.02 | -0.01 | 0.36 | 0.09 | 0.15 | 0.10 | -0.16 | -0.18 | -0.22 | -0.19 | 0.15 | 0.18 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | 0.18 | -3.60% | 3.82% | 30.3% |
| 2 | -0.74 | 0.05 | -1.92% | 1.80% | 14.3% |
| 5 | -0.49 | 0.10 | -1.29% | 1.31% | 10.4% |
| 10 | -0.21 | 0.28 | -0.56% | 1.05% | 8.3% |
| 20 | 0.04 | 0.43 | 0.12% | 0.84% | 6.6% |
| 40 | 0.24 | 0.56 | 0.69% | 0.67% | 5.3% |
| 60 | 0.33 | 0.62 | 0.95% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.07 | -0.11 | -0.12 | -0.15 | -0.09 | -0.04 | -0.03 | 0.01 | -0.01 | -0.02 | 0.05 | 0.14 | 0.23 | 0.24 | 0.19 | 0.19 | 0.17 | 0.26 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -0.13 | -0.48 | 0.02 | -1.81 | -0.13 | -0.48 |
| 2013 | 0.29 | 2.03 | 1.68 | 1.92 | -0.23 | 2.03 | 1.68 |
| 2014 | 0.18 | 0.65 | 0.38 | 1.18 | -0.44 | 0.65 | 0.38 |
| 2015 | 0.03 | 1.38 | 1.14 | 0.23 | -1.27 | 1.38 | 1.14 |
| 2016 | -0.73 | -0.72 | -1.09 | -1.86 | -3.41 | -0.72 | -1.09 |
| 2017 | 0.21 | 0.53 | 0.22 | 0.39 | -1.30 | 0.53 | 0.22 |
| 2018 | 0.49 | 0.98 | 0.66 | 1.06 | -0.72 | 0.98 | 0.66 |
| 2019 | -0.41 | -0.09 | -0.45 | 0.16 | -1.54 | -0.09 | -0.45 |
| 2020 | -0.19 | 0.56 | 0.34 | -0.05 | -1.23 | 0.56 | 0.34 |
| 2021 | -0.17 | 0.98 | 0.72 | -0.39 | -1.92 | 0.98 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.62

- Top 1% of name-days: 75% of the gross P&L (14% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.33% against 1.80%).
- Against the market: long side 2.41% a year (Sharpe 0.68), short side -0.63% (Sharpe -0.24; positive = its names lagged the market); long share 135%. Raw: long 10.28%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.00% | 0.66 | 0.26 |
| mid | -5% | -0.10% | -0.06 | 0.30 |
| high | 50% | 0.90% | 0.64 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.179% | 10.0% | 859 |
| PBYI@2012-10-19 | PBYI | 0.163% | 9.1% | 1911 |
| SSYS@2004-01-02 | SSYS | 0.128% | 7.1% | 2041 |
| DVAX@2004-02-19 | DVAX | -0.108% | -6.0% | 1029 |
| SABR@2014-04-17 | SABR | -0.103% | -5.7% | 1061 |
| SPWRA@2008-09-30 | SPWR | 0.102% | 5.7% | 2268 |
| TSLA@2010-06-29 | TSLA | 0.093% | 5.2% | 2490 |
| UBNT@2011-10-14 | UI | -0.090% | -5.0% | 2184 |
| TTWO@2004-01-02 | TTWO | 0.090% | 5.0% | 2226 |
| ASTE@2004-01-02 | ASTE | 0.089% | 4.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00636 | 295.4% | 1.8801% | 10.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00480 | 230.9% | 1.1083% | 6.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00505 | 140.1% | 0.7078% | 3.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00397 | 168.1% | 0.6678% | 3.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00522 | 95.1% | -0.4958% | -2.8% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00663 | 72.7% | -0.4818% | -2.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00977 | -48.4% | -0.4732% | -2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00240 | 171.6% | -0.4123% | -2.3% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00585 | -69.4% | 0.4057% | 2.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00296 | 119.6% | -0.3536% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: 254% of the gross P&L (12% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.18% against 0.47%).
- Against the market: long side 1.86% a year (Sharpe 0.59), short side -1.38% (Sharpe -0.48; positive = its names lagged the market); long share 387%. Raw: long 9.71%, short -9.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.27% | 0.21 | 0.24 |
| mid | 62% | 0.29% | 0.21 | 0.30 |
| high | -20% | -0.09% | -0.07 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.252% | 53.7% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.147% | 31.4% | 1214 |
| SGMS@2004-01-02 | SGMS | -0.114% | -24.2% | 2373 |
| AVAV@2007-01-23 | AVAV | 0.098% | 20.9% | 2517 |
| EDIT@2016-02-03 | EDIT | 0.097% | 20.6% | 735 |
| SABR@2014-04-17 | SABR | -0.094% | -20.1% | 821 |
| TROX@2012-06-18 | TROX | 0.089% | 19.0% | 859 |
| PTLA@2013-05-22 |  | -0.087% | -18.6% | 1446 |
| SNTA@2007-02-06 | MDGL | -0.077% | -16.4% | 1319 |
| MGNX@2013-10-10 | MGNX | 0.074% | 15.9% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00427 | 295.4% | 1.2621% | 26.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00268 | 281.1% | 0.7519% | 16.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00332 | 168.1% | 0.5588% | 11.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00235 | 230.9% | 0.5419% | 11.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00241 | 193.5% | 0.4665% | 9.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00346 | 119.6% | -0.4143% | -8.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00259 | 145.0% | -0.3748% | -8.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00266 | 140.1% | 0.3728% | 7.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00327 | 112.2% | -0.3666% | -7.8% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00660 | 51.9% | -0.3422% | -7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.02 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **58,480**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
