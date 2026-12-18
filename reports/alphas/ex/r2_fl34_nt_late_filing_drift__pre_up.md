# r2_fl34_nt_late_filing_drift__pre_up

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; only notices after no fall: industry-adjusted return over the 63 sessions before the notice at or above 0; half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.31 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.23 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -315% / 48% / -104% |
| rank IC (1 session ahead), mean | -0.0052 |
| IC information ratio, annualised | -0.83 |
| IC t-stat (Newey-West, 10 lags) | -2.71 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0032 / 0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.81 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.67% / 1.88% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.23 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.25 | 0.19 |
| residual Sharpe after momentum and reversal | 0.31 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.19 |
| rank IC x 100 | -0.52 | -0.16 |
| IC t-stat | -2.71 | -0.96 |
| P&L t-stat, gross, unsmoothed | 0.81 | 0.62 |
| Sharpe, gross, best-net half-life | 0.30 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.11 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.30 | **0.31** | -0.03 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.25 | 0.28 | -0.04 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.05 | -0.01 | 0.00 | -0.06 | -0.04 | 0.01 | -0.07 | -0.01 | 0.04 | 0.01 | -0.03 | -0.00 | -0.02 | 0.02 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.25 | 0.29% | 0.53% | 4.2% |
| 2 | 0.11 | 0.28 | 0.49% | 0.44% | 3.5% |
| 5 | 0.14 | 0.29 | 0.58% | 0.41% | 3.2% |
| 10 | 0.15 | 0.30 | 0.61% | 0.38% | 3.1% |
| 20 | 0.12 | 0.27 | 0.49% | 0.36% | 2.9% |
| 40 | 0.10 | 0.26 | 0.38% | 0.34% | 2.7% |
| 60 | 0.12 | 0.28 | 0.43% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.52 | -0.54 | -0.52 | -0.49 | -0.46 | -0.47 | -0.48 | -0.47 | -0.46 | -0.44 | -0.42 | -0.43 | -0.42 | -0.40 | -0.38 | -0.36 | -0.34 | -0.36 | -0.40 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.28 | -2.04 | -2.20 | -2.15 | -2.34 | -2.04 | -2.20 |
| 2013 | -1.05 | 1.68 | 1.50 | 1.61 | 1.40 | 1.68 | 1.50 |
| 2014 | -0.78 | 1.27 | 1.13 | 1.50 | 1.33 | 1.27 | 1.13 |
| 2015 | -0.29 | -0.40 | -0.60 | -0.67 | -0.92 | -0.40 | -0.60 |
| 2016 | 0.33 | 0.86 | 0.72 | 0.34 | 0.18 | 0.86 | 0.72 |
| 2017 | -0.78 | 1.47 | 1.26 | 1.50 | 1.26 | 1.47 | 1.26 |
| 2018 | 0.17 | 1.48 | 1.31 | 1.56 | 1.36 | 1.48 | 1.31 |
| 2019 | 0.11 | -1.33 | -1.49 | -1.39 | -1.59 | -1.33 | -1.49 |
| 2020 | -0.23 | 0.94 | 0.81 | 0.95 | 0.80 | 0.94 | 0.81 |
| 2021 | -1.41 | -0.44 | -0.57 | -0.32 | -0.47 | -0.44 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.30

