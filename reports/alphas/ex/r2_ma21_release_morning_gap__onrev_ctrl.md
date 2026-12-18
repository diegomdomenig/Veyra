# r2_ma21_release_morning_gap__onrev_ctrl

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: control: minus the stock's industry-relative overnight return of t on these release days, hold 1.

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 14% / 0% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 1.70 |
| IC t-stat (Newey-West, 10 lags) | 2.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 2.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.56 |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -1.82 |
| annual return, net of 5 bps | -1.93% |
| daily turnover | 7.3% |
| cost-model cost a year | 3.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.20% / -0.56% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.38 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.53 | -0.02 |
| residual Sharpe after momentum and reversal | 0.48 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.40 |
| rank IC x 100 | 0.55 | 0.36 |
| IC t-stat | 2.40 | 0.97 |
| P&L t-stat, gross, unsmoothed | 1.57 | -0.06 |
| Sharpe, gross, best-net half-life | -0.31 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 | -0.45 |
| best-net half-life | 20 | 10 |
| style R² | 0.27 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.48** | -0.01 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.53 | 0.48 | -0.01 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.14 | -0.06 | -0.02 | 0.02 | 0.04 | -0.45 | -0.11 | -0.26 | -0.15 | 0.21 | 0.23 | 0.15 | 0.20 | -0.20 | 0.27 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.56 | 0.53 | -3.89% | 4.39% | 34.8% |
| 2 | -1.57 | 0.28 | -2.80% | 3.13% | 24.9% |
| 5 | -1.19 | -0.08 | -2.59% | 2.18% | 17.3% |
| 10 | -0.85 | -0.27 | -2.03% | 1.14% | 9.1% |
| 20 | -0.79 | -0.31 | -1.93% | 0.92% | 7.3% |
| 40 | -0.82 | -0.39 | -2.02% | 0.80% | 6.3% |
| 60 | -0.83 | -0.42 | -2.06% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | 0.50 | -0.18 | 0.00 | -0.18 | -0.11 | -0.45 | 0.01 | -0.37 | 0.41 | -0.37 | -0.18 | 0.13 | 0.11 | -0.26 | -0.15 | -0.34 | -0.17 | 0.00 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.52 | -7.65 | -0.52 | -7.65 | 1.20 | 0.45 |
| 2013 | 0.06 | 0.36 | -6.97 | 0.36 | -6.97 | 0.01 | -0.73 |
| 2014 | 1.69 | 1.48 | -5.33 | 1.48 | -5.33 | 2.07 | 1.31 |
| 2015 | -0.01 | -1.00 | -6.04 | -1.00 | -6.04 | -1.22 | -1.71 |
| 2016 | 0.39 | 0.03 | -4.80 | 0.03 | -4.80 | -0.48 | -0.98 |
| 2017 | 1.47 | 2.82 | -3.93 | 2.82 | -3.93 | 0.12 | -0.41 |
| 2018 | 0.42 | 0.93 | -5.51 | 0.93 | -5.51 | -0.13 | -0.73 |
| 2019 | 0.20 | 0.70 | -4.22 | 0.70 | -4.22 | 1.72 | 1.02 |
| 2020 | 0.62 | 0.31 | -1.73 | 0.31 | -1.73 | -1.21 | -1.56 |
| 2021 | 0.54 | 1.28 | -2.08 | 1.28 | -2.08 | -1.71 | -2.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 39% of the gross P&L (14% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.50% against 0.55%).
- Against the market: long side 0.28% a year (Sharpe 0.44), short side 0.27% (Sharpe 0.45; positive = its names lagged the market); long share 51%. Raw: long 1.29%, short -0.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.01 | 0.06 |
| mid | 33% | 0.18% | 0.31 | 0.06 |
| high | 66% | 0.36% | 0.60 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.028% | 5.1% | 432 |
| TRGP@2010-12-07 | TRGP | -0.024% | -4.5% | 479 |
| OSTK@2004-01-02 | OSTK | -0.024% | -4.4% | 419 |
| APPY@2007-08-28 | RIOT | 0.022% | 3.9% | 85 |
| LEAP@2005-06-29 |  | 0.019% | 3.5% | 105 |
| WPXw@2011-12-12 | WPX | -0.018% | -3.3% | 370 |
| XONE@2013-02-07 | XONE | 0.018% | 3.3% | 220 |
| FTI@2004-01-02 | FTI | -0.018% | -3.3% | 479 |
| GES@2004-01-02 | GES | -0.018% | -3.2% | 479 |
| NVAX@2004-01-02 | NVAX | 0.017% | 3.2% | 190 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00211 | -92.8% | -0.1959% | -3.6% | yes |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00197 | 73.9% | 0.1453% | 2.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00249 | -55.0% | 0.1368% | 2.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00116 | 112.4% | 0.1306% | 2.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1246% | 2.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00122 | 99.8% | 0.1222% | 2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00041 | 295.4% | -0.1200% | -2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00084 | 140.1% | 0.1172% | 2.1% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00206 | 55.7% | -0.1148% | -2.1% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00175 | -61.3% | 0.1075% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.51 | 0.98 |

## Trials

Trials in this window, every evaluation counted: **41,988**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
