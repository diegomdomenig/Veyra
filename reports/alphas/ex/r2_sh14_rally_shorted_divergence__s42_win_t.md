# r2_sh14_rally_shorted_divergence__s42_win_t

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168): among the top fifth of RR_42 / sigma only, score -T (gated).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.34 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 17% / -3% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.27 |
| residual Sharpe after momentum and reversal | 0.34 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.35 |
| rank IC x 100 | 0.02 | 0.01 |
| IC t-stat | 0.36 | 0.10 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.85 |
| Sharpe, gross, best-net half-life | 0.49 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.34** | 0.08 | 0.03 | 0.08 |
| unsmoothed (h0) | 0.27 | 0.19 | 0.07 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.15 | 0.05 | 0.03 | -0.06 | 0.10 | 0.23 | -0.07 | 0.03 | 0.13 | -0.11 | -0.07 | -0.09 | -0.03 | 0.14 | 0.14 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.04 | 0.27 | -4.51% | 4.86% | 38.6% |
| 2 | -0.93 | 0.27 | -1.88% | 2.17% | 17.2% |
| 5 | -0.55 | 0.33 | -1.02% | 1.39% | 11.0% |
| 10 | -0.35 | 0.36 | -0.60% | 0.97% | 7.7% |
| 20 | -0.17 | 0.42 | -0.27% | 0.67% | 5.3% |
| 40 | -0.04 | 0.48 | -0.06% | 0.48% | 3.8% |
| 60 | 0.00 | 0.49 | 0.00% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.01 | -0.01 | -0.01 | 0.03 | 0.08 | 0.09 | 0.05 | 0.04 | 0.09 | 0.06 | 0.09 | 0.05 | 0.07 | 0.05 | 0.06 | 0.03 | 0.02 | 0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.22 | -0.34 | 1.01 | -1.94 | 0.22 | -0.34 |
| 2013 | 0.10 | -0.49 | -1.13 | 0.64 | -2.33 | -0.49 | -1.13 |
| 2014 | 0.34 | 0.57 | 0.01 | 1.75 | -1.27 | 0.57 | 0.01 |
| 2015 | -0.26 | 0.37 | -0.18 | -0.26 | -3.00 | 0.37 | -0.18 |
| 2016 | 0.07 | 1.22 | 0.66 | 0.38 | -2.07 | 1.22 | 0.66 |
| 2017 | -0.09 | 2.32 | 1.75 | -0.34 | -3.31 | 2.32 | 1.75 |
| 2018 | 0.22 | 2.41 | 1.88 | 3.47 | 0.60 | 2.41 | 1.88 |
| 2019 | -0.13 | -1.22 | -1.79 | -0.26 | -2.38 | -1.22 | -1.79 |
| 2020 | -0.09 | -0.64 | -0.94 | -0.79 | -2.18 | -0.64 | -0.94 |
| 2021 | -0.07 | 1.33 | 0.83 | -0.79 | -2.83 | 1.33 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: 17% of the gross P&L (17% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.65% against 0.67%).
- Against the market: long side 0.32% a year (Sharpe 0.16), short side 0.38% (Sharpe 0.22; positive = its names lagged the market); long share 46%. Raw: long 8.15%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -69% | -0.46% | -0.59 | 0.28 |
| mid | 117% | 0.78% | 0.89 | 0.34 |
| high | 52% | 0.35% | 0.44 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | -0.068% | -10.1% | 2517 |
| IMMU@2004-01-02 |  | 0.063% | 9.4% | 892 |
| SQ@2015-11-19 | SQ | -0.061% | -9.0% | 1251 |
| ACAD@2004-05-27 | ACAD | -0.054% | -8.0% | 2211 |
| TWST@2018-10-31 | TWST | 0.051% | 7.6% | 413 |
| AAOI@2013-09-26 | AAOI | 0.048% | 7.2% | 1436 |
| CCw@2015-06-19 | CC | 0.047% | 7.1% | 1356 |
| SEDG@2015-03-26 | SEDG | 0.047% | 7.0% | 1195 |
| GME@2004-01-02 | GME | -0.046% | -6.9% | 2251 |
| SNTS@2004-04-01 |  | -0.046% | -6.9% | 337 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00442 | 98.0% | 0.4335% | 6.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00239 | 101.1% | -0.2412% | -3.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1891% | -2.8% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00259 | -69.6% | -0.1801% | -2.7% |  |
| 2017-11-02 | KEM@2010-06-22 | KEM | -0.00496 | -35.6% | 0.1765% | 2.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00226 | 77.5% | 0.1750% | 2.6% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00154 | 108.3% | -0.1673% | -2.5% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00290 | -53.9% | -0.1560% | -2.3% |  |
| 2016-05-03 | RYAM@2014-06-30 | RYAM | -0.00398 | 34.7% | -0.1383% | -2.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00154 | -89.9% | -0.1380% | -2.1% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 9% of the gross P&L (11% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.72% against 0.60%).
- Against the market: long side -0.59% a year (Sharpe -0.16), short side 1.20% (Sharpe 0.34; positive = its names lagged the market); long share -96%. Raw: long 7.26%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -75% | -0.45% | -0.32 | 0.29 |
| mid | 117% | 0.70% | 0.51 | 0.34 |
| high | 59% | 0.35% | 0.29 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.094% | -15.6% | 342 |
| PARR@2014-07-22 | PARR | -0.062% | -10.3% | 89 |
| AVII@2004-01-02 | SRPT | -0.061% | -10.1% | 615 |
| OMCL@2004-01-02 | OMCL | -0.059% | -9.8% | 791 |
| EBIX@2004-01-02 | EBIX | 0.059% | 9.7% | 638 |
| VIR@2019-10-11 | VIR | -0.058% | -9.7% | 57 |
| OSTK@2004-01-02 | OSTK | 0.057% | 9.4% | 492 |
| RETA@2016-05-26 | RETA | 0.056% | 9.3% | 155 |
| WLK@2004-08-11 | WLK | 0.056% | 9.3% | 754 |
| APA@2004-01-02 | APA | -0.055% | -9.2% | 349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00664 | 193.5% | -1.2843% | -21.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00569 | 74.3% | -0.4226% | -7.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00524 | -75.9% | 0.3973% | 6.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00396 | 96.0% | 0.3798% | 6.3% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.00644 | 56.9% | 0.3667% | 6.1% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00657 | -53.9% | -0.3538% | -5.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00614 | 57.0% | 0.3500% | 5.8% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00533 | 64.4% | -0.3431% | -5.7% |  |
| 2015-10-29 | LOCK@2012-10-03 | LOCK | -0.00691 | 43.9% | -0.3032% | -5.0% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00415 | 70.0% | 0.2909% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.05 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **55,526**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
