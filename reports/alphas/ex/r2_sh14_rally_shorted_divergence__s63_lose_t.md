# r2_sh14_rally_shorted_divergence__s63_lose_t

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (63, 252): among the bottom fifth of RR_63 / sigma only, score -T (mirror; gated).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.67 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 20% / 3% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.43 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.90% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.58 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.11 |
| residual Sharpe after momentum and reversal | 0.56 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.64 |
| rank IC x 100 | 0.11 | 0.16 |
| IC t-stat | 2.43 | 3.25 |
| P&L t-stat, gross, unsmoothed | 0.48 | 0.38 |
| Sharpe, gross, best-net half-life | 0.63 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.56** | 0.06 | 0.01 | 0.03 |
| unsmoothed (h0) | 0.15 | 0.13 | 0.03 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.07 | -0.04 | 0.01 | 0.01 | 0.13 | -0.05 | -0.02 | 0.08 | -0.09 | -0.04 | -0.11 | -0.03 | 0.08 | 0.05 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.56 | 0.15 | -3.94% | 4.06% | 32.2% |
| 2 | -0.80 | 0.07 | -1.91% | 1.83% | 14.5% |
| 5 | -0.57 | 0.06 | -1.30% | 1.19% | 9.5% |
| 10 | -0.37 | 0.14 | -0.81% | 0.86% | 6.8% |
| 20 | -0.13 | 0.30 | -0.27% | 0.62% | 4.9% |
| 40 | 0.14 | 0.54 | 0.25% | 0.46% | 3.6% |
| 60 | 0.24 | 0.63 | 0.40% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.10 | 0.12 | 0.07 | 0.04 | 0.03 | 0.04 | 0.02 | 0.04 | 0.09 | 0.08 | 0.06 | 0.10 | 0.05 | 0.04 | 0.03 | 0.03 | 0.06 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.62 | 1.20 | 1.32 | -0.67 | 1.62 | 1.20 |
| 2013 | 0.46 | -0.15 | -0.65 | 2.31 | -0.03 | -0.15 | -0.65 |
| 2014 | 0.23 | -0.01 | -0.40 | 0.93 | -1.02 | -0.01 | -0.40 |
| 2015 | -0.01 | -0.17 | -0.59 | -0.87 | -2.46 | -0.17 | -0.59 |
| 2016 | 0.12 | 1.12 | 0.71 | 0.92 | -0.83 | 1.12 | 0.71 |
| 2017 | -0.09 | 0.95 | 0.52 | -0.10 | -2.02 | 0.95 | 0.52 |
| 2018 | -0.04 | -0.31 | -0.76 | -1.71 | -3.71 | -0.31 | -0.76 |
| 2019 | 0.14 | 1.70 | 1.30 | -0.37 | -2.02 | 1.70 | 1.30 |
| 2020 | 0.20 | 0.82 | 0.52 | 0.23 | -0.99 | 0.82 | 0.52 |
| 2021 | -0.11 | 0.56 | 0.19 | -0.53 | -2.10 | 0.56 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: 53% of the gross P&L (20% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.06% against 1.06%).
- Against the market: long side 0.14% a year (Sharpe 0.07), short side 0.90% (Sharpe 0.43; positive = its names lagged the market); long share 14%. Raw: long 8.01%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.20% | 0.17 | 0.35 |
| mid | 56% | 0.59% | 0.57 | 0.33 |
| high | 26% | 0.27% | 0.33 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.080% | 7.6% | 1677 |
| CWEI@2004-01-02 |  | 0.068% | 6.4% | 1340 |
| VNCE@2013-11-22 | VNCE | -0.065% | -6.2% | 145 |
| RCAP@2013-06-05 | RCAP | 0.056% | 5.3% | 210 |
| SGMS@2004-01-02 | SGMS | -0.056% | -5.3% | 2517 |
| UNT@2004-01-02 | UNT | -0.054% | -5.2% | 1929 |
| TWLO@2016-06-23 | TWLO | 0.053% | 5.0% | 1044 |
| EROS@2013-11-13 | EROS | -0.048% | -4.6% | 921 |
| HGO@2006-07-26 | HUSA | -0.046% | -4.3% | 83 |
| GDOT@2010-07-22 | GDOT | 0.044% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00259 | 230.9% | 0.5989% | 5.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00166 | 295.4% | -0.4904% | -4.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00325 | 130.0% | 0.4230% | 4.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00222 | 109.7% | -0.2431% | -2.3% |  |
| 2015-10-30 | FLDM@2011-02-10 | FLDM | 0.00510 | 46.5% | 0.2373% | 2.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00240 | 92.8% | 0.2227% | 2.1% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.00382 | 56.9% | 0.2171% | 2.1% |  |
| 2021-03-15 | SJR@2004-01-02 | SJR | 0.00512 | 41.4% | 0.2117% | 2.0% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | 0.00464 | -43.5% | -0.2016% | -1.9% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00360 | 55.3% | 0.1988% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -343% of the gross P&L (12% of the absolute contributions); top 10 names: -118%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.77% against 0.37%).
- Against the market: long side 1.54% a year (Sharpe 0.40), short side -1.19% (Sharpe -0.30; positive = its names lagged the market); long share 430%. Raw: long 9.40%, short -9.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -108% | -0.40% | -0.22 | 0.35 |
| mid | -14% | -0.05% | -0.03 | 0.34 |
| high | 222% | 0.81% | 0.64 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | -0.079% | -21.6% | 214 |
| TGTX@2013-05-30 | TGTX | -0.079% | -21.4% | 326 |
| ZAGG@2009-11-10 | ZAGG | 0.079% | 21.4% | 430 |
| HGO@2006-07-26 | HUSA | -0.077% | -20.9% | 82 |
| VNCE@2013-11-22 | VNCE | -0.075% | -20.5% | 145 |
| TWGP@2004-10-21 | TWGP | -0.073% | -19.7% | 239 |
| KOP@2006-02-01 | KOP | -0.065% | -17.7% | 467 |
| CF@2005-08-11 | CF | -0.065% | -17.6% | 508 |
| PRA@2004-01-02 | PRA | 0.062% | 16.9% | 789 |
| SGMS@2004-01-02 | SGMS | -0.061% | -16.5% | 602 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00500 | 171.6% | -0.8581% | -23.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00449 | 130.0% | 0.5833% | 15.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00435 | 121.7% | -0.5297% | -14.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00452 | 101.1% | -0.4565% | -12.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00492 | -92.8% | -0.4562% | -12.4% | yes |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00539 | 83.9% | -0.4524% | -12.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00474 | -89.9% | -0.4258% | -11.6% | yes |
| 2018-04-19 | ACET@2004-01-02 | ACET | 0.00640 | -64.1% | -0.4099% | -11.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00408 | 95.9% | -0.3918% | -10.7% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.00636 | 60.2% | 0.3830% | 10.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.14 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **54,826**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
