# r2_an14_rc_valuation_vs_fundamental

Rating changes read with the target direction stated with them (Benzinga analyst items): x = sign(sF - sV) per company and known session k, F = a * pt_dir > 0 (fundamental), V = a * pt_dir < 0 (valuation), N (no target direction) left out; DECAY(x, k, 42) from row k (traded at the close of k); gated z.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.10 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 20% / 67% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.49 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 2.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | 0.28 |
| residual Sharpe after momentum and reversal | 0.10 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.35 |
| rank IC x 100 | 0.20 | 0.27 |
| IC t-stat | 3.49 | 4.27 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.93 |
| Sharpe, gross, best-net half-life | 0.36 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.36 | **0.10** | 0.44 | 0.01 | 0.55 |
| unsmoothed (h0) | 0.26 | 0.22 | 0.34 | -0.12 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | 0.10 | 0.07 | -0.05 | -0.03 | 0.70 | -0.02 | 0.28 | 0.17 | -0.31 | -0.27 | -0.25 | -0.20 | 0.22 | 0.55 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.26 | -1.09% | 1.93% | 15.4% |
| 2 | -0.20 | 0.19 | -0.81% | 1.34% | 10.7% |
| 5 | -0.12 | 0.24 | -0.44% | 1.05% | 8.3% |
| 10 | -0.07 | 0.26 | -0.22% | 0.83% | 6.6% |
| 20 | -0.07 | 0.22 | -0.20% | 0.63% | 5.0% |
| 40 | 0.00 | 0.27 | 0.01% | 0.48% | 3.8% |
| 60 | 0.11 | 0.36 | 0.29% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.21 | 0.22 | 0.22 | 0.20 | 0.18 | 0.19 | 0.16 | 0.16 | 0.15 | 0.14 | 0.15 | 0.13 | 0.13 | 0.12 | 0.11 | 0.11 | 0.12 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.86 | 0.56 | 0.86 | 0.08 | 0.86 | 0.56 |
| 2013 | 0.43 | 1.08 | 0.76 | 1.56 | 0.76 | 1.08 | 0.76 |
| 2014 | 0.21 | 1.10 | 0.73 | 1.41 | 0.60 | 1.10 | 0.73 |
| 2015 | 0.39 | 0.73 | 0.44 | 1.45 | 0.74 | 0.73 | 0.44 |
| 2016 | -0.07 | -1.68 | -1.96 | -0.68 | -1.26 | -1.68 | -1.96 |
| 2017 | -0.14 | 0.61 | 0.34 | -0.15 | -0.49 | 0.61 | 0.34 |
| 2018 | 0.19 | -0.62 | -0.86 | -0.03 | -0.47 | -0.62 | -0.86 |
| 2019 | 0.22 | -0.09 | -0.30 | 0.09 | -0.47 | -0.09 | -0.30 |
| 2020 | 0.16 | 0.71 | 0.53 | -0.32 | -0.80 | 0.71 | 0.53 |
| 2021 | 0.39 | 1.38 | 1.14 | 0.49 | -0.10 | 1.38 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.36

- Top 1% of name-days: -115% of the gross P&L (20% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.98% against 0.96%).
- Against the market: long side 0.26% a year (Sharpe 0.14), short side 0.71% (Sharpe 0.37; positive = its names lagged the market); long share 26%. Raw: long 8.11%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.07% | -0.08 | 0.16 |
| mid | 42% | 0.40% | 0.33 | 0.30 |
| high | 65% | 0.63% | 0.32 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | 0.124% | 13.0% | 1247 |
| SQ@2015-11-19 | SQ | 0.118% | 12.3% | 1279 |
| NVAX@2004-01-02 | NVAX | 0.117% | 12.2% | 464 |
| ADNT@2016-10-31 | ADNT | 0.103% | 10.8% | 994 |
| AMD@2004-01-02 | AMD | 0.097% | 10.1% | 1532 |
| ARNA@2004-01-02 | ARNA | 0.084% | 8.8% | 970 |
| FB@2012-05-18 | FB | 0.084% | 8.8% | 2162 |
| LAC@2018-01-25 | LAC | -0.084% | -8.7% | 293 |
| PI@2016-07-21 | PI | -0.082% | -8.5% | 985 |
| ESPR@2013-06-26 | ESPR | 0.081% | 8.5% | 1750 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-06-18 | ARWR@2004-09-03 | ARWR | 0.02533 | 24.0% | 0.6086% | 6.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00596 | 85.8% | -0.5112% | -5.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00402 | 95.2% | 0.3829% | 4.0% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.01278 | 28.7% | 0.3667% | 3.8% |  |
| 2018-05-08 | PI@2016-07-21 | PI | -0.01272 | 28.1% | -0.3577% | -3.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00479 | 74.6% | 0.3573% | 3.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00476 | 74.6% | -0.3553% | -3.7% |  |
| 2018-04-02 | CNCE@2014-02-13 | CNCE | 0.02449 | -14.1% | -0.3465% | -3.6% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00873 | -35.5% | 0.3098% | 3.2% |  |
| 2018-06-26 | PBYI@2012-10-19 | PBYI | -0.01260 | 24.4% | -0.3069% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -25% of the gross P&L (16% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 1.08% against 1.09%).
- Against the market: long side 1.16% a year (Sharpe 0.39), short side -0.04% (Sharpe -0.01; positive = its names lagged the market); long share 103%. Raw: long 8.65%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.05% | 0.03 | 0.13 |
| mid | 87% | 0.95% | 0.41 | 0.29 |
| high | 8% | 0.09% | 0.03 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.512% | 46.9% | 599 |
| ZYNE@2015-08-05 | ZYNE | 0.404% | 37.0% | 29 |
| NLNK@2011-11-11 | NLNK | -0.372% | -34.1% | 57 |
| OPK@2007-06-13 | OPK | -0.287% | -26.3% | 42 |
| SEDG@2015-03-26 | SEDG | 0.249% | 22.8% | 400 |
| CENX@2004-01-02 | CENX | 0.218% | 20.0% | 427 |
| CARA@2014-01-31 | CARA | 0.216% | 19.7% | 35 |
| MNK@2013-07-01 | MNK | 0.189% | 17.3% | 179 |
| APA@2004-01-02 | APA | -0.179% | -16.4% | 844 |
| ESPR@2013-06-26 | ESPR | -0.176% | -16.1% | 575 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-13 | FNSR@2004-01-02 | FNSR | -0.10917 | 22.8% | -2.4887% | -22.8% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.10170 | 20.8% | 2.1142% | 19.4% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.05719 | -35.5% | 2.0303% | 18.6% |  |
| 2018-04-12 | NLNK@2011-11-11 | NLNK | -0.19882 | 8.7% | -1.7289% | -15.8% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.03084 | 52.5% | 1.6194% | 14.8% |  |
| 2017-11-09 | OPK@2007-06-13 | OPK | 0.08557 | -16.0% | -1.3732% | -12.6% |  |
| 2018-03-23 | WDC@2004-01-02 | WDC | 0.14540 | -8.4% | -1.2243% | -11.2% |  |
| 2017-07-10 | CARA@2014-01-31 | CARA | -0.10422 | -10.4% | 1.0789% | 9.9% |  |
| 2017-12-18 | TWTR@2013-11-07 | TWTR | -0.09526 | 11.0% | -1.0499% | -9.6% |  |
| 2017-07-07 | CARA@2014-01-31 | CARA | -0.10150 | -9.6% | 0.9705% | 8.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.24 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **89,161**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
