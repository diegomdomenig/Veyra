# r2_al62_tech_peer_momentum__focus

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, all peers, times the company's technology focus (1 - classes holding half its patent weight / 20).

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 14% / 38% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.64 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.20% / -0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.00 | -0.05 |
| residual Sharpe after momentum and reversal | 0.52 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.30 |
| rank IC x 100 | -0.08 | -0.13 |
| IC t-stat | -0.64 | -0.90 |
| P&L t-stat, gross, unsmoothed | -0.01 | -0.16 |
| Sharpe, gross, best-net half-life | 0.60 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.52** | 0.25 | -0.03 | 0.16 |
| unsmoothed (h0) | -0.00 | 0.13 | 0.04 | -0.14 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.15 | -0.02 | 0.03 | -0.00 | 0.37 | 0.04 | 0.17 | 0.09 | -0.19 | -0.20 | -0.23 | -0.20 | 0.17 | 0.19 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.57 | -0.00 | -4.08% | 3.82% | 30.3% |
| 2 | -0.91 | -0.13 | -2.39% | 1.80% | 14.3% |
| 5 | -0.62 | -0.03 | -1.64% | 1.30% | 10.4% |
| 10 | -0.31 | 0.17 | -0.82% | 1.04% | 8.2% |
| 20 | 0.02 | 0.41 | 0.05% | 0.82% | 6.5% |
| 40 | 0.24 | 0.56 | 0.69% | 0.66% | 5.2% |
| 60 | 0.30 | 0.60 | 0.88% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.13 | -0.15 | -0.13 | -0.16 | -0.13 | -0.09 | -0.07 | -0.06 | -0.06 | -0.07 | 0.02 | 0.12 | 0.21 | 0.22 | 0.20 | 0.22 | 0.19 | 0.24 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.33 | -0.02 | 0.32 | -1.59 | 0.33 | -0.02 |
| 2013 | 0.22 | 2.68 | 2.32 | 1.99 | -0.06 | 2.68 | 2.32 |
| 2014 | 0.24 | 0.47 | 0.19 | 1.42 | -0.14 | 0.47 | 0.19 |
| 2015 | 0.06 | 1.14 | 0.90 | 0.14 | -1.37 | 1.14 | 0.90 |
| 2016 | -0.95 | -1.47 | -1.82 | -2.33 | -3.84 | -1.47 | -1.82 |
| 2017 | 0.07 | -0.20 | -0.53 | 0.23 | -1.52 | -0.20 | -0.53 |
| 2018 | 0.39 | 1.12 | 0.82 | 0.47 | -1.29 | 1.12 | 0.82 |
| 2019 | -0.43 | 0.18 | -0.17 | -0.05 | -1.68 | 0.18 | -0.17 |
| 2020 | -0.41 | 0.75 | 0.54 | -0.36 | -1.44 | 0.75 | 0.54 |
| 2021 | -0.22 | 1.06 | 0.78 | -0.94 | -2.59 | 1.06 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: 61% of the gross P&L (14% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.36% against 1.71%).
- Against the market: long side 2.20% a year (Sharpe 0.66), short side -0.50% (Sharpe -0.20; positive = its names lagged the market); long share 130%. Raw: long 10.07%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.01% | 0.70 | 0.27 |
| mid | -5% | -0.08% | -0.05 | 0.31 |
| high | 46% | 0.79% | 0.56 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.142% | 8.3% | 1911 |
| TROX@2012-06-18 | TROX | 0.136% | 7.9% | 1342 |
| SPWRA@2008-09-30 | SPWR | 0.126% | 7.4% | 2331 |
| DVAX@2004-02-19 | DVAX | -0.108% | -6.3% | 1029 |
| MODI@2004-01-02 | MOD | 0.104% | 6.1% | 2025 |
| TDSC@2004-01-02 | DDD | 0.089% | 5.2% | 2434 |
| ICPT@2012-10-11 | ICPT | 0.086% | 5.0% | 2014 |
| MRNA@2018-12-07 | MRNA | 0.085% | 5.0% | 525 |
| ARVN@2018-09-27 | ARVN | -0.083% | -4.9% | 336 |
| INHX@2004-06-04 |  | 0.075% | 4.4% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00486 | 295.4% | 1.4350% | 8.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00453 | 230.9% | 1.0455% | 6.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00512 | 140.1% | 0.7169% | 4.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00357 | 168.1% | 0.6006% | 3.5% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00746 | 72.7% | -0.5421% | -3.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00492 | 95.1% | -0.4681% | -2.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00952 | -48.4% | -0.4612% | -2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00232 | 171.6% | -0.3989% | -2.3% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00559 | -69.4% | 0.3877% | 2.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00298 | 119.6% | -0.3563% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.00

- Top 1% of name-days: -8742% of the gross P&L (12% of the absolute contributions); top 10 names: -1850%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.33% against -0.01%).
- Against the market: long side 1.45% a year (Sharpe 0.49), short side -1.45% (Sharpe -0.54; positive = its names lagged the market); long share -31723%. Raw: long 9.31%, short -9.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 303% | -0.03% | -0.03 | 0.26 |
| mid | -1993% | 0.21% | 0.15 | 0.31 |
| high | 1790% | -0.19% | -0.15 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.213% | -2023.9% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.188% | -1786.8% | 2014 |
| SGMS@2004-01-02 | SGMS | -0.138% | 1314.3% | 2517 |
| SABR@2014-04-17 | SABR | -0.089% | 846.6% | 1050 |
| EDIT@2016-02-03 | EDIT | 0.088% | -840.5% | 735 |
| AVAV@2007-01-23 | AVAV | 0.086% | -819.4% | 2517 |
| PTLA@2013-05-22 |  | -0.083% | 787.5% | 1446 |
| MGNX@2013-10-10 | MGNX | 0.072% | -688.3% | 1742 |
| SNTA@2007-02-06 | MDGL | -0.072% | 685.6% | 1319 |
| QDEL@2004-01-02 | QDEL | -0.071% | 674.8% | 2495 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00432 | 295.4% | 1.2771% | -1217.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00276 | 281.1% | 0.7755% | -739.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00227 | 230.9% | 0.5238% | -499.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00389 | 120.1% | 0.4667% | -444.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00230 | 193.5% | 0.4453% | -424.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00275 | 140.1% | 0.3848% | -366.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00319 | 119.6% | -0.3813% | 363.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00234 | 145.0% | -0.3393% | 323.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00300 | 112.2% | -0.3365% | 320.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00249 | 130.0% | -0.3233% | 308.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.01 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **59,586**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
