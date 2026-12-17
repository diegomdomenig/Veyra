# r2_ps3_rev_open_to_open__v2o_bottom

__v2o within the less liquid half: mostly names whose VWAP falls back to the daily bar.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.74 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.06 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 15% / 5% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.60 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.44 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -2.22 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 13.6% |
| cost-model cost a year | 7.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.44% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.74 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.88 | 0.43 |
| residual Sharpe after momentum and reversal | 0.74 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.77 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 1.60 | 1.44 |
| P&L t-stat, gross, unsmoothed | 2.32 | 1.36 |
| Sharpe, gross, best-net half-life | 0.19 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.02 | **0.74** | -0.05 | 0.55 | 0.52 |
| unsmoothed (h0) | 0.88 | 0.63 | 0.00 | 0.28 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.24 | -0.07 | -0.03 | 0.00 | 0.06 | -0.66 | -0.29 | -0.32 | -0.24 | 0.22 | 0.35 | 0.27 | 0.16 | -0.23 | 0.60 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.84 | 0.88 | -14.83% | 16.81% | 133.4% |
| 2 | -2.44 | 1.02 | -6.98% | 9.65% | 76.6% |
| 5 | -1.51 | 0.82 | -4.23% | 6.28% | 49.9% |
| 10 | -0.98 | 0.69 | -2.71% | 4.36% | 34.6% |
| 20 | -0.66 | 0.50 | -1.84% | 2.99% | 23.7% |
| 40 | -0.50 | 0.29 | -1.46% | 2.08% | 16.5% |
| 60 | -0.46 | 0.19 | -1.39% | 1.71% | 13.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | -0.01 | 0.04 | -0.07 | -0.23 | -0.00 | -0.18 | -0.03 | -0.13 | -0.06 | -0.04 | 0.03 | 0.15 | 0.07 | -0.07 | -0.01 | -0.04 | 0.01 | -0.06 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.20 | -4.50 | 0.35 | -9.69 | 1.76 | 0.76 |
| 2013 | -0.21 | -0.77 | -6.99 | -0.80 | -12.51 | 0.03 | -1.06 |
| 2014 | -0.03 | 0.01 | -4.78 | -1.13 | -10.51 | 0.19 | -0.73 |
| 2015 | 0.40 | 0.85 | -3.23 | 0.52 | -7.54 | -0.90 | -1.42 |
| 2016 | 0.24 | 0.67 | -3.97 | 1.41 | -6.35 | 1.62 | 0.79 |
| 2017 | 0.47 | 0.59 | -4.42 | 1.84 | -7.36 | 0.51 | -0.31 |
| 2018 | 0.29 | 1.55 | -3.10 | 2.14 | -6.40 | -0.19 | -1.02 |
| 2019 | -0.34 | -0.09 | -4.99 | -1.03 | -10.30 | 0.94 | 0.16 |
| 2020 | 0.63 | 3.08 | 1.48 | 2.50 | -0.71 | 0.17 | -0.20 |
| 2021 | -0.18 | 0.34 | -3.17 | 0.60 | -5.92 | -1.01 | -1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.02

- Top 1% of name-days: 66% of the gross P&L (15% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.88% against 2.92%).
- Against the market: long side 1.58% a year (Sharpe 0.68), short side 1.34% (Sharpe 0.65; positive = its names lagged the market); long share 54%. Raw: long 9.43%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.72% | 0.86 | 0.66 |
| mid | 40% | 1.18% | 0.82 | 0.33 |
| high | 1% | 0.02% | 0.41 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.072% | 2.5% | 2517 |
| RETA@2016-05-26 | RETA | -0.069% | -2.4% | 837 |
| AIMT@2015-08-06 |  | 0.066% | 2.3% | 944 |
| INSM@2004-01-02 | INSM | 0.057% | 2.0% | 2054 |
| WATT@2014-03-28 | WATT | 0.051% | 1.7% | 668 |
| SPPI@2004-01-02 | SPPI | 0.047% | 1.6% | 1591 |
| OMER@2009-10-08 | OMER | -0.045% | -1.5% | 1741 |
| CHRS@2014-11-06 | CHRS | 0.042% | 1.4% | 1490 |
| USCR@2011-02-01 |  | -0.042% | -1.4% | 1489 |
| CNSL@2005-07-22 | CNSL | -0.042% | -1.4% | 1865 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00403 | 171.6% | 0.6917% | 2.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00356 | 84.4% | 0.3004% | 1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00236 | 119.6% | 0.2825% | 1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00239 | 110.5% | 0.2642% | 0.9% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00355 | -73.9% | 0.2624% | 0.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00460 | 57.0% | -0.2621% | -0.9% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | -0.00391 | 53.0% | -0.2074% | -0.7% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.00390 | 52.1% | -0.2031% | -0.7% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00279 | -72.0% | -0.2005% | -0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00117 | 168.1% | 0.1966% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.88

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.14% against 2.23%).
- Against the market: long side 1.10% a year (Sharpe 0.50), short side 1.14% (Sharpe 0.56; positive = its names lagged the market); long share 49%. Raw: long 8.95%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.01% | 0.57 | 0.67 |
| mid | 55% | 1.22% | 0.88 | 0.33 |
| high | -0% | -0.00% | -0.29 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.065% | 2.9% | 595 |
| GIII@2004-01-02 | GIII | 0.059% | 2.7% | 2382 |
| ICPT@2004-01-02 | ICPT | -0.056% | -2.5% | 297 |
| AERI@2013-10-25 | AERI | -0.055% | -2.5% | 1532 |
| DLPH@2011-11-17 | DLPH | -0.051% | -2.3% | 312 |
| CVM@2004-01-02 | CVM | 0.051% | 2.3% | 463 |
| CHRS@2014-11-06 | CHRS | 0.049% | 2.2% | 1490 |
| CWEI@2004-01-02 |  | -0.048% | -2.1% | 1190 |
| PVAC@2016-12-28 | PVAC | 0.044% | 2.0% | 439 |
| CHEF@2011-07-28 | CHEF | -0.043% | -1.9% | 795 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00180 | 281.1% | -0.5072% | -2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00211 | 168.1% | 0.3544% | 1.6% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00165 | 188.8% | 0.3125% | 1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00227 | 130.4% | -0.2962% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00172 | 171.6% | 0.2953% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00141 | 193.5% | 0.2722% | 1.2% |  |
| 2020-01-28 | DLPH@2011-11-17 | DLPH | -0.00437 | 59.8% | -0.2613% | -1.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00228 | 106.0% | -0.2418% | -1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00227 | 99.8% | 0.2266% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00145 | 146.0% | 0.2113% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.22 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **1,360**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
