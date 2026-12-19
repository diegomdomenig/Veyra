# r2_an35_pt_breadth__xmom

As main with the own 42-session return and the 12-1 month return (sessions t-252 .. t-22) regressed out together per session over the live names.

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 13% / 26% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.65 |
| residual Sharpe after momentum and reversal | 0.50 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.73 |
| rank IC x 100 | 0.17 | 0.27 |
| IC t-stat | 2.24 | 3.20 |
| P&L t-stat, gross, unsmoothed | 2.26 | 1.95 |
| Sharpe, gross, best-net half-life | 0.48 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.50** | 0.11 | 0.09 | 0.11 |
| unsmoothed (h0) | 0.72 | 0.50 | 0.11 | 0.09 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | 0.07 | 0.04 | 0.02 | -0.08 | 0.34 | -0.13 | 0.19 | 0.09 | -0.29 | -0.11 | -0.17 | -0.08 | 0.20 | 0.21 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.72 | -0.65% | 1.68% | 13.3% |
| 2 | -0.19 | 0.54 | -0.33% | 1.03% | 8.2% |
| 5 | -0.19 | 0.43 | -0.33% | 0.82% | 6.5% |
| 10 | -0.20 | 0.34 | -0.35% | 0.68% | 5.4% |
| 20 | -0.14 | 0.33 | -0.23% | 0.55% | 4.3% |
| 40 | 0.01 | 0.42 | 0.02% | 0.44% | 3.5% |
| 60 | 0.11 | 0.48 | 0.20% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.15 | 0.19 | 0.17 | 0.16 | 0.17 | 0.15 | 0.13 | 0.13 | 0.11 | 0.12 | 0.08 | 0.10 | 0.10 | 0.10 | 0.13 | 0.14 | 0.12 | 0.13 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | -0.13 | -1.71 | -0.13 | -1.71 | -0.36 | -0.82 |
| 2013 | 0.58 | 2.13 | 0.51 | 2.13 | 0.51 | 1.49 | 0.91 |
| 2014 | -0.05 | 0.11 | -1.22 | 0.11 | -1.22 | 1.40 | 0.84 |
| 2015 | -0.12 | 1.56 | 0.37 | 1.56 | 0.37 | 0.16 | -0.35 |
| 2016 | -0.03 | -0.84 | -2.04 | -0.84 | -2.04 | 0.01 | -0.46 |
| 2017 | -0.35 | 1.52 | 0.66 | 1.52 | 0.66 | 0.41 | 0.02 |
| 2018 | 0.30 | 0.79 | -0.40 | 0.79 | -0.40 | 0.61 | 0.24 |
| 2019 | 0.21 | -0.51 | -1.80 | -0.51 | -1.80 | -1.36 | -1.76 |
| 2020 | 0.32 | 0.99 | 0.06 | 0.99 | 0.06 | 0.62 | 0.35 |
| 2021 | 0.68 | 1.12 | 0.34 | 1.12 | 0.34 | 1.64 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 70% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.33% against 1.28%).
- Against the market: long side 0.93% a year (Sharpe 0.60), short side 0.34% (Sharpe 0.24; positive = its names lagged the market); long share 73%. Raw: long 8.81%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.44% | 0.53 | 0.16 |
| mid | 20% | 0.25% | 0.26 | 0.31 |
| high | 46% | 0.59% | 0.39 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.075% | 5.9% | 2493 |
| NFLX@2004-01-02 | NFLX | 0.072% | 5.7% | 2505 |
| ZYNE@2015-08-05 | ZYNE | -0.067% | -5.2% | 481 |
| FL@2004-01-02 | FL | 0.054% | 4.2% | 2290 |
| AMD@2004-01-02 | AMD | 0.053% | 4.1% | 1525 |
| KITE@2014-06-20 |  | 0.052% | 4.0% | 543 |
| BCRX@2004-01-02 | BCRX | -0.050% | -3.9% | 700 |
| INSM@2004-01-02 | INSM | 0.047% | 3.7% | 1111 |
| FSLR@2006-11-17 | FSLR | 0.047% | 3.7% | 2291 |
| GPRO@2014-06-26 | GPRO | 0.044% | 3.5% | 966 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00885 | 52.5% | -0.4644% | -3.6% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.01010 | -34.1% | -0.3440% | -2.7% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.01057 | 28.0% | 0.2960% | 2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00144 | 199.7% | -0.2872% | -2.2% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00768 | -35.5% | 0.2726% | 2.1% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.00918 | -27.9% | 0.2563% | 2.0% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00499 | 47.2% | -0.2353% | -1.8% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.01020 | 22.9% | -0.2331% | -1.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00247 | -92.8% | 0.2293% | 1.8% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00177 | 119.6% | 0.2118% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.08 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **92,843**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
