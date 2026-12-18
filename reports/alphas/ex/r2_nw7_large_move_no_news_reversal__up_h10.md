# r2_nw7_large_move_no_news_reversal__up_h10

Up leg decayed over 10 sessions (the catalogue's horizon), against every other name at 0.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.12** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.90 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.23 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 14% / -6% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 1.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 0.86 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.64 | 0.50 |
| residual Sharpe after momentum and reversal | 0.90 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.23 | 0.94 |
| rank IC x 100 | -0.05 | 0.10 |
| IC t-stat | -0.35 | 0.79 |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.58 |
| Sharpe, gross, best-net half-life | 1.07 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.12 | **0.90** | 0.02 | 0.13 | 0.10 |
| unsmoothed (h0) | 0.64 | 0.27 | 0.05 | 0.36 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.03 | -0.05 | -0.07 | 0.08 | 0.24 | 0.06 | -0.26 | 0.19 | -0.17 | -0.01 | -0.04 | 0.11 | 0.02 | 0.14 | 0.24 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.64 | -1.56% | 3.09% | 24.5% |
| 2 | -0.33 | 0.63 | -0.83% | 2.15% | 17.1% |
| 5 | -0.17 | 0.65 | -0.36% | 1.53% | 12.1% |
| 10 | 0.12 | 0.84 | 0.21% | 1.07% | 8.5% |
| 20 | 0.42 | 1.05 | 0.67% | 0.77% | 6.1% |
| 40 | 0.57 | 1.12 | 0.86% | 0.58% | 4.6% |
| 60 | 0.57 | 1.07 | 0.88% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.02 | 0.09 | -0.04 | -0.01 | -0.06 | -0.08 | -0.02 | 0.04 | 0.06 | 0.02 | -0.04 | -0.06 | -0.04 | -0.05 | -0.07 | -0.16 | -0.30 | -0.28 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.72 | 1.02 | 1.21 | -0.59 | 1.35 | 0.74 |
| 2013 | -0.18 | 1.49 | 0.70 | 0.84 | -1.18 | 1.70 | 1.02 |
| 2014 | -0.26 | 1.95 | 1.14 | 0.39 | -1.16 | 1.93 | 1.19 |
| 2015 | -0.27 | 2.55 | 1.90 | 1.24 | -0.27 | 2.64 | 2.05 |
| 2016 | 0.54 | -0.82 | -1.31 | -0.10 | -1.54 | -0.69 | -1.12 |
| 2017 | -0.24 | 0.84 | 0.20 | -0.52 | -1.73 | 0.74 | 0.14 |
| 2018 | 0.11 | 0.75 | 0.01 | 1.86 | 0.22 | 0.87 | 0.20 |
| 2019 | -0.34 | 1.61 | 1.05 | -0.31 | -1.52 | 1.29 | 0.78 |
| 2020 | -0.25 | 1.30 | 0.94 | 1.50 | 0.79 | 1.40 | 1.04 |
| 2021 | 0.41 | 1.08 | 0.63 | 0.59 | -0.41 | 0.76 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.12

- Top 1% of name-days: -9% of the gross P&L (14% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 1.80% against 1.70%).
- Against the market: long side 0.63% a year (Sharpe 0.94), short side 1.07% (Sharpe 0.89; positive = its names lagged the market); long share 37%. Raw: long 8.49%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.45% | 0.47 | 0.37 |
| mid | 52% | 0.88% | 1.06 | 0.34 |
| high | 21% | 0.36% | 0.45 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | -0.047% | -2.8% | 2517 |
| GME@2004-01-02 | GME | -0.046% | -2.7% | 2285 |
| AMC@2013-12-18 | AMC | -0.045% | -2.7% | 1491 |
| SGRY@2015-10-01 | SGRY | -0.041% | -2.4% | 464 |
| NLNK@2011-11-11 | NLNK | 0.038% | 2.2% | 1049 |
| GERN@2004-01-02 | GERN | 0.038% | 2.2% | 81 |
| NVAX@2004-01-02 | NVAX | 0.036% | 2.1% | 985 |
| ZGNX@2010-11-23 | ZGNX | -0.036% | -2.1% | 1574 |
| GMRK@2004-01-02 | GLF | 0.035% | 2.1% | 1007 |
| ENDP@2004-01-02 | ENDP | -0.035% | -2.1% | 1948 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.01131 | 41.2% | -0.4656% | -2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00179 | 193.5% | -0.3468% | -2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00180 | 172.2% | -0.3102% | -1.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00213 | 106.0% | -0.2253% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00210 | 95.2% | -0.1997% | -1.2% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00311 | -62.9% | 0.1958% | 1.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00220 | -84.5% | 0.1862% | 1.1% | yes |
| 2021-06-14 | DPHC@2019-04-17 | RIDE | -0.00969 | -18.8% | 0.1826% | 1.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00217 | -82.8% | 0.1796% | 1.1% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00133 | 134.8% | -0.1794% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: -80% of the gross P&L (29% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.76% against 1.77%).
- Against the market: long side 0.21% a year (Sharpe 0.17), short side 1.57% (Sharpe 0.56; positive = its names lagged the market); long share 12%. Raw: long 7.37%, short -5.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.47% | 0.26 | 0.39 |
| mid | 55% | 0.98% | 0.64 | 0.33 |
| high | 18% | 0.32% | 0.28 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.122% | -6.9% | 1521 |
| DNJR@2018-03-20 | BTBT | -0.083% | -4.7% | 178 |
| ALLO@2018-10-11 | ALLO | -0.083% | -4.7% | 509 |
| MWK@2019-06-12 | ATER | -0.083% | -4.7% | 157 |
| PCRX@2011-02-03 | PCRX | -0.080% | -4.5% | 2294 |
| FUV@2017-09-21 | FUV | -0.072% | -4.1% | 220 |
| AMC@2013-12-18 | AMC | -0.070% | -3.9% | 1462 |
| CENX@2004-01-02 | CENX | -0.069% | -3.9% | 1955 |
| VHC@2007-12-26 | VHC | 0.065% | 3.7% | 857 |
| SIG@2004-11-16 | SIG | 0.063% | 3.5% | 2464 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00708 | 172.2% | -1.2202% | -6.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00616 | 193.5% | -1.1911% | -6.7% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.01800 | 36.0% | -0.6472% | -3.7% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00763 | -82.8% | 0.6315% | 3.6% | yes |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00709 | 85.3% | -0.6045% | -3.4% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00669 | -73.9% | 0.4947% | 2.8% |  |
| 2016-04-04 | RKUS@2012-11-16 | RKUS | -0.01480 | 32.4% | -0.4794% | -2.7% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.01152 | -41.1% | 0.4733% | 2.7% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | -0.00743 | -63.6% | 0.4727% | 2.7% |  |
| 2019-12-04 | ALLK@2018-07-19 | ALLK | -0.00991 | 43.6% | -0.4315% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.05 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **54,574**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
