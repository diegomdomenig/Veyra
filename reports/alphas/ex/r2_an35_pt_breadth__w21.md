# r2_an35_pt_breadth__w21

As main over the last 21 sessions.

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.33 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -59% / 17% / 34% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 52% |
| event IC (scored names only), mean / t-stat | 0.0071 / 3.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.23 | 0.28 |
| residual Sharpe after momentum and reversal | 0.33 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.41 |
| rank IC x 100 | 0.15 | 0.25 |
| IC t-stat | 1.72 | 2.39 |
| P&L t-stat, gross, unsmoothed | 0.71 | 0.84 |
| Sharpe, gross, best-net half-life | 0.49 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.77 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.33** | 0.68 | -0.00 | 0.78 |
| unsmoothed (h0) | 0.23 | 0.14 | 0.42 | -0.12 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | 0.15 | 0.05 | -0.03 | -0.05 | 0.82 | -0.02 | 0.36 | 0.21 | -0.38 | -0.33 | -0.30 | -0.25 | 0.28 | 0.77 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.23 | -1.79% | 2.23% | 17.7% |
| 2 | -0.46 | 0.14 | -1.35% | 1.52% | 12.1% |
| 5 | -0.28 | 0.21 | -0.82% | 1.20% | 9.5% |
| 10 | -0.09 | 0.31 | -0.26% | 0.93% | 7.4% |
| 20 | 0.08 | 0.38 | 0.26% | 0.68% | 5.4% |
| 40 | 0.22 | 0.45 | 0.75% | 0.51% | 4.0% |
| 60 | 0.29 | 0.49 | 1.00% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.16 | 0.16 | 0.13 | 0.13 | 0.10 | 0.12 | 0.14 | 0.16 | 0.15 | 0.16 | 0.17 | 0.22 | 0.24 | 0.26 | 0.25 | 0.25 | 0.20 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.21 | -0.45 | -0.66 | -1.76 | -0.21 | -0.45 |
| 2013 | 0.44 | 1.53 | 1.23 | 1.81 | 0.57 | 1.53 | 1.23 |
| 2014 | 0.14 | 1.15 | 0.81 | 1.19 | 0.02 | 1.15 | 0.81 |
| 2015 | -0.13 | 0.90 | 0.66 | 1.38 | 0.38 | 0.90 | 0.66 |
| 2016 | -0.12 | -0.76 | -1.04 | -1.18 | -2.18 | -0.76 | -1.04 |
| 2017 | -0.40 | 1.08 | 0.84 | 1.24 | 0.41 | 1.08 | 0.84 |
| 2018 | 0.07 | 0.94 | 0.73 | 0.03 | -0.88 | 0.94 | 0.73 |
| 2019 | 0.45 | -0.75 | -0.93 | -0.19 | -1.01 | -0.75 | -0.93 |
| 2020 | 0.27 | 0.43 | 0.30 | -0.48 | -1.01 | 0.43 | 0.30 |
| 2021 | 0.59 | 1.29 | 1.12 | 0.11 | -0.65 | 1.29 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: -59% of the gross P&L (17% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.63% against 1.69%).
- Against the market: long side 1.08% a year (Sharpe 0.46), short side 0.61% (Sharpe 0.34; positive = its names lagged the market); long share 64%. Raw: long 8.95%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.06% | 0.09 | 0.17 |
| mid | 32% | 0.54% | 0.45 | 0.31 |
| high | 64% | 1.09% | 0.42 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.094% | 5.6% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.084% | 5.0% | 2517 |
| SQ@2015-11-19 | SQ | 0.081% | 4.8% | 1279 |
| AMD@2004-01-02 | AMD | 0.077% | 4.5% | 1532 |
| AMZN@2004-01-02 | AMZN | 0.064% | 3.8% | 2517 |
| FB@2012-05-18 | FB | 0.063% | 3.7% | 2162 |
| ZYNE@2015-08-05 | ZYNE | -0.058% | -3.4% | 613 |
| ESPR@2013-06-26 | ESPR | 0.058% | 3.4% | 1762 |
| NVAX@2004-01-02 | NVAX | 0.055% | 3.3% | 985 |
| SHOP@2015-05-21 | SHOP | 0.055% | 3.3% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00923 | -35.5% | 0.3277% | 1.9% |  |
| 2017-11-07 | PTBI@2014-12-19 | ABEO | 0.02622 | -12.1% | -0.3177% | -1.9% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00423 | 71.9% | -0.3040% | -1.8% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00348 | 72.7% | 0.2527% | 1.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00294 | 85.8% | -0.2526% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00145 | 171.6% | -0.2489% | -1.5% |  |
| 2017-12-11 | OSTK@2004-01-02 | OSTK | 0.01017 | 22.0% | 0.2238% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00144 | 145.0% | 0.2084% | 1.2% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00260 | 78.6% | -0.2043% | -1.2% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00375 | 52.5% | -0.1966% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 22% of the gross P&L (15% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.57% against 0.69%).
- Against the market: long side 0.83% a year (Sharpe 0.37), short side -0.14% (Sharpe -0.07; positive = its names lagged the market); long share 121%. Raw: long 8.71%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.22% | 0.24 | 0.14 |
| mid | 38% | 0.26% | 0.18 | 0.29 |
| high | 30% | 0.21% | 0.09 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.116% | 16.9% | 2315 |
| NVDA@2004-01-02 | NVDA | 0.114% | 16.6% | 2187 |
| LCC@2005-09-27 | AAL | -0.089% | -13.0% | 1699 |
| GPRO@2014-06-26 | GPRO | 0.088% | 12.8% | 779 |
| CMG@2006-01-26 | CMG | 0.080% | 11.7% | 2344 |
| MRTX@2013-07-15 | MRTX | 0.076% | 11.1% | 645 |
| CENX@2004-01-02 | CENX | 0.060% | 8.8% | 776 |
| ACAD@2004-05-27 | ACAD | 0.060% | 8.7% | 1065 |
| PBYI@2012-10-19 | PBYI | 0.056% | 8.2% | 704 |
| LEAF@2013-10-16 | OMF | -0.054% | -7.9% | 931 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.02105 | -34.1% | -0.7174% | -10.5% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00915 | -57.4% | 0.5255% | 7.7% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.01773 | -27.9% | 0.4951% | 7.2% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.02272 | 20.8% | 0.4723% | 6.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00625 | 73.9% | 0.4613% | 6.7% |  |
| 2017-10-26 | CELG@2004-01-02 | CELG | -0.02712 | -16.4% | 0.4440% | 6.5% |  |
| 2017-09-11 | TSLA@2010-06-29 | TSLA | 0.07021 | 5.9% | 0.4149% | 6.1% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.00717 | -57.4% | 0.4115% | 6.0% |  |
| 2017-10-31 | UARM@2005-11-18 | UA | -0.01885 | -21.8% | 0.4106% | 6.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00411 | -92.8% | 0.3809% | 5.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.31 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **92,451**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
