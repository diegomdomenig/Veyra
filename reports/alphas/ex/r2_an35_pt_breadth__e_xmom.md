# r2_an35_pt_breadth__e_xmom

As xmom with each item's signed direction e (rating change, else pt_dir).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 4.07 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 4.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.40% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.77 |
| residual Sharpe after momentum and reversal | 0.62 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.85 |
| rank IC x 100 | 0.25 | 0.36 |
| IC t-stat | 4.07 | 4.96 |
| P&L t-stat, gross, unsmoothed | 2.75 | 2.38 |
| Sharpe, gross, best-net half-life | 0.69 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.62** | 0.11 | 0.08 | 0.14 |
| unsmoothed (h0) | 0.85 | 0.62 | 0.11 | 0.08 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.03 | 0.08 | 0.04 | 0.03 | -0.08 | 0.39 | -0.20 | 0.21 | 0.04 | -0.31 | -0.13 | -0.17 | -0.09 | 0.22 | 0.28 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.85 | -0.44% | 1.54% | 12.2% |
| 2 | -0.08 | 0.70 | -0.12% | 0.97% | 7.7% |
| 5 | 0.02 | 0.69 | 0.02% | 0.78% | 6.2% |
| 10 | 0.07 | 0.66 | 0.11% | 0.65% | 5.2% |
| 20 | 0.15 | 0.65 | 0.23% | 0.53% | 4.2% |
| 40 | 0.25 | 0.67 | 0.39% | 0.44% | 3.5% |
| 60 | 0.30 | 0.69 | 0.50% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.21 | 0.21 | 0.23 | 0.23 | 0.24 | 0.24 | 0.22 | 0.21 | 0.19 | 0.20 | 0.19 | 0.20 | 0.19 | 0.23 | 0.21 | 0.21 | 0.18 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.32 | -1.25 | 0.32 | -1.25 | -0.04 | -0.51 |
| 2013 | 0.66 | 2.86 | 1.31 | 2.86 | 1.31 | 2.23 | 1.62 |
| 2014 | 0.24 | 0.66 | -0.59 | 0.66 | -0.59 | 2.01 | 1.50 |
| 2015 | 0.18 | 2.67 | 1.44 | 2.67 | 1.44 | 1.45 | 0.94 |
| 2016 | -0.00 | -0.39 | -1.59 | -0.39 | -1.59 | -0.31 | -0.80 |
| 2017 | -0.09 | 1.09 | -0.18 | 1.09 | -0.18 | 1.37 | 0.83 |
| 2018 | 0.11 | -0.33 | -1.49 | -0.33 | -1.49 | 0.35 | -0.11 |
| 2019 | 0.29 | 0.39 | -1.01 | 0.39 | -1.01 | -0.69 | -1.17 |
| 2020 | 0.25 | 0.30 | -0.61 | 0.30 | -0.61 | -0.24 | -0.51 |
| 2021 | 0.72 | 1.47 | 0.71 | 1.47 | 0.71 | 1.93 | 1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.41% against 1.36%).
- Against the market: long side 0.87% a year (Sharpe 0.69), short side 0.48% (Sharpe 0.40; positive = its names lagged the market); long share 64%. Raw: long 8.74%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.50% | 0.68 | 0.18 |
| mid | 22% | 0.30% | 0.35 | 0.32 |
| high | 41% | 0.56% | 0.45 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.054% | -4.0% | 2202 |
| RIMM@2004-01-02 | BB | 0.052% | 3.8% | 2035 |
| WLL@2004-01-02 | WLL | 0.048% | 3.5% | 1992 |
| NFLX@2004-01-02 | NFLX | 0.047% | 3.5% | 2505 |
| AEOS@2004-01-02 | AEO | 0.040% | 2.9% | 2253 |
| FSLR@2006-11-17 | FSLR | 0.040% | 2.9% | 2291 |
| AMD@2004-01-02 | AMD | 0.038% | 2.8% | 1525 |
| GME@2004-01-02 | GME | -0.036% | -2.6% | 1978 |
| APA@2004-01-02 | APA | -0.035% | -2.6% | 2324 |
| IMGN@2004-01-02 | IMGN | 0.035% | 2.5% | 846 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00156 | 199.7% | -0.3112% | -2.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00276 | -92.8% | 0.2564% | 1.9% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00185 | 114.4% | -0.2119% | -1.6% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00164 | 108.3% | -0.1773% | -1.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00192 | 84.4% | 0.1621% | 1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00095 | 170.8% | 0.1615% | 1.2% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.00309 | -50.7% | -0.1565% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00112 | 134.8% | -0.1514% | -1.1% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00218 | 66.3% | -0.1447% | -1.1% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00274 | 51.2% | -0.1404% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.19 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **92,857**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
