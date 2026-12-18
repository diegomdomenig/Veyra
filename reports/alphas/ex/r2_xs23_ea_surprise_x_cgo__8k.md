# r2_xs23_ea_surprise_x_cgo__8k

Hard non-earnings 8-Ks (XS11's f8H, no 2.02 nearby): reaction z0 = the industry-adjusted return of the filing session over sigma63, clipped +-3; z0 (0.5 + m (1 + 2 |rk CGO|)), m = 1[sign CGO = sign z0] (variant c); decayed over 60 sessions from the next session, truncated at 50 sessions after the filing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.74 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.59 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 21% / 30% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.51 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.85% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.41 |
| best-gross half-life | 5 | 20 |
| Sharpe, gross, unsmoothed | 0.61 | 0.32 |
| residual Sharpe after momentum and reversal | 0.74 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.39 |
| rank IC x 100 | 0.08 | 0.14 |
| IC t-stat | 1.51 | 2.62 |
| P&L t-stat, gross, unsmoothed | 1.79 | 0.94 |
| Sharpe, gross, best-net half-life | 0.64 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.68 | **0.74** | 0.37 | -0.09 | 0.49 |
| unsmoothed (h0) | 0.61 | 0.76 | 0.33 | -0.16 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.21 | 0.10 | 0.05 | -0.03 | -0.07 | 0.78 | -0.00 | 0.43 | 0.22 | -0.34 | -0.37 | -0.24 | -0.29 | 0.28 | 0.72 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.61 | -0.25% | 1.48% | 11.8% |
| 2 | 0.13 | 0.68 | 0.32% | 1.07% | 8.5% |
| 5 | 0.22 | 0.68 | 0.53% | 0.87% | 6.9% |
| 10 | 0.27 | 0.67 | 0.66% | 0.72% | 5.7% |
| 20 | 0.33 | 0.66 | 0.80% | 0.57% | 4.5% |
| 40 | 0.36 | 0.64 | 0.89% | 0.45% | 3.6% |
| 60 | 0.38 | 0.64 | 0.96% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.06 | 0.08 | 0.08 | 0.08 | 0.07 | 0.06 | 0.05 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.06 | 0.06 | 0.07 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | -0.13 | -0.67 | -0.30 | -1.13 | 0.44 | 0.13 |
| 2013 | -0.09 | 0.28 | -0.48 | -0.24 | -1.42 | 0.31 | -0.12 |
| 2014 | 0.05 | 1.47 | 0.80 | 1.47 | 0.43 | 1.25 | 0.85 |
| 2015 | 0.27 | 2.94 | 2.50 | 2.77 | 2.07 | 1.75 | 1.51 |
| 2016 | 0.31 | 0.09 | -0.45 | 0.80 | -0.03 | -1.13 | -1.44 |
| 2017 | 0.18 | 1.22 | 0.63 | 0.77 | -0.14 | 2.29 | 1.97 |
| 2018 | 0.26 | 1.35 | 0.81 | 0.99 | 0.20 | 1.27 | 0.97 |
| 2019 | -0.05 | -0.19 | -0.65 | -0.34 | -1.07 | -0.54 | -0.81 |
| 2020 | -0.10 | 0.60 | 0.32 | 0.59 | 0.17 | 0.43 | 0.26 |
| 2021 | 0.13 | -0.36 | -0.81 | -0.15 | -0.85 | 0.93 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.68

- Top 1% of name-days: -24% of the gross P&L (21% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.39% against 1.65%).
- Against the market: long side 0.42% a year (Sharpe 0.31), short side 1.24% (Sharpe 0.73; positive = its names lagged the market); long share 25%. Raw: long 8.26%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.39% | 0.34 | 0.30 |
| mid | 67% | 1.11% | 0.91 | 0.33 |
| high | 9% | 0.14% | 0.10 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.081% | 4.9% | 1340 |
| RETA@2016-05-26 | RETA | 0.076% | 4.6% | 838 |
| IMMU@2004-01-02 |  | 0.074% | 4.5% | 926 |
| TDSC@2004-01-02 | DDD | 0.071% | 4.3% | 2434 |
| WLL@2004-01-02 | WLL | -0.067% | -4.1% | 1950 |
| GME@2004-01-02 | GME | 0.066% | 4.0% | 2283 |
| ANAC@2010-11-24 |  | 0.053% | 3.2% | 568 |
| STRP@2013-08-01 |  | 0.049% | 3.0% | 426 |
| SPWRA@2008-09-30 | SPWR | 0.049% | 2.9% | 2331 |
| BCEI@2011-12-15 |  | 0.049% | 2.9% | 1539 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00492 | -75.9% | 0.3736% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00140 | 230.9% | -0.3241% | -2.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00427 | 74.6% | -0.3189% | -1.9% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00437 | -71.8% | 0.3139% | 1.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00529 | 57.0% | 0.3017% | 1.8% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00413 | -68.0% | 0.2809% | 1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00270 | 103.9% | 0.2804% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00094 | 295.4% | 0.2782% | 1.7% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.00525 | -52.4% | 0.2747% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00174 | 151.2% | 0.2628% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: -71% of the gross P&L (16% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.24% against 1.48%).
- Against the market: long side 0.47% a year (Sharpe 0.34), short side 1.00% (Sharpe 0.55; positive = its names lagged the market); long share 32%. Raw: long 8.31%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.47% | 0.39 | 0.30 |
| mid | 63% | 0.93% | 0.74 | 0.33 |
| high | 5% | 0.08% | 0.06 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | 0.085% | 5.7% | 628 |
| GME@2004-01-02 | GME | 0.077% | 5.2% | 1330 |
| RETA@2016-05-26 | RETA | 0.076% | 5.1% | 547 |
| TDSC@2004-01-02 | DDD | 0.071% | 4.8% | 1373 |
| ANAC@2010-11-24 |  | 0.066% | 4.5% | 407 |
| INSP@2004-01-02 | BCOR | 0.066% | 4.4% | 1960 |
| IMMU@2004-01-02 |  | 0.062% | 4.2% | 810 |
| ERI@2014-09-22 | CZR | -0.062% | -4.2% | 873 |
| VVUS@2004-01-02 | VVUS | 0.061% | 4.2% | 547 |
| BCEI@2011-12-15 |  | 0.060% | 4.0% | 1145 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00547 | 77.5% | 0.4238% | 2.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00377 | 87.7% | -0.3304% | -2.2% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00552 | 57.0% | 0.3145% | 2.1% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00412 | -75.9% | 0.3127% | 2.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00548 | -55.0% | 0.3013% | 2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00212 | 134.8% | 0.2865% | 1.9% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00479 | -57.8% | -0.2768% | -1.9% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00435 | -63.6% | -0.2765% | -1.9% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00570 | -48.4% | 0.2761% | 1.9% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00434 | 62.4% | -0.2704% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.14 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **60,664**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
