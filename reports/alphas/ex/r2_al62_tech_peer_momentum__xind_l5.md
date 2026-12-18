# r2_al62_tech_peer_momentum__xind_l5

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 5 sessions, peers outside the company's own 2-digit SIC only.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.52** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.51 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.36 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 14% / 57% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 8.8% |
| cost-model cost a year | 3.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.22% / -0.81% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.43 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.09 | -0.13 |
| residual Sharpe after momentum and reversal | 0.51 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.26 |
| rank IC x 100 | 0.03 | -0.01 |
| IC t-stat | 0.30 | -0.13 |
| P&L t-stat, gross, unsmoothed | -0.31 | -0.46 |
| Sharpe, gross, best-net half-life | 0.50 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.52 | **0.51** | 0.14 | -0.06 | 0.06 |
| unsmoothed (h0) | -0.09 | 0.18 | -0.01 | -0.20 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | 0.08 | -0.03 | 0.02 | -0.04 | 0.27 | 0.04 | 0.14 | 0.04 | -0.13 | -0.11 | -0.11 | -0.13 | 0.08 | 0.09 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.58 | -0.09 | -8.21% | 7.75% | 61.5% |
| 2 | -1.98 | -0.04 | -4.59% | 4.24% | 33.7% |
| 5 | -1.39 | 0.02 | -3.23% | 3.02% | 24.0% |
| 10 | -0.89 | 0.18 | -2.10% | 2.27% | 18.0% |
| 20 | -0.41 | 0.38 | -1.01% | 1.69% | 13.4% |
| 40 | -0.06 | 0.52 | -0.15% | 1.28% | 10.2% |
| 60 | 0.01 | 0.50 | 0.03% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.00 | 0.05 | 0.10 | 0.05 | 0.03 | 0.04 | 0.05 | 0.07 | -0.03 | 0.03 | -0.08 | 0.02 | 0.05 | 0.07 | -0.02 | 0.07 | -0.05 | -0.15 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.31 | -0.38 | -1.02 | -5.28 | 0.46 | -0.14 |
| 2013 | -0.23 | 1.79 | 1.12 | 0.39 | -4.30 | 1.56 | 1.00 |
| 2014 | 0.13 | 1.51 | 1.09 | 1.01 | -3.01 | 1.29 | 0.95 |
| 2015 | 0.13 | 0.89 | 0.33 | 0.53 | -3.19 | 0.97 | 0.50 |
| 2016 | 0.12 | -0.42 | -1.03 | 0.37 | -3.18 | -0.73 | -1.29 |
| 2017 | 0.12 | -0.55 | -1.23 | -0.65 | -4.30 | -0.06 | -0.63 |
| 2018 | -0.09 | 1.02 | 0.45 | -0.23 | -3.95 | 0.87 | 0.39 |
| 2019 | 0.72 | 0.68 | -0.00 | 1.87 | -1.78 | 0.57 | -0.02 |
| 2020 | 0.01 | 0.05 | -0.46 | -0.65 | -2.97 | -0.08 | -0.52 |
| 2021 | -0.39 | -0.21 | -0.82 | -1.92 | -5.23 | 0.03 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.52

- Top 1% of name-days: -7% of the gross P&L (14% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.86% against 1.38%).
- Against the market: long side 2.24% a year (Sharpe 0.79), short side -0.85% (Sharpe -0.36; positive = its names lagged the market); long share 161%. Raw: long 10.10%, short -8.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.47% | 0.35 | 0.26 |
| mid | 35% | 0.49% | 0.30 | 0.30 |
| high | 30% | 0.42% | 0.32 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.252% | 18.3% | 2014 |
| PBYI@2012-10-19 | PBYI | 0.162% | 11.7% | 1911 |
| AVAV@2007-01-23 | AVAV | 0.103% | 7.4% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.090% | 6.5% | 2331 |
| SAGE@2014-07-18 | SAGE | 0.089% | 6.4% | 1090 |
| CGEN@2004-01-02 | CGEN | 0.085% | 6.2% | 421 |
| TDSC@2004-01-02 | DDD | 0.083% | 6.0% | 2434 |
| MKSI@2004-01-02 | MKSI | 0.077% | 5.6% | 2517 |
| JUNO@2014-12-19 |  | -0.075% | -5.4% | 545 |
| AVAN@2008-04-07 | CLDX | -0.074% | -5.4% | 837 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00766 | 295.4% | 2.2617% | 16.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00656 | 281.1% | 1.8435% | 13.4% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | -0.03070 | 30.8% | -0.9446% | -6.8% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.01117 | 70.0% | 0.7827% | 5.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.01073 | -48.4% | -0.5198% | -3.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00362 | 130.4% | -0.4718% | -3.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00386 | 120.1% | 0.4630% | 3.4% |  |
| 2017-08-04 | PI@2016-07-21 | PI | 0.01966 | -21.7% | -0.4266% | -3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00183 | 230.9% | 0.4237% | 3.1% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00670 | 61.6% | 0.4126% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 192% of the gross P&L (12% of the absolute contributions); top 10 names: 127%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.15% against -0.21%).
- Against the market: long side 1.52% a year (Sharpe 0.60), short side -1.71% (Sharpe -0.71; positive = its names lagged the market); long share -795%. Raw: long 9.37%, short -9.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -253% | 0.52% | 0.46 | 0.25 |
| mid | 93% | -0.19% | -0.16 | 0.30 |
| high | 259% | -0.54% | -0.44 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JUNO@2014-12-19 |  | -0.084% | 40.5% | 545 |
| IIVI@2004-01-02 | IIVI | 0.072% | -34.7% | 1868 |
| APA@2004-01-02 | APA | -0.071% | 34.0% | 1487 |
| MNTA@2004-06-22 |  | 0.068% | -32.9% | 2224 |
| KMRT@2004-01-02 | SHLD | -0.067% | 32.3% | 357 |
| PANL@2004-01-02 | OLED | 0.066% | -31.8% | 2517 |
| SSYS@2004-01-02 | SSYS | -0.065% | 31.5% | 2517 |
| WGOV@2004-01-02 | WWD | -0.064% | 30.8% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.060% | 28.9% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.060% | 28.8% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00339 | 120.1% | 0.4068% | -19.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00449 | 87.3% | 0.3917% | -18.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00138 | 281.1% | 0.3878% | -18.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00204 | 172.2% | 0.3518% | -17.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00119 | 295.4% | 0.3511% | -16.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00145 | 230.9% | -0.3350% | 16.2% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00398 | -74.4% | 0.2961% | -14.3% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00518 | 51.9% | -0.2684% | 12.9% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00371 | 70.0% | 0.2600% | -12.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00311 | 83.4% | -0.2590% | 12.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.08 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **53,566**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
