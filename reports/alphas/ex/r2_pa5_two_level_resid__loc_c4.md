# r2_pa5_two_level_resid__loc_c4

The local leg alone with clusters of about 4 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.21** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.35 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.19 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 15% / 56% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.67 |
| annual return, net of 5 bps | -1.15% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / -0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 38% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | -0.00 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.12 | -0.27 |
| residual Sharpe after momentum and reversal | 0.35 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | -0.00 |
| rank IC x 100 | -0.12 | -0.15 |
| IC t-stat | -1.08 | -1.26 |
| P&L t-stat, gross, unsmoothed | -0.33 | -0.69 |
| Sharpe, gross, best-net half-life | 0.08 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.75 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.21 | **0.35** | 0.09 | -0.13 | 0.10 |
| unsmoothed (h0) | -0.12 | 0.37 | -0.02 | -0.32 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | 0.05 | -0.01 | 0.02 | -0.03 | 0.24 | -0.00 | 0.09 | 0.11 | -0.14 | -0.15 | -0.11 | -0.10 | 0.12 | 0.09 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.78 | -0.12 | -8.40% | 7.88% | 62.6% |
| 2 | -2.08 | 0.03 | -4.54% | 4.35% | 34.5% |
| 5 | -1.76 | -0.08 | -3.62% | 3.20% | 25.4% |
| 10 | -1.28 | 0.09 | -2.54% | 2.46% | 19.5% |
| 20 | -0.76 | 0.21 | -1.50% | 1.66% | 13.2% |
| 40 | -0.73 | 0.08 | -1.36% | 1.26% | 10.0% |
| 60 | -0.62 | 0.08 | -1.15% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.01 | -0.05 | -0.03 | 0.00 | -0.02 | -0.05 | -0.04 | -0.17 | -0.20 | -0.09 | -0.04 | -0.04 | 0.05 | -0.05 | -0.01 | -0.07 | -0.07 | -0.09 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | -0.24 | -1.52 | 0.80 | -4.42 | -0.60 | -1.55 |
| 2013 | 0.09 | -0.45 | -2.02 | 0.44 | -5.60 | -1.90 | -2.94 |
| 2014 | -0.40 | -0.75 | -1.89 | -1.38 | -6.34 | -1.11 | -1.87 |
| 2015 | 0.25 | 1.49 | 0.44 | 0.98 | -3.54 | 1.50 | 0.78 |
| 2016 | -0.46 | 0.05 | -0.89 | -0.76 | -4.29 | 0.63 | -0.07 |
| 2017 | 0.17 | 0.79 | -0.34 | 1.02 | -3.48 | 0.75 | -0.06 |
| 2018 | -0.82 | 1.22 | 0.11 | -1.73 | -6.28 | 1.53 | 0.82 |
| 2019 | 0.11 | 0.80 | -0.41 | 1.70 | -3.35 | -0.07 | -0.80 |
| 2020 | -0.34 | -0.08 | -0.70 | -0.98 | -2.94 | 0.01 | -0.49 |
| 2021 | -0.08 | -0.35 | -1.12 | 0.26 | -3.09 | -0.57 | -1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.21

- Top 1% of name-days: 64% of the gross P&L (15% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.37% against 0.42%).
- Against the market: long side 0.63% a year (Sharpe 0.43), short side -0.22% (Sharpe -0.14; positive = its names lagged the market); long share 154%. Raw: long 8.51%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 0.37% | 0.36 | 0.27 |
| mid | 33% | 0.14% | 0.12 | 0.33 |
| high | -23% | -0.10% | -0.08 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.125% | 30.0% | 306 |
| ITMN@2004-01-02 |  | -0.098% | -23.5% | 277 |
| CASH@2005-01-12 | CASH | 0.066% | 15.9% | 171 |
| CTRN@2005-05-18 | CTRN | -0.061% | -14.7% | 371 |
| SPWRA@2008-09-30 | SPWR | 0.055% | 13.1% | 2078 |
| BECN@2004-09-23 | BECN | 0.054% | 13.0% | 1210 |
| MGNX@2013-10-10 | MGNX | 0.052% | 12.4% | 109 |
| ADNT@2016-10-31 | ADNT | -0.047% | -11.3% | 880 |
| CODX@2017-07-12 | CODX | 0.044% | 10.5% | 87 |
| SNCR@2006-06-15 | SNCR | 0.044% | 10.5% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00506 | 170.8% | -0.8637% | -20.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00193 | 230.9% | 0.4453% | 10.7% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00651 | -49.7% | -0.3236% | -7.8% |  |
| 2021-01-27 | WRLD@2004-01-02 | WRLD | -0.01023 | 31.5% | -0.3220% | -7.7% |  |
| 2020-06-29 | ICPT@2012-10-11 | ICPT | 0.00807 | -39.7% | -0.3207% | -7.7% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.00625 | 50.9% | 0.3182% | 7.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00356 | -86.4% | -0.3075% | -7.4% | yes |
| 2017-08-02 | FTK@2005-07-27 | FTK | 0.00798 | -34.0% | -0.2711% | -6.5% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.00575 | 46.3% | 0.2659% | 6.4% |  |
| 2021-02-09 | TLRY@2018-07-19 | TLRY | 0.00579 | 40.7% | 0.2361% | 5.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: -64% of the gross P&L (12% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.30% against -0.27%).
- Against the market: long side 0.02% a year (Sharpe 0.01), short side -0.29% (Sharpe -0.15; positive = its names lagged the market); long share -6%. Raw: long 7.90%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -153% | 0.41% | 0.42 | 0.21 |
| mid | 118% | -0.31% | -0.26 | 0.32 |
| high | 134% | -0.36% | -0.26 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.079% | -29.7% | 277 |
| UNFI@2004-01-02 | UNFI | 0.076% | -28.6% | 1270 |
| SGMS@2004-01-02 | SGMS | 0.069% | -25.9% | 1624 |
| KSS@2004-01-02 | KSS | -0.054% | 20.4% | 2285 |
| TLRY@2018-07-19 | TLRY | 0.053% | -19.8% | 266 |
| RRC@2004-01-02 | RRC | -0.052% | 19.5% | 2223 |
| TDSC@2004-01-02 | DDD | 0.049% | -18.5% | 1088 |
| ERI@2014-09-22 | CZR | 0.049% | -18.3% | 836 |
| CRSP@2016-10-19 | CRSP | -0.046% | 17.2% | 755 |
| GRA@2004-01-02 | GRA | -0.045% | 17.0% | 1132 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00488 | 64.9% | 0.3169% | -11.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00338 | 87.0% | -0.2941% | 11.1% |  |
| 2020-05-13 | UNFI@2004-01-02 | UNFI | 0.00628 | 45.6% | 0.2867% | -10.8% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00462 | 53.0% | 0.2448% | -9.2% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.00382 | 58.3% | 0.2226% | -8.4% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00311 | 71.5% | -0.2225% | 8.4% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00444 | -49.7% | -0.2205% | 8.3% |  |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | 0.00342 | -58.1% | -0.1988% | 7.5% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.00333 | 59.3% | -0.1977% | 7.4% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.00388 | 50.9% | 0.1973% | -7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.10 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **12,560**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
