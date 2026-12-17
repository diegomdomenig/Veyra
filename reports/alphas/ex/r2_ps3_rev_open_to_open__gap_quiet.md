# r2_ps3_rev_open_to_open__gap_quiet

Minus z_on(t) where 09:30-15:30 dollar volume of t is below the median of its own norm: a gap without volume is pressure.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -144% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 3.08 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.84 |
| Sharpe, net, traded one session later | -1.15 |
| Sharpe, net of the cost model ($100M) | -2.06 |
| annual return, net of 5 bps | -2.46% |
| daily turnover | 10.5% |
| cost-model cost a year | 3.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.54% / -0.34% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.04 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.23 | -0.07 |
| residual Sharpe after momentum and reversal | 0.21 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.08 |
| rank IC x 100 | 0.23 | 0.23 |
| IC t-stat | 3.08 | 1.99 |
| P&L t-stat, gross, unsmoothed | 0.76 | -0.25 |
| Sharpe, gross, best-net half-life | -0.41 | -0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.14 | -0.83 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.21** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.23 | 0.21 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.16 | -0.08 | -0.05 | 0.05 | -0.05 | -0.60 | -0.15 | -0.37 | -0.15 | 0.23 | 0.31 | 0.23 | 0.15 | -0.30 | 0.46 | -1.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.84 | 0.23 | -19.26% | 19.50% | 154.8% |
| 2 | -5.20 | -0.04 | -9.25% | 8.93% | 70.9% |
| 5 | -3.52 | -0.21 | -6.05% | 5.43% | 43.1% |
| 10 | -2.52 | -0.31 | -4.45% | 3.66% | 29.0% |
| 20 | -1.79 | -0.37 | -3.40% | 2.44% | 19.4% |
| 40 | -1.32 | -0.41 | -2.74% | 1.64% | 13.1% |
| 60 | -1.14 | -0.41 | -2.46% | 1.32% | 10.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.01 | -0.04 | 0.05 | -0.09 | -0.09 | -0.07 | -0.00 | -0.10 | -0.04 | -0.09 | -0.12 | 0.08 | -0.01 | -0.20 | -0.00 | -0.19 | 0.05 | -0.11 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -0.22 | -14.86 | -0.22 | -14.86 | 0.30 | -1.14 |
| 2013 | 0.12 | -0.16 | -15.86 | -0.16 | -15.86 | -0.81 | -2.14 |
| 2014 | 0.48 | 0.91 | -12.24 | 0.91 | -12.24 | 0.03 | -1.15 |
| 2015 | 0.56 | 0.99 | -9.02 | 0.99 | -9.02 | -1.12 | -1.75 |
| 2016 | 0.24 | 0.78 | -8.30 | 0.78 | -8.30 | 1.04 | 0.32 |
| 2017 | 0.52 | 1.50 | -11.23 | 1.50 | -11.23 | 0.27 | -0.97 |
| 2018 | -0.08 | -0.28 | -12.26 | -0.28 | -12.26 | 1.56 | 0.23 |
| 2019 | 0.15 | -0.12 | -11.65 | -0.12 | -11.65 | 0.52 | -0.62 |
| 2020 | 0.17 | -0.53 | -5.34 | -0.53 | -5.34 | -1.67 | -2.06 |
| 2021 | 0.07 | 0.34 | -6.62 | 0.34 | -6.62 | -1.36 | -2.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: -144% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.58% against 0.49%).
- Against the market: long side -0.03% a year (Sharpe -0.02), short side 0.52% (Sharpe 0.33; positive = its names lagged the market); long share -6%. Raw: long 7.83%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.05% | 0.04 | 0.34 |
| mid | 25% | 0.12% | 0.10 | 0.33 |
| high | 65% | 0.32% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2004-01-02 | ESPR | -0.065% | -13.1% | 976 |
| ACAD@2004-05-27 | ACAD | -0.043% | -8.8% | 1170 |
| APPY@2007-08-28 | RIOT | 0.043% | 8.6% | 233 |
| ICPT@2004-01-02 | ICPT | 0.040% | 8.2% | 1128 |
| GES@2004-01-02 | GES | 0.038% | 7.8% | 1336 |
| KRA@2009-12-17 | KRA | 0.038% | 7.7% | 1274 |
| BE@2018-07-25 | BE | -0.037% | -7.5% | 246 |
| LE@2014-04-07 | LE | 0.036% | 7.3% | 881 |
| VRTS@2009-01-02 | VRTS | -0.035% | -7.2% | 1071 |
| PUMP@2017-03-17 | PUMP | -0.035% | -7.2% | 285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00308 | 124.5% | 0.3839% | 7.8% |  |
| 2020-01-28 | DLPH@2011-11-17 | DLPH | -0.00518 | 59.8% | -0.3096% | -6.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00295 | -92.8% | -0.2735% | -5.6% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00213 | 119.6% | 0.2547% | 5.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00237 | 106.0% | -0.2517% | -5.1% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00438 | -57.4% | -0.2512% | -5.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00452 | -55.0% | 0.2485% | 5.0% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.00474 | -51.9% | -0.2460% | -5.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00166 | 146.0% | -0.2418% | -4.9% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00126 | 188.8% | 0.2375% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.17 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **1,304**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
