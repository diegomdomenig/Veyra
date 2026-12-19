# r2_an14_rc_valuation_vs_fundamental__dn_hard

Hard downgrades: new target at or below the price (U <= 0), short leg against every other universe name at 0 (ungated rank), DECAY 42.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.14 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.02 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2931% / 20% / -380% |
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -0.75 |
| IC t-stat (Newey-West, 10 lags) | -2.36 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0105 / -3.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.41% / 0.48% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.31 | -0.17 |
| residual Sharpe after momentum and reversal | -0.14 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.18 |
| rank IC x 100 | -0.37 | -0.16 |
| IC t-stat | -2.36 | -1.22 |
| P&L t-stat, gross, unsmoothed | -1.04 | -0.55 |
| Sharpe, gross, best-net half-life | 0.04 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.04 | **-0.14** | 0.14 | 0.03 | 0.11 |
| unsmoothed (h0) | -0.31 | -0.40 | 0.11 | 0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.04 | 0.12 | -0.07 | 0.09 | -0.19 | 0.33 | -0.11 | 0.21 | 0.02 | -0.13 | -0.12 | -0.11 | -0.14 | 0.13 | 0.19 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.31 | -1.91% | 0.96% | 7.6% |
| 2 | -0.69 | -0.29 | -1.58% | 0.69% | 5.4% |
| 5 | -0.59 | -0.22 | -1.31% | 0.59% | 4.7% |
| 10 | -0.49 | -0.14 | -1.05% | 0.51% | 4.1% |
| 20 | -0.41 | -0.08 | -0.83% | 0.44% | 3.5% |
| 40 | -0.29 | 0.03 | -0.55% | 0.37% | 3.0% |
| 60 | -0.27 | 0.04 | -0.51% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.34 | -0.35 | -0.36 | -0.37 | -0.37 | -0.38 | -0.33 | -0.30 | -0.30 | -0.28 | -0.29 | -0.29 | -0.27 | -0.25 | -0.25 | -0.23 | -0.22 | -0.23 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.00 | 0.49 | 0.15 | 0.89 | 0.33 | 0.49 | 0.15 |
| 2013 | -0.49 | -1.11 | -1.52 | 0.22 | -0.58 | -1.11 | -1.52 |
| 2014 | -0.43 | 0.49 | 0.08 | 1.20 | 0.62 | 0.49 | 0.08 |
| 2015 | -0.44 | 0.19 | -0.14 | -0.39 | -0.99 | 0.19 | -0.14 |
| 2016 | -0.58 | -0.63 | -0.90 | -0.86 | -1.31 | -0.63 | -0.90 |
| 2017 | 0.39 | 0.99 | 0.68 | -0.34 | -0.77 | 0.99 | 0.68 |
| 2018 | 0.04 | -1.35 | -1.55 | -2.11 | -2.45 | -1.35 | -1.55 |
| 2019 | 0.14 | 0.00 | -0.35 | -0.58 | -1.15 | 0.00 | -0.35 |
| 2020 | 0.39 | -0.68 | -0.98 | -0.76 | -1.21 | -0.68 | -0.98 |
| 2021 | -1.13 | 2.24 | 1.93 | -0.18 | -0.59 | 2.24 | 1.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.04

- Top 1% of name-days: -2931% of the gross P&L (20% of the absolute contributions); top 10 names: -380%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.04% against 0.07%).
- Against the market: long side -0.41% a year (Sharpe -0.35), short side 0.48% (Sharpe 0.25; positive = its names lagged the market); long share -523%. Raw: long 6.96%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 373% | 0.28% | 0.23 | 0.22 |
| mid | 172% | 0.13% | 0.12 | 0.31 |
| high | -444% | -0.33% | -0.23 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.116% | -155.0% | 2388 |
| CLF@2004-01-02 | CLF | 0.073% | 96.9% | 2094 |
| NVDA@2004-01-02 | NVDA | -0.069% | -92.7% | 2388 |
| JOYG@2004-01-02 |  | -0.060% | -80.8% | 1340 |
| LEAP@2005-06-29 |  | -0.056% | -75.1% | 564 |
| AVII@2004-01-02 | SRPT | -0.053% | -70.4% | 2199 |
| NFLX@2004-01-02 | NFLX | -0.051% | -68.2% | 2388 |
| PCG@2004-01-02 | PCG | -0.049% | -65.3% | 2388 |
| OIS@2004-01-02 | OIS | 0.049% | 65.3% | 1946 |
| IPOA@2017-09-29 | SPCE | 0.049% | 65.2% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-18 | BODY@2010-10-15 | BODY | -0.00886 | -48.6% | 0.4305% | 57.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00364 | 112.4% | -0.4086% | -54.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00393 | 88.3% | -0.3471% | -46.4% |  |
| 2018-08-09 | YELP@2012-03-02 | YELP | -0.01282 | 26.7% | -0.3418% | -45.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00294 | 114.4% | -0.3359% | -44.9% |  |
| 2018-07-26 | ANIK@2004-01-02 | ANIK | -0.01659 | 19.7% | -0.3270% | -43.7% |  |
| 2018-07-17 | HZNw@2015-06-23 | HZN | -0.01811 | -17.2% | 0.3110% | 41.6% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00402 | -74.4% | 0.2990% | 40.0% |  |
| 2018-07-30 | HZNw@2015-06-23 | HZN | -0.01660 | 17.6% | -0.2920% | -39.1% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00420 | 61.5% | -0.2579% | -34.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: 566% of the gross P&L (30% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.52% against -0.73%).
- Against the market: long side -0.75% a year (Sharpe -0.56), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 102%. Raw: long 6.12%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | -0.03% | -0.02 | 0.20 |
| mid | 51% | -0.37% | -0.27 | 0.29 |
| high | 45% | -0.33% | -0.19 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.149% | -20.3% | 506 |
| NFLX@2004-01-02 | NFLX | -0.100% | 13.7% | 2268 |
| CWEI@2004-01-02 |  | 0.100% | -13.7% | 1340 |
| AMC@2013-12-18 | AMC | -0.099% | 13.5% | 1242 |
| OMER@2009-10-08 | OMER | -0.090% | 12.2% | 1493 |
| PLUG@2004-01-02 | PLUG | 0.088% | -12.0% | 442 |
| LEAP@2005-06-29 |  | -0.085% | 11.6% | 564 |
| TWTR@2013-11-07 | TWTR | 0.085% | -11.6% | 1554 |
| CREE@2004-01-02 | WOLF | -0.083% | 11.4% | 2268 |
| PCG@2004-01-02 | PCG | -0.082% | 11.1% | 2268 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00619 | 130.4% | -0.8079% | 11.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00857 | -92.8% | 0.7947% | -10.9% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00693 | 114.4% | -0.7923% | 10.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00702 | 95.2% | -0.6688% | 9.1% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00788 | 68.1% | -0.5362% | 7.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00492 | 108.3% | -0.5325% | 7.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00445 | 112.4% | -0.4999% | 6.8% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00819 | -55.0% | 0.4505% | -6.2% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00858 | 51.2% | -0.4396% | 6.0% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.00753 | -57.4% | 0.4320% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.58 | -0.53 | -0.48 |

## Trials

Trials in this window, every evaluation counted: **89,511**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
