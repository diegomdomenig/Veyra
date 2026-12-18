# r2_ea4_rev_surp_z__first21_o84vs

EA4 own scale, inverse-volatility sizing, held for the first 21 sessions after the release only (complement of __skip21_o84vs).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.80 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.90 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 20% / -7% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 4.02 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0060 / 3.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / -0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.69 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.56 | 0.58 |
| residual Sharpe after momentum and reversal | 0.80 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.75 |
| rank IC x 100 | 0.28 | 0.30 |
| IC t-stat | 4.02 | 3.99 |
| P&L t-stat, gross, unsmoothed | 1.77 | 1.89 |
| Sharpe, gross, best-net half-life | 0.77 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.84 | **0.80** | 0.22 | -0.01 | 0.38 |
| unsmoothed (h0) | 0.56 | 0.48 | 0.22 | -0.02 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | 0.18 | 0.06 | -0.05 | 0.07 | 0.69 | -0.02 | 0.40 | 0.12 | -0.39 | -0.34 | -0.28 | -0.26 | 0.40 | 0.60 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.56 | -1.92% | 3.06% | 24.3% |
| 2 | -0.32 | 0.76 | -0.60% | 1.81% | 14.4% |
| 5 | -0.01 | 0.84 | -0.01% | 1.13% | 9.0% |
| 10 | 0.17 | 0.80 | 0.26% | 0.72% | 5.7% |
| 20 | 0.30 | 0.77 | 0.46% | 0.51% | 4.1% |
| 40 | 0.39 | 0.76 | 0.67% | 0.42% | 3.3% |
| 60 | 0.44 | 0.77 | 0.79% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.29 | 0.32 | 0.32 | 0.30 | 0.31 | 0.35 | 0.36 | 0.33 | 0.30 | 0.31 | 0.32 | 0.30 | 0.27 | 0.30 | 0.29 | 0.28 | 0.27 | 0.29 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.25 | 1.28 | 0.60 | 0.79 | -0.35 | 0.63 | 0.21 |
| 2014 | 0.33 | 1.62 | 0.05 | 1.65 | -0.46 | 1.93 | 1.26 |
| 2015 | 0.14 | 0.71 | -0.22 | 0.54 | -1.08 | 1.65 | 1.27 |
| 2016 | 0.07 | -0.78 | -2.02 | -0.32 | -2.16 | -1.84 | -2.23 |
| 2017 | 0.35 | 0.60 | -0.55 | 0.42 | -1.32 | 2.14 | 1.69 |
| 2018 | 0.27 | 0.57 | -0.45 | 0.50 | -1.02 | 1.61 | 1.19 |
| 2019 | 0.40 | 0.21 | -0.69 | -1.19 | -2.64 | -0.39 | -0.75 |
| 2020 | 0.27 | 1.80 | 1.22 | 1.40 | 0.42 | 0.78 | 0.56 |
| 2021 | 0.45 | 1.41 | 0.59 | 1.40 | 0.02 | 1.96 | 1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.84

- Top 1% of name-days: 10% of the gross P&L (20% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.43% against 1.33%).
- Against the market: long side 1.51% a year (Sharpe 0.84), short side -0.19% (Sharpe -0.11; positive = its names lagged the market); long share 114%. Raw: long 7.75%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.29% | 0.38 | 0.24 |
| mid | 39% | 0.53% | 0.62 | 0.27 |
| high | 39% | 0.52% | 0.57 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IHS@2005-11-11 | INFO | -0.119% | -8.9% | 2149 |
| OXM@2004-01-02 | OXM | -0.075% | -5.6% | 2092 |
| GME@2004-01-02 | GME | -0.062% | -4.7% | 1847 |
| METH@2004-01-09 | MEI | 0.058% | 4.3% | 2032 |
| AVAV@2007-01-23 | AVAV | 0.053% | 3.9% | 2145 |
| RIMM@2004-01-02 | BB | -0.052% | -3.9% | 1829 |
| BOBE@2004-01-02 |  | 0.052% | 3.9% | 1160 |
| SIG@2004-11-16 | SIG | 0.050% | 3.7% | 2038 |
| ADSK@2004-01-02 | ADSK | 0.049% | 3.7% | 2154 |
| AZZ@2004-01-02 | AZZ | -0.049% | -3.6% | 2009 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.12517 | 5.7% | 0.7126% | 5.3% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | 0.01646 | 30.3% | 0.4984% | 3.7% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.20604 | -2.2% | 0.4536% | 3.4% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.15122 | -2.2% | -0.3348% | -2.5% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.10159 | -3.2% | -0.3207% | -2.4% |  |
| 2013-06-14 | VRNT@2004-01-02 | VRNT | 0.20604 | -1.5% | -0.3163% | -2.4% |  |
| 2017-07-20 | SHLM@2004-01-02 | SHLM | 0.01809 | -16.7% | -0.3025% | -2.3% |  |
| 2013-06-21 | VRNT@2004-01-02 | VRNT | 0.10884 | 2.7% | 0.2951% | 2.2% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01040 | 27.8% | -0.2889% | -2.2% |  |
| 2013-06-24 | DBRN@2004-01-02 | ASNA | -0.13060 | -2.1% | 0.2696% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 31% of the gross P&L (21% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.39% against 1.35%).
- Against the market: long side 1.44% a year (Sharpe 0.57), short side -0.09% (Sharpe -0.04; positive = its names lagged the market); long share 106%. Raw: long 7.68%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.06% | -0.04 | 0.24 |
| mid | 51% | 0.69% | 0.50 | 0.27 |
| high | 53% | 0.72% | 0.50 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IHS@2005-11-11 | INFO | -0.185% | -13.6% | 693 |
| COUP@2016-10-06 | COUP | 0.161% | 11.9% | 311 |
| CASY@2004-01-02 | CASY | -0.133% | -9.8% | 660 |
| ORCL@2004-01-02 | ORCL | -0.130% | -9.6% | 707 |
| SGH@2017-05-24 | SGH | -0.119% | -8.8% | 231 |
| RH@2012-11-02 | RH | 0.115% | 8.5% | 613 |
| MDB@2017-10-19 | MDB | 0.112% | 8.3% | 269 |
| CMN@2004-01-02 |  | 0.100% | 7.4% | 613 |
| BOBE@2004-01-02 | BOBE | 0.097% | 7.2% | 383 |
| STZ@2004-01-02 | STZ | 0.095% | 7.0% | 641 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01503 | 51.9% | 0.7797% | 5.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00787 | 81.1% | 0.6381% | 4.7% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.10329 | 5.7% | 0.5881% | 4.4% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.02348 | 24.8% | -0.5825% | -4.3% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01886 | 27.8% | -0.5239% | -3.9% |  |
| 2013-07-11 | RHAT@2004-01-02 | RHT | 0.09036 | 4.6% | 0.4188% | 3.1% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.01946 | 21.2% | -0.4130% | -3.1% |  |
| 2020-04-14 | COUP@2016-10-06 | COUP | 0.02771 | 14.2% | 0.3929% | 2.9% |  |
| 2016-01-14 | PRGS@2004-01-02 | PRGS | 0.04997 | 7.8% | 0.3899% | 2.9% |  |
| 2020-06-26 | BLI@2004-01-02 | BIG | 0.01432 | 27.1% | 0.3887% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.34 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **31,096**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
