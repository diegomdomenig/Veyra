# r2_ps14_liq_matched_horizon_rev__1530_fast_z10

-Z_10 ending at 15:30 only in the fastest third of slow (sharp test at 15:30).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.30 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.79 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 101% / 18% / -6% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 1.07% |
| daily turnover | 12.7% |
| cost-model cost a year | 5.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.67% / 1.24% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.47 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.58 | 0.44 |
| residual Sharpe after momentum and reversal | 0.30 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.55 |
| rank IC x 100 | 0.06 | 0.08 |
| IC t-stat | 0.60 | 0.70 |
| P&L t-stat, gross, unsmoothed | 1.56 | 1.28 |
| Sharpe, gross, best-net half-life | 0.58 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.13 |
| best-net half-life | 10 | 10 |
| style R² | 0.46 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.66 | **0.30** | -0.22 | 0.90 | 0.47 |
| unsmoothed (h0) | 0.58 | -0.08 | -0.07 | 1.25 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | 0.03 | -0.09 | 0.05 | 0.22 | -0.27 | -0.50 | -0.03 | -0.30 | 0.16 | 0.26 | 0.15 | 0.18 | -0.03 | 0.46 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.58 | -2.44% | 5.47% | 43.4% |
| 2 | 0.06 | 0.64 | 0.32% | 2.84% | 22.5% |
| 5 | 0.21 | 0.66 | 1.06% | 2.09% | 16.6% |
| 10 | 0.21 | 0.58 | 1.07% | 1.61% | 12.7% |
| 20 | 0.03 | 0.31 | 0.15% | 1.22% | 9.7% |
| 40 | -0.20 | 0.02 | -1.09% | 0.96% | 7.6% |
| 60 | -0.32 | -0.12 | -1.76% | 0.85% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.01 | 0.01 | -0.02 | -0.04 | -0.07 | -0.01 | -0.00 | -0.06 | -0.06 | 0.01 | -0.04 | -0.08 | -0.12 | -0.15 | -0.13 | -0.11 | -0.11 | -0.16 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 2.56 | 1.78 | 1.56 | -0.46 | 2.66 | 2.08 |
| 2013 | 0.34 | -0.84 | -1.63 | 0.87 | -1.27 | -1.20 | -1.78 |
| 2014 | -0.08 | -0.79 | -1.34 | -0.57 | -1.96 | -1.19 | -1.58 |
| 2015 | -0.24 | -0.34 | -0.85 | -0.31 | -1.60 | -0.45 | -0.84 |
| 2016 | 0.08 | 1.84 | 1.26 | 0.37 | -1.10 | 1.80 | 1.35 |
| 2017 | 0.25 | 1.01 | 0.24 | 0.64 | -1.31 | 0.92 | 0.34 |
| 2018 | 0.31 | 0.63 | -0.14 | 2.71 | 0.74 | 0.16 | -0.41 |
| 2019 | -0.36 | 0.39 | -0.24 | -1.14 | -2.67 | 0.82 | 0.34 |
| 2020 | 0.23 | 1.40 | 1.17 | 1.56 | 1.08 | 1.32 | 1.13 |
| 2021 | 0.06 | 0.73 | 0.37 | 0.35 | -0.42 | 0.72 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.66

- Top 1% of name-days: 101% of the gross P&L (18% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 3.83% against 3.40%).
- Against the market: long side 1.89% a year (Sharpe 0.37), short side 1.49% (Sharpe 0.40; positive = its names lagged the market); long share 56%. Raw: long 9.77%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.76% | 0.43 | 0.25 |
| mid | 55% | 1.88% | 0.80 | 0.40 |
| high | 22% | 0.75% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.128% | -3.8% | 2014 |
| BOOT@2014-10-30 | BOOT | -0.094% | -2.8% | 1471 |
| INSM@2004-01-02 | INSM | 0.087% | 2.6% | 2055 |
| ITCI@2014-01-31 | ITCI | -0.083% | -2.4% | 1595 |
| AMC@2013-12-18 | AMC | -0.070% | -2.1% | 946 |
| CRBP@2015-04-16 | CRBP | 0.067% | 2.0% | 859 |
| TGI@2004-01-02 | TGI | 0.067% | 2.0% | 2517 |
| INGN@2014-02-14 | INGN | -0.067% | -2.0% | 1616 |
| X@2004-01-02 | X | -0.063% | -1.8% | 2517 |
| MUR@2004-01-02 | MUR | 0.063% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00458 | 281.1% | -1.2870% | -3.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00440 | 193.5% | -0.8512% | -2.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00576 | 95.2% | -0.5489% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00374 | 134.8% | -0.5037% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00425 | 112.4% | -0.4778% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00260 | 171.6% | 0.4461% | 1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00322 | 130.4% | 0.4198% | 1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00295 | 140.1% | 0.4135% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00224 | 168.1% | -0.3772% | -1.1% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00493 | -75.9% | 0.3743% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 3.58% against 3.28%).
- Against the market: long side 1.71% a year (Sharpe 0.30), short side 1.57% (Sharpe 0.39; positive = its names lagged the market); long share 52%. Raw: long 9.59%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.98% | 0.47 | 0.25 |
| mid | 52% | 1.71% | 0.67 | 0.40 |
| high | 18% | 0.59% | 0.24 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.101% | -3.1% | 1984 |
| GME@2004-01-02 | GME | -0.099% | -3.0% | 2284 |
| ITCI@2014-01-31 | ITCI | -0.098% | -3.0% | 1149 |
| MGNX@2013-10-10 | MGNX | 0.078% | 2.4% | 1502 |
| CWEI@2004-01-02 | CWEI | -0.075% | -2.3% | 778 |
| TDSC@2004-01-02 | DDD | -0.073% | -2.2% | 2419 |
| DSW@2005-06-29 | DBI | 0.063% | 1.9% | 1823 |
| KRYS@2017-09-20 | KRYS | 0.062% | 1.9% | 274 |
| INSM@2004-01-02 | INSM | 0.062% | 1.9% | 1548 |
| ZAGG@2009-11-10 | ZAGG | 0.061% | 1.9% | 1087 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00325 | 281.1% | -0.9129% | -2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00339 | 193.5% | -0.6556% | -2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00340 | 134.8% | -0.4582% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00312 | 145.0% | 0.4525% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00147 | 295.4% | 0.4339% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00230 | 168.1% | -0.3862% | -1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00309 | 119.6% | 0.3693% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00212 | 171.6% | 0.3640% | 1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00379 | 95.2% | -0.3610% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00321 | 112.4% | -0.3603% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.09 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **11,188**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
