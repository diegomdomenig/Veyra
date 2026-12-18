# r2_sh14_rally_shorted_divergence__lose_t

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; among the bottom fifth of RR_21 / sigma only, score -T (mirror: does T say more after a rise than after a fall?; gated).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -51% / 17% / -27% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.69 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.19 | -0.13 |
| residual Sharpe after momentum and reversal | 0.36 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.60 |
| rank IC x 100 | 0.03 | 0.06 |
| IC t-stat | 0.69 | 1.15 |
| P&L t-stat, gross, unsmoothed | -0.61 | -0.39 |
| Sharpe, gross, best-net half-life | 0.43 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.36** | 0.04 | 0.01 | 0.02 |
| unsmoothed (h0) | -0.19 | -0.16 | 0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | -0.02 | -0.03 | 0.05 | -0.06 | 0.11 | -0.06 | 0.02 | 0.12 | -0.06 | -0.07 | -0.05 | -0.05 | 0.03 | 0.05 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.09 | -0.19 | -7.20% | 6.50% | 51.6% |
| 2 | -1.57 | -0.06 | -3.29% | 2.92% | 23.2% |
| 5 | -1.02 | 0.07 | -1.94% | 1.83% | 14.6% |
| 10 | -0.72 | 0.15 | -1.23% | 1.24% | 9.8% |
| 20 | -0.49 | 0.20 | -0.76% | 0.82% | 6.5% |
| 40 | -0.24 | 0.34 | -0.34% | 0.58% | 4.6% |
| 60 | -0.11 | 0.43 | -0.15% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.04 | 0.05 | 0.03 | 0.04 | 0.05 | 0.03 | 0.03 | 0.06 | 0.08 | 0.06 | 0.09 | 0.12 | 0.12 | 0.11 | 0.09 | 0.07 | 0.15 | 0.15 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 0.85 | 0.25 | 0.31 | -2.95 | 0.85 | 0.25 |
| 2013 | 0.35 | -0.24 | -0.84 | 1.02 | -2.34 | -0.24 | -0.84 |
| 2014 | 0.64 | 0.85 | 0.24 | 3.58 | 0.59 | 0.85 | 0.24 |
| 2015 | 0.17 | -0.22 | -0.76 | -0.40 | -3.29 | -0.22 | -0.76 |
| 2016 | -0.02 | 1.04 | 0.45 | 0.05 | -3.28 | 1.04 | 0.45 |
| 2017 | -0.33 | 0.46 | -0.10 | -1.33 | -4.38 | 0.46 | -0.10 |
| 2018 | 0.03 | -1.12 | -1.73 | -0.20 | -3.22 | -1.12 | -1.73 |
| 2019 | -0.01 | 1.23 | 0.71 | -1.27 | -3.93 | 1.23 | 0.71 |
| 2020 | -0.11 | 0.55 | 0.13 | -1.04 | -3.22 | 0.55 | 0.13 |
| 2021 | -0.23 | 0.68 | 0.20 | -2.06 | -5.13 | 0.68 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: -51% of the gross P&L (17% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.75% against 0.60%).
- Against the market: long side 0.03% a year (Sharpe 0.02), short side 0.55% (Sharpe 0.36; positive = its names lagged the market); long share 5%. Raw: long 7.90%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.04% | -0.04 | 0.34 |
| mid | 64% | 0.39% | 0.42 | 0.34 |
| high | 42% | 0.25% | 0.35 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.080% | 13.4% | 1869 |
| GPRO@2014-06-26 | GPRO | 0.074% | 12.4% | 1194 |
| SGMS@2004-01-02 | SGMS | -0.049% | -8.1% | 2517 |
| W@2014-10-02 | W | -0.048% | -8.0% | 1540 |
| WFR@2004-01-02 | SUNE | -0.039% | -6.6% | 598 |
| IPOA@2017-09-29 | SPCE | -0.039% | -6.5% | 529 |
| VNDA@2006-04-12 | VNDA | -0.037% | -6.1% | 2072 |
| MAXR@2017-10-10 | MAXR | -0.035% | -5.9% | 733 |
| FPRX@2013-09-18 | FPRX | -0.035% | -5.9% | 1138 |
| DOMO@2018-06-29 | DOMO | -0.035% | -5.9% | 604 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00259 | 171.6% | -0.4446% | -7.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00332 | 95.9% | -0.3182% | -5.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00206 | 130.0% | 0.2674% | 4.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00188 | 119.6% | 0.2253% | 3.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00207 | 101.1% | -0.2093% | -3.5% |  |
| 2015-08-04 | TNET@2014-03-27 | TNET | 0.00493 | -38.8% | -0.1912% | -3.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00145 | 130.4% | -0.1885% | -3.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00249 | 74.3% | -0.1849% | -3.1% |  |
| 2021-03-15 | SJR@2004-01-02 | SJR | 0.00444 | 41.4% | 0.1838% | 3.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00193 | -92.8% | -0.1792% | -3.0% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: 354% of the gross P&L (12% of the absolute contributions); top 10 names: 89%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.04% against -0.45%).
- Against the market: long side 1.60% a year (Sharpe 0.43), short side -2.06% (Sharpe -0.52; positive = its names lagged the market); long share -347%. Raw: long 9.47%, short -9.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 193% | -0.87% | -0.52 | 0.34 |
| mid | 11% | -0.05% | -0.03 | 0.34 |
| high | -104% | 0.47% | 0.38 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APYw@2018-04-27 | APY | 0.127% | -28.3% | 109 |
| AIMT@2015-08-06 | AIMT | -0.099% | 22.0% | 220 |
| VVI@2004-01-02 | VVI | -0.093% | 20.8% | 502 |
| SPB@2010-03-18 | SPB | -0.077% | 17.2% | 621 |
| CLVS@2011-11-16 | CLVS | 0.076% | -16.8% | 519 |
| FPRX@2013-09-18 | FPRX | -0.070% | 15.6% | 314 |
| TAL@2005-10-12 | TAL | -0.069% | 15.3% | 315 |
| SAVE@2011-05-26 | SAVE | -0.069% | 15.3% | 430 |
| INSM@2004-01-02 | INSM | -0.063% | 14.0% | 412 |
| KRYS@2017-09-20 | KRYS | -0.062% | 13.8% | 120 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00535 | 171.6% | -0.9180% | 20.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00398 | 170.8% | 0.6790% | -15.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00455 | 146.0% | -0.6648% | 14.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00455 | 130.4% | -0.5939% | 13.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00433 | 121.7% | -0.5272% | 11.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00512 | -85.4% | -0.4370% | 9.8% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00573 | 74.6% | -0.4274% | 9.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00322 | 124.5% | 0.4007% | -8.9% |  |
| 2016-06-07 | LDRH@2013-10-09 | LDRH | -0.00621 | 63.8% | -0.3965% | 8.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00410 | 95.9% | -0.3936% | 8.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.07 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **52,572**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
