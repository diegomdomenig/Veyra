# r2_fl31_voluntary_disclosure_abnormal__silence_gated

FL31 silence (variant c), ranked only among the firms it covers: -min(sessions since the firm's last voluntary 8-K / its median gap between voluntary 8-Ks over the 480 sessions to that filing, 5), for firms with 6+ voluntary 8-Ks on rows t-504 .. t-1 (others neutral).

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.95 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.78 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 16% / 14% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 1.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.59 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.29 | 0.07 |
| residual Sharpe after momentum and reversal | 0.95 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.50 |
| rank IC x 100 | 0.04 | -0.00 |
| IC t-stat | 0.95 | -0.01 |
| P&L t-stat, gross, unsmoothed | 0.93 | 0.23 |
| Sharpe, gross, best-net half-life | 0.87 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.87 | **0.95** | 0.03 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.29 | 0.35 | 0.03 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | -0.07 | -0.02 | 0.07 | -0.25 | 0.08 | 0.09 | 0.00 | 0.10 | 0.01 | -0.06 | 0.00 | -0.09 | -0.02 | 0.09 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.29 | -1.35% | 1.55% | 12.3% |
| 2 | -0.40 | 0.44 | -0.61% | 1.03% | 8.2% |
| 5 | -0.15 | 0.54 | -0.24% | 0.82% | 6.5% |
| 10 | 0.06 | 0.66 | 0.10% | 0.66% | 5.3% |
| 20 | 0.28 | 0.77 | 0.45% | 0.52% | 4.2% |
| 40 | 0.43 | 0.83 | 0.70% | 0.42% | 3.3% |
| 60 | 0.50 | 0.87 | 0.83% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.06 | 0.08 | 0.09 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.10 | 0.11 | 0.14 | 0.13 | 0.12 | 0.11 | 0.13 | 0.12 | 0.13 | 0.12 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.90 | 0.53 | 0.18 | -1.16 | 0.90 | 0.53 |
| 2013 | -0.09 | 0.01 | -0.48 | -0.26 | -1.72 | 0.01 | -0.48 |
| 2014 | -0.04 | 1.29 | 0.89 | -0.61 | -2.10 | 1.29 | 0.89 |
| 2015 | -0.09 | -0.04 | -0.46 | 0.18 | -1.04 | -0.04 | -0.46 |
| 2016 | 0.12 | 1.88 | 1.52 | 1.16 | 0.01 | 1.88 | 1.52 |
| 2017 | -0.05 | -0.28 | -0.70 | -0.42 | -1.65 | -0.28 | -0.70 |
| 2018 | 0.29 | 2.29 | 1.89 | 1.62 | 0.51 | 2.29 | 1.89 |
| 2019 | 0.01 | 0.71 | 0.30 | 0.31 | -0.74 | 0.71 | 0.30 |
| 2020 | -0.15 | 0.67 | 0.36 | -0.23 | -1.14 | 0.67 | 0.36 |
| 2021 | 0.30 | 1.12 | 0.80 | 0.75 | -0.17 | 1.12 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.87

- Top 1% of name-days: 38% of the gross P&L (16% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.19% against 1.45%).
- Against the market: long side 0.32% a year (Sharpe 0.24), short side 1.13% (Sharpe 0.75; positive = its names lagged the market); long share 22%. Raw: long 8.18%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.06% | 1.02 | 0.29 |
| mid | 4% | 0.06% | 0.05 | 0.32 |
| high | 23% | 0.33% | 0.31 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.134% | 9.2% | 464 |
| PBYI@2012-10-19 | PBYI | 0.073% | 5.1% | 1951 |
| LRCX@2004-01-02 | LRCX | 0.070% | 4.8% | 1584 |
| LCC@2005-09-27 | AAL | -0.069% | -4.7% | 2516 |
| PETS@2004-01-23 | PETS | -0.066% | -4.5% | 2517 |
| AMC@2013-12-18 | AMC | -0.065% | -4.5% | 1305 |
| AVII@2004-01-02 | SRPT | 0.065% | 4.5% | 2328 |
| AXSM@2015-11-19 | AXSM | 0.065% | 4.4% | 695 |
| MELI@2007-08-10 | MELI | 0.063% | 4.3% | 2226 |
| CVNA@2017-04-28 | CVNA | -0.063% | -4.3% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00347 | 295.4% | 1.0238% | 7.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00428 | 199.7% | 0.8551% | 5.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00261 | 171.6% | -0.4484% | -3.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00396 | 92.5% | -0.3658% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00168 | 193.5% | -0.3258% | -2.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00373 | 86.9% | 0.3242% | 2.2% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00455 | 62.5% | 0.2842% | 2.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00232 | 121.7% | 0.2818% | 1.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00338 | -81.4% | 0.2748% | 1.9% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00257 | 106.0% | 0.2722% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.41% against 0.45%).
- Against the market: long side -0.45% a year (Sharpe -0.31), short side 0.89% (Sharpe 0.59; positive = its names lagged the market); long share -100%. Raw: long 7.42%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | 0.58% | 0.57 | 0.28 |
| mid | -22% | -0.10% | -0.09 | 0.32 |
| high | -6% | -0.03% | -0.03 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.088% | 19.6% | 713 |
| ITCI@2014-01-31 | ITCI | -0.069% | -15.3% | 1595 |
| NLNK@2011-11-11 | NLNK | -0.068% | -15.2% | 1049 |
| SM@2004-01-02 | SM | 0.064% | 14.3% | 2307 |
| ESPR@2013-06-26 | ESPR | 0.064% | 14.2% | 1599 |
| X@2004-01-02 | X | 0.063% | 14.1% | 1415 |
| RCL@2004-01-02 | RCL | -0.062% | -13.9% | 1174 |
| MTDR@2012-02-02 | MTDR | 0.061% | 13.5% | 1924 |
| VIA.B@2004-01-02 | VIAC | 0.057% | 12.6% | 884 |
| NCLH@2013-01-18 | NCLH | 0.057% | 12.6% | 1747 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00316 | 230.9% | 0.7296% | 16.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00249 | 193.5% | -0.4813% | -10.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00236 | 199.7% | 0.4722% | 10.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00185 | 171.6% | -0.3179% | -7.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00158 | 172.2% | -0.2715% | -6.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00241 | 106.0% | 0.2553% | 5.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00261 | 96.0% | 0.2505% | 5.6% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00342 | 71.9% | 0.2461% | 5.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00287 | -85.4% | -0.2453% | -5.5% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00249 | 95.2% | -0.2373% | -5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.01 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **32,384**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
