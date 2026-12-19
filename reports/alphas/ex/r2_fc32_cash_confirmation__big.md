# r2_fc32_cash_confirmation__big

The main where |e| > 1/3 (|eps_sue| > 1); other names neutral (FC32 d).

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.19 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -367% / 18% / -13% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 5.65 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0081 / 5.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / -0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.06 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.08 | -0.02 |
| residual Sharpe after momentum and reversal | -0.07 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.12 |
| rank IC x 100 | 0.36 | 0.43 |
| IC t-stat | 5.65 | 5.98 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.07 |
| Sharpe, gross, best-net half-life | 0.15 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.18 |
| best-net half-life | 60 | 20 |
| style R² | 0.41 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **-0.07** | 0.28 | -0.02 | 0.36 |
| unsmoothed (h0) | -0.08 | -0.32 | 0.31 | -0.02 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.18 | -0.04 | 0.04 | -0.03 | -0.08 | 0.55 | 0.01 | 0.17 | 0.16 | -0.17 | -0.20 | 0.05 | -0.10 | 0.25 | 0.41 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | -0.08 | -1.68% | 1.21% | 9.6% |
| 2 | -0.50 | -0.08 | -1.27% | 0.82% | 6.5% |
| 5 | -0.38 | -0.02 | -0.94% | 0.65% | 5.1% |
| 10 | -0.28 | 0.04 | -0.68% | 0.54% | 4.3% |
| 20 | -0.19 | 0.11 | -0.43% | 0.45% | 3.6% |
| 40 | -0.14 | 0.14 | -0.32% | 0.37% | 2.9% |
| 60 | -0.13 | 0.15 | -0.28% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.34 | 0.34 | 0.34 | 0.33 | 0.33 | 0.34 | 0.34 | 0.32 | 0.33 | 0.33 | 0.32 | 0.32 | 0.31 | 0.30 | 0.29 | 0.31 | 0.32 | 0.33 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 0.99 | 0.71 | 0.44 | -0.17 | 0.99 | 0.71 |
| 2013 | 0.01 | -1.18 | -1.54 | -2.42 | -3.24 | -1.18 | -1.54 |
| 2014 | 0.53 | 0.35 | -0.10 | 0.18 | -0.70 | 0.35 | -0.10 |
| 2015 | 0.97 | 1.00 | 0.74 | 1.08 | 0.52 | 1.00 | 0.74 |
| 2016 | 0.33 | -0.24 | -0.55 | -0.63 | -1.30 | -0.24 | -0.55 |
| 2017 | 0.66 | 0.45 | 0.15 | 1.05 | 0.41 | 0.45 | 0.15 |
| 2018 | 0.10 | 0.02 | -0.31 | -0.12 | -0.82 | 0.02 | -0.31 |
| 2019 | -0.24 | -2.53 | -2.88 | -2.61 | -3.25 | -2.53 | -2.88 |
| 2020 | 0.04 | -0.31 | -0.50 | -0.82 | -1.16 | -0.31 | -0.50 |
| 2021 | 0.85 | 2.35 | 2.07 | 2.92 | 2.32 | 2.35 | 2.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -367% of the gross P&L (18% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.39% against 0.31%).
- Against the market: long side 0.61% a year (Sharpe 0.40), short side -0.30% (Sharpe -0.21; positive = its names lagged the market); long share 198%. Raw: long 8.48%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.04% | -0.04 | 0.27 |
| mid | 34% | 0.11% | 0.09 | 0.32 |
| high | 79% | 0.25% | 0.19 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPS@2004-01-02 | GPS | -0.082% | -26.2% | 2517 |
| CRM@2004-06-23 | CRM | -0.070% | -22.6% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.061% | -19.4% | 2517 |
| ESV@2004-01-02 |  | 0.059% | 18.9% | 1658 |
| HD@2004-01-02 | HD | 0.057% | 18.2% | 2517 |
| CF@2005-08-11 | CF | 0.057% | 18.1% | 2517 |
| CENX@2004-01-02 | CENX | -0.055% | -17.4% | 1380 |
| HPQ@2004-01-02 | HPQ | 0.054% | 17.2% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.051% | -16.3% | 1767 |
| AAPL@2004-01-02 | AAPL | 0.050% | 16.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00278 | 171.6% | -0.4769% | -15.3% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | 0.00782 | -39.7% | -0.3103% | -9.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00217 | 121.7% | -0.2640% | -8.5% |  |
| 2020-03-17 | DBD@2004-01-02 | DBD | 0.00518 | 49.4% | 0.2559% | 8.2% |  |
| 2012-01-31 | RSH@2004-01-02 | RSH | -0.00858 | -29.8% | 0.2557% | 8.2% |  |
| 2012-06-07 | MW@2004-01-02 | MW | 0.01272 | -18.9% | -0.2402% | -7.7% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00343 | -69.6% | 0.2388% | 7.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00277 | -84.5% | 0.2342% | 7.5% | yes |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.01109 | -19.7% | 0.2186% | 7.0% |  |
| 2012-04-27 | AMZN@2004-01-02 | AMZN | -0.01385 | 15.7% | -0.2181% | -7.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 1106% of the gross P&L (13% of the absolute contributions); top 10 names: 114%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.13% against -0.21%).
- Against the market: long side 0.44% a year (Sharpe 0.21), short side -0.67% (Sharpe -0.36; positive = its names lagged the market); long share -188%. Raw: long 8.37%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | -0.04% | -0.03 | 0.27 |
| mid | 302% | -0.64% | -0.42 | 0.33 |
| high | -219% | 0.47% | 0.30 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.150% | -70.3% | 706 |
| GPS@2004-01-02 | GPS | -0.101% | 47.3% | 1197 |
| NVAX@2004-01-02 | NVAX | -0.091% | 42.8% | 648 |
| FSLR@2006-11-17 | FSLR | 0.073% | -34.4% | 531 |
| TSRO@2012-06-28 |  | -0.072% | 34.0% | 396 |
| ATW@2004-01-02 |  | -0.071% | 33.2% | 638 |
| UNXLD@2010-12-10 | UNXL | -0.070% | 32.6% | 230 |
| UNFI@2004-01-02 | UNFI | 0.067% | -31.5% | 351 |
| STRP@2013-08-01 |  | -0.064% | 30.1% | 181 |
| FATE@2013-10-01 | FATE | -0.064% | 30.0% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00622 | 92.5% | 0.5749% | -27.0% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.02468 | 18.5% | -0.4576% | 21.5% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.02341 | 18.8% | -0.4398% | 20.7% |  |
| 2012-02-02 | GPS@2004-01-02 | GPS | -0.03499 | 10.6% | -0.3724% | 17.5% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.00795 | 44.0% | -0.3495% | 16.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00230 | 151.2% | -0.3484% | 16.4% |  |
| 2013-02-08 | NUAN@2004-01-02 | NUAN | 0.01869 | -18.5% | -0.3464% | 16.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00295 | 112.2% | -0.3312% | 15.6% |  |
| 2012-02-23 | DDS@2004-01-02 | DDS | 0.02974 | 10.8% | 0.3208% | -15.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00290 | 108.0% | -0.3130% | 14.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.19 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **77,394**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
