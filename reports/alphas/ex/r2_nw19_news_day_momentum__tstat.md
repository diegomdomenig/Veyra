# r2_nw19_news_day_momentum__tstat

Main with each sum over (window sigma x sqrt of its day count): mean return per news day against per no-news day, in t units (coverage does not set the size).

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.51** |
| Sharpe, gross, unsmoothed | -0.61 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.45 / -0.54 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.54 / -0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -104% / 13% / -3% |
| rank IC (1 session ahead), mean | -0.0057 |
| IC information ratio, annualised | -2.19 |
| IC t-stat (Newey-West, 10 lags) | -7.03 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0057 / -7.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.86 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -1.57% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / -0.62% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.51 | -0.50 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | -0.61 | -0.68 |
| residual Sharpe after momentum and reversal | -0.45 | -0.68 |
| Sharpe, gross, returns clipped at ±30% | -0.54 | -0.57 |
| rank IC x 100 | -0.57 | -0.63 |
| IC t-stat | -7.03 | -6.82 |
| P&L t-stat, gross, unsmoothed | -1.83 | -2.05 |
| Sharpe, gross, best-net half-life | -0.52 | -0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 | -0.76 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.51 | **-0.45** | -0.23 | 0.05 | 0.30 |
| unsmoothed (h0) | -0.61 | -0.54 | -0.24 | 0.03 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.10 | 0.02 | -0.02 | 0.00 | 0.22 | -0.48 | -0.12 | -0.24 | -0.11 | 0.19 | 0.24 | 0.12 | 0.17 | -0.12 | 0.33 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | -0.61 | -2.62% | 1.17% | 9.3% |
| 2 | -1.02 | -0.57 | -2.00% | 0.64% | 5.1% |
| 5 | -0.94 | -0.56 | -1.83% | 0.50% | 4.0% |
| 10 | -0.86 | -0.51 | -1.67% | 0.42% | 3.4% |
| 20 | -0.91 | -0.59 | -1.76% | 0.37% | 2.9% |
| 40 | -0.86 | -0.55 | -1.64% | 0.34% | 2.7% |
| 60 | -0.82 | -0.52 | -1.57% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.57 | -0.56 | -0.55 | -0.56 | -0.55 | -0.54 | -0.54 | -0.55 | -0.54 | -0.55 | -0.54 | -0.52 | -0.54 | -0.54 | -0.53 | -0.53 | -0.52 | -0.53 | -0.52 | -0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.53 | -1.44 | -1.93 | -1.45 | -2.47 | -1.43 | -1.87 |
| 2013 | -0.43 | -0.43 | -0.95 | -0.56 | -1.68 | -0.29 | -0.74 |
| 2014 | -0.30 | 0.69 | 0.14 | 0.39 | -0.79 | 0.23 | -0.22 |
| 2015 | -0.90 | -2.26 | -2.56 | -2.26 | -2.90 | -2.49 | -2.77 |
| 2016 | -0.63 | -0.82 | -1.16 | -1.15 | -1.83 | -0.65 | -0.94 |
| 2017 | -0.54 | 0.15 | -0.26 | -0.51 | -1.37 | -0.38 | -0.75 |
| 2018 | -0.91 | -1.46 | -1.80 | -1.30 | -1.98 | -1.06 | -1.40 |
| 2019 | -0.37 | 0.23 | -0.05 | -0.11 | -0.70 | 0.56 | 0.32 |
| 2020 | -0.51 | 0.14 | -0.14 | 0.40 | -0.16 | -0.37 | -0.60 |
| 2021 | -0.57 | -0.01 | -0.31 | 0.09 | -0.55 | 0.09 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.51

- Top 1% of name-days: -104% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe -0.54 (return a year -1.01% against -1.00%).
- Against the market: long side -0.34% a year (Sharpe -0.20), short side -0.62% (Sharpe -0.37; positive = its names lagged the market); long share 35%. Raw: long 7.49%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | -0.40% | -0.46 | 0.16 |
| mid | 44% | -0.44% | -0.39 | 0.34 |
| high | 15% | -0.15% | -0.13 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.087% | -8.8% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.079% | -8.0% | 985 |
| SHOP@2015-05-21 | SHOP | -0.069% | 6.9% | 1407 |
| MNK@2013-07-01 | MNK | 0.062% | -6.2% | 1302 |
| DXCM@2005-04-14 | DXCM | -0.061% | 6.1% | 1937 |
| PTCT@2013-06-20 | PTCT | -0.059% | 5.9% | 1826 |
| MRNA@2018-12-07 | MRNA | 0.057% | -5.7% | 525 |
| SEDG@2015-03-26 | SEDG | -0.057% | 5.7% | 1428 |
| CLVS@2011-11-16 | CLVS | -0.055% | 5.5% | 1904 |
| MU@2004-01-02 | MU | 0.047% | -4.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00229 | 120.1% | -0.2755% | 2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00118 | 193.5% | -0.2284% | 2.3% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00280 | -81.4% | 0.2281% | -2.3% | yes |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00303 | 74.6% | -0.2260% | 2.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00237 | 92.8% | -0.2202% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00146 | 145.0% | 0.2119% | -2.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00172 | 114.4% | 0.1969% | -2.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00274 | 68.6% | -0.1877% | 1.9% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00262 | 69.6% | -0.1822% | 1.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00165 | 109.7% | -0.1815% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.61

- Top 1% of name-days: -88% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.63 (return a year -1.20% against -1.20%).
- Against the market: long side -0.53% a year (Sharpe -0.31), short side -0.62% (Sharpe -0.37; positive = its names lagged the market); long share 46%. Raw: long 7.29%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.36% | -0.44 | 0.15 |
| mid | 53% | -0.63% | -0.55 | 0.33 |
| high | 17% | -0.20% | -0.17 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.104% | -8.7% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.087% | -7.3% | 985 |
| PTCT@2013-06-20 | PTCT | -0.073% | 6.1% | 1820 |
| SHOP@2015-05-21 | SHOP | -0.065% | 5.4% | 1407 |
| MRNA@2018-12-07 | MRNA | 0.062% | -5.2% | 525 |
| DXCM@2005-04-14 | DXCM | -0.058% | 4.9% | 1876 |
| MNK@2013-07-01 | MNK | 0.058% | -4.8% | 1302 |
| CLVS@2011-11-16 | CLVS | -0.055% | 4.6% | 1896 |
| SEDG@2015-03-26 | SEDG | -0.053% | 4.4% | 1311 |
| BPMC@2015-04-30 | BPMC | -0.047% | 3.9% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00144 | 193.5% | -0.2778% | 2.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00218 | 120.1% | -0.2613% | 2.2% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00323 | 74.6% | -0.2412% | 2.0% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00282 | -81.4% | 0.2297% | -1.9% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00171 | 130.4% | -0.2231% | 1.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00231 | 92.8% | -0.2145% | 1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00121 | 171.6% | 0.2076% | -1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00143 | 145.0% | 0.2075% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00151 | 134.8% | 0.2035% | -1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00174 | 114.4% | 0.1985% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.67 | -0.53 |

## Trials

Trials in this window, every evaluation counted: **70,562**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
