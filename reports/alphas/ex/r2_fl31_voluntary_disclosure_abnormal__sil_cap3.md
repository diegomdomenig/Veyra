# r2_fl31_voluntary_disclosure_abnormal__sil_cap3

FL31 silence, ranked only among the firms it covers (others neutral): -min(sessions since the firm's last voluntary 8-K / its median gap between voluntary 8-Ks over the 480 sessions to that filing, 3), for firms with 6+ voluntary 8-Ks on rows t-504 .. t-1.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.92 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.76 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 16% / 16% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.87 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 1.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.56 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | 0.06 |
| residual Sharpe after momentum and reversal | 0.92 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.47 |
| rank IC x 100 | 0.04 | -0.01 |
| IC t-stat | 0.87 | -0.12 |
| P&L t-stat, gross, unsmoothed | 0.89 | 0.20 |
| Sharpe, gross, best-net half-life | 0.85 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.85 | **0.92** | 0.03 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.28 | 0.34 | 0.03 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | -0.07 | -0.02 | 0.07 | -0.26 | 0.08 | 0.09 | 0.00 | 0.10 | 0.01 | -0.06 | 0.00 | -0.09 | -0.01 | 0.09 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | 0.28 | -1.38% | 1.57% | 12.4% |
| 2 | -0.41 | 0.43 | -0.64% | 1.04% | 8.3% |
| 5 | -0.17 | 0.53 | -0.26% | 0.82% | 6.5% |
| 10 | 0.05 | 0.64 | 0.07% | 0.67% | 5.3% |
| 20 | 0.26 | 0.75 | 0.41% | 0.53% | 4.2% |
| 40 | 0.40 | 0.81 | 0.65% | 0.42% | 3.3% |
| 60 | 0.47 | 0.85 | 0.78% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.07 | 0.08 | 0.09 | 0.10 | 0.10 | 0.10 | 0.09 | 0.08 | 0.10 | 0.11 | 0.14 | 0.12 | 0.12 | 0.12 | 0.13 | 0.12 | 0.13 | 0.12 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.85 | 0.48 | 0.17 | -1.17 | 0.85 | 0.48 |
| 2013 | -0.07 | -0.06 | -0.55 | -0.28 | -1.75 | -0.06 | -0.55 |
| 2014 | -0.04 | 1.31 | 0.91 | -0.59 | -2.09 | 1.31 | 0.91 |
| 2015 | -0.09 | -0.10 | -0.52 | 0.18 | -1.07 | -0.10 | -0.52 |
| 2016 | 0.10 | 1.85 | 1.48 | 1.07 | -0.10 | 1.85 | 1.48 |
| 2017 | -0.04 | -0.26 | -0.68 | -0.36 | -1.60 | -0.26 | -0.68 |
| 2018 | 0.26 | 2.36 | 1.95 | 1.57 | 0.43 | 2.36 | 1.95 |
| 2019 | 0.00 | 0.73 | 0.31 | 0.23 | -0.83 | 0.73 | 0.31 |
| 2020 | -0.15 | 0.63 | 0.32 | -0.19 | -1.09 | 0.63 | 0.32 |
| 2021 | 0.27 | 1.05 | 0.73 | 0.81 | -0.12 | 1.05 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.85

- Top 1% of name-days: 33% of the gross P&L (16% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.15% against 1.40%).
- Against the market: long side 0.33% a year (Sharpe 0.24), short side 1.08% (Sharpe 0.72; positive = its names lagged the market); long share 23%. Raw: long 8.19%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 1.00% | 0.97 | 0.29 |
| mid | 5% | 0.07% | 0.06 | 0.32 |
| high | 23% | 0.33% | 0.30 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.135% | 9.7% | 464 |
| PBYI@2012-10-19 | PBYI | 0.075% | 5.3% | 1951 |
| LRCX@2004-01-02 | LRCX | 0.070% | 5.0% | 1584 |
| LCC@2005-09-27 | AAL | -0.068% | -4.9% | 2516 |
| AVII@2004-01-02 | SRPT | 0.065% | 4.6% | 2328 |
| AXSM@2015-11-19 | AXSM | 0.065% | 4.6% | 695 |
| MELI@2007-08-10 | MELI | 0.063% | 4.5% | 2226 |
| PETS@2004-01-23 | PETS | -0.062% | -4.4% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.061% | -4.4% | 670 |
| AMC@2013-12-18 | AMC | -0.060% | -4.3% | 1305 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00348 | 295.4% | 1.0281% | 7.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00432 | 199.7% | 0.8625% | 6.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00280 | 171.6% | -0.4806% | -3.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00175 | 193.5% | -0.3385% | -2.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00362 | 92.5% | -0.3345% | -2.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00377 | 86.9% | 0.3272% | 2.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00236 | 121.7% | 0.2876% | 2.1% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00458 | 62.5% | 0.2865% | 2.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00259 | 106.0% | 0.2749% | 2.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00308 | 87.3% | 0.2685% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.40% against 0.43%).
- Against the market: long side -0.45% a year (Sharpe -0.31), short side 0.88% (Sharpe 0.58; positive = its names lagged the market); long share -103%. Raw: long 7.42%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 124% | 0.54% | 0.53 | 0.29 |
| mid | -20% | -0.09% | -0.08 | 0.32 |
| high | -3% | -0.01% | -0.01 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.090% | 20.8% | 713 |
| ITCI@2014-01-31 | ITCI | -0.076% | -17.5% | 1595 |
| NLNK@2011-11-11 | NLNK | -0.071% | -16.3% | 1049 |
| SM@2004-01-02 | SM | 0.070% | 16.1% | 2307 |
| RCL@2004-01-02 | RCL | -0.064% | -14.6% | 1174 |
| X@2004-01-02 | X | 0.062% | 14.3% | 1415 |
| ESPR@2013-06-26 | ESPR | 0.059% | 13.6% | 1599 |
| MTDR@2012-02-02 | MTDR | 0.058% | 13.5% | 1924 |
| NVAX@2004-01-02 | NVAX | 0.055% | 12.6% | 464 |
| CCXI@2012-02-08 | CCXI | 0.053% | 12.2% | 437 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00316 | 230.9% | 0.7302% | 16.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00270 | 193.5% | -0.5226% | -12.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00236 | 199.7% | 0.4723% | 10.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00197 | 171.6% | -0.3377% | -7.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00159 | 172.2% | -0.2740% | -6.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00240 | 106.0% | 0.2542% | 5.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00263 | 96.0% | 0.2527% | 5.8% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00342 | 71.9% | 0.2461% | 5.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00287 | -85.4% | -0.2450% | -5.6% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00232 | 95.2% | -0.2207% | -5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.02 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **32,566**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