- Top 1% of name-days: -315% of the gross P&L (48% of the absolute contributions); top 10 names: -104%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.90% against 1.24%).
- Against the market: long side -0.67% a year (Sharpe -0.38), short side 1.88% (Sharpe 0.43; positive = its names lagged the market); long share -55%. Raw: long 7.20%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.62% | 0.21 | 0.44 |
| mid | -48% | -0.59% | -0.22 | 0.32 |
| high | 98% | 1.21% | 0.53 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.712% | -57.4% | 547 |
| SOLR@2008-07-24 |  | 0.424% | 34.2% | 506 |
| PUMP@2017-03-17 | PUMP | 0.338% | 27.3% | 525 |
| WCC@2004-01-02 | WCC | -0.325% | -26.2% | 2517 |
| OCN@2004-01-02 | OCN | 0.308% | 24.8% | 1125 |
| GVA@2004-01-02 | GVA | -0.292% | -23.5% | 2517 |
| CRMT@2004-01-02 | CRMT | -0.281% | -22.6% | 1237 |
| JDAS@2004-01-02 |  | -0.267% | -21.5% | 251 |
| TERP@2014-07-18 |  | -0.249% | -20.1% | 1281 |
| ASTE@2004-01-02 | ASTE | -0.229% | -18.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.02117 | -92.8% | 1.9634% | 15.8% | yes |
| 2016-03-01 | OCN@2004-01-02 | OCN | -0.03192 | -44.3% | 1.4148% | 11.4% |  |
| 2016-02-01 | IMA@2004-01-02 | ALR | -0.03052 | 45.5% | -1.3875% | -11.2% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | -0.04360 | 30.5% | -1.3311% | -10.7% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.02954 | -41.8% | 1.2336% | 10.0% |  |
| 2016-02-29 | OCN@2004-01-02 | OCN | -0.03211 | -38.4% | 1.2322% | 9.9% |  |
| 2013-02-22 | ARUN@2007-03-27 | ARUN | -0.05435 | 22.1% | -1.2025% | -9.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.02180 | -55.0% | 1.1987% | 9.7% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.02139 | -51.9% | 1.1090% | 8.9% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.02423 | 45.2% | -1.0954% | -8.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -326% of the gross P&L (49% of the absolute contributions); top 10 names: -132%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.79% against 1.07%).
- Against the market: long side -0.86% a year (Sharpe -0.47), short side 1.90% (Sharpe 0.42; positive = its names lagged the market); long share -83%. Raw: long 7.01%, short -5.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.15% | 0.05 | 0.44 |
| mid | -13% | -0.14% | -0.05 | 0.33 |
| high | 99% | 1.07% | 0.46 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.875% | -81.5% | 547 |
| SOLR@2008-07-24 |  | 0.421% | 39.2% | 506 |
| PUMP@2017-03-17 | PUMP | 0.332% | 30.9% | 525 |
| WCC@2004-01-02 | WCC | -0.328% | -30.6% | 2517 |
| OCN@2004-01-02 | OCN | 0.312% | 29.1% | 1125 |
| GVA@2004-01-02 | GVA | -0.289% | -27.0% | 2517 |
| JDAS@2004-01-02 |  | -0.276% | -25.8% | 251 |
| UCTT@2004-03-25 | UCTT | -0.251% | -23.4% | 1196 |
| CRMT@2004-01-02 | CRMT | -0.238% | -22.2% | 1237 |
| LOPE@2008-11-20 | LOPE | -0.223% | -20.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.02144 | -92.8% | 1.9883% | 18.5% | yes |
| 2016-02-01 | IMA@2004-01-02 | ALR | -0.03962 | 45.5% | -1.8012% | -16.8% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.02904 | 45.2% | -1.3132% | -12.2% |  |
| 2016-03-01 | OCN@2004-01-02 | OCN | -0.02857 | -44.3% | 1.2665% | 11.8% |  |
| 2013-02-22 | ARUN@2007-03-27 | ARUN | -0.05611 | 22.1% | -1.2416% | -11.6% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.02200 | -55.0% | 1.2098% | 11.3% |  |
| 2019-01-07 | CUTR@2004-03-31 | CUTR | -0.05268 | -21.7% | 1.1414% | 10.6% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.02168 | -51.9% | 1.1242% | 10.5% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.02148 | 51.2% | -1.1006% | -10.3% |  |
| 2016-02-29 | OCN@2004-01-02 | OCN | -0.02846 | -38.4% | 1.0920% | 10.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.47 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **40,784**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
