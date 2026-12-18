# r2_nw7_large_move_no_news_reversal__ctrl_news_vsall_h21

Contrast for __vsall_h21: names with a non-LIST article on k, against every other name at 0.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.21 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.31 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 145% / 19% / -12% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | -0.0019 / -1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.25% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.18 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.06 | -0.02 |
| residual Sharpe after momentum and reversal | 0.21 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.20 |
| rank IC x 100 | 0.02 | 0.03 |
| IC t-stat | 0.17 | 0.26 |
| P&L t-stat, gross, unsmoothed | 0.18 | -0.06 |
| Sharpe, gross, best-net half-life | 0.15 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.41 |
| best-net half-life | 20 | 20 |
| style R² | 0.44 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.30 | **0.21** | -0.16 | 0.17 | 0.25 |
| unsmoothed (h0) | 0.06 | -0.32 | -0.11 | 0.33 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.29 | -0.08 | -0.07 | 0.04 | 0.14 | -0.55 | -0.15 | -0.15 | -0.25 | 0.25 | 0.29 | 0.22 | 0.20 | -0.14 | 0.44 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.09 | 0.06 | -2.57% | 2.46% | 19.5% |
| 2 | -0.74 | 0.21 | -1.56% | 1.75% | 13.9% |
| 5 | -0.52 | 0.30 | -1.01% | 1.33% | 10.6% |
| 10 | -0.39 | 0.29 | -0.72% | 0.99% | 7.9% |
| 20 | -0.38 | 0.15 | -0.69% | 0.71% | 5.7% |
| 40 | -0.47 | -0.06 | -0.90% | 0.54% | 4.3% |
| 60 | -0.51 | -0.15 | -1.04% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.01 | 0.01 | 0.01 | -0.04 | -0.09 | -0.13 | -0.12 | -0.12 | -0.18 | -0.14 | -0.16 | -0.19 | -0.18 | -0.16 | -0.15 | -0.13 | -0.13 | -0.07 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.04 | 0.06 | 1.02 | -0.49 | 0.83 | 0.24 |
| 2013 | 0.03 | -2.09 | -3.25 | -2.74 | -4.51 | -1.25 | -1.97 |
| 2014 | -0.22 | 0.01 | -1.08 | -1.52 | -3.15 | -0.31 | -0.96 |
| 2015 | -0.41 | -1.80 | -2.79 | -1.91 | -3.28 | -1.02 | -1.61 |
| 2016 | 0.16 | 0.39 | -0.54 | -0.26 | -1.61 | 1.19 | 0.58 |
| 2017 | 0.10 | -0.39 | -1.47 | -0.20 | -1.79 | -1.24 | -1.88 |
| 2018 | -0.23 | -0.03 | -0.95 | 0.53 | -0.93 | -0.29 | -0.86 |
| 2019 | -0.24 | 0.33 | -0.56 | -0.28 | -1.60 | 0.67 | 0.10 |
| 2020 | 0.80 | 1.87 | 1.42 | 1.84 | 1.26 | 1.48 | 1.14 |
| 2021 | 0.09 | 1.13 | 0.37 | 0.70 | -0.35 | -0.03 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.30

- Top 1% of name-days: 145% of the gross P&L (19% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.60% against 0.57%).
- Against the market: long side 0.68% a year (Sharpe 0.47), short side -0.11% (Sharpe -0.07; positive = its names lagged the market); long share 118%. Raw: long 8.55%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.09% | 0.08 | 0.30 |
| mid | -4% | -0.02% | -0.02 | 0.33 |
| high | 89% | 0.51% | 0.45 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.108% | -18.8% | 2285 |
| PTCT@2013-06-20 | PTCT | 0.045% | 7.9% | 1826 |
| SSYS@2004-01-02 | SSYS | -0.044% | -7.7% | 2517 |
| LL@2007-11-09 | LL | 0.044% | 7.7% | 2075 |
| ANGI@2011-11-17 | ANGI | -0.044% | -7.6% | 2034 |
| MNTA@2004-06-22 |  | 0.043% | 7.5% | 2224 |
| MRTX@2013-07-15 | MRTX | -0.042% | -7.3% | 1112 |
| AVII@2004-01-02 | SRPT | 0.042% | 7.3% | 2328 |
| TSLA@2010-06-29 | TSLA | -0.042% | -7.2% | 2517 |
| LE@2014-04-07 | LE | 0.039% | 6.7% | 1701 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00286 | 134.8% | -0.3854% | -6.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00288 | -92.8% | -0.2674% | -4.7% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00354 | 74.6% | 0.2641% | 4.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00282 | 92.7% | -0.2617% | -4.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00172 | 146.0% | -0.2507% | -4.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00251 | 96.0% | 0.2407% | 4.2% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | -0.00520 | -45.4% | 0.2364% | 4.1% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00350 | 64.4% | -0.2251% | -3.9% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00330 | -60.0% | 0.1978% | 3.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00289 | 67.9% | -0.1961% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -295% of the gross P&L (24% of the absolute contributions); top 10 names: 65%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.11% against 0.14%).
- Against the market: long side 0.48% a year (Sharpe 0.27), short side -0.34% (Sharpe -0.19; positive = its names lagged the market); long share 341%. Raw: long 8.35%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 422% | 0.60% | 0.51 | 0.30 |
| mid | -262% | -0.37% | -0.28 | 0.33 |
| high | -60% | -0.08% | -0.06 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.106% | -74.9% | 2285 |
| HRTX@2014-01-23 | HRTX | 0.082% | 58.0% | 1616 |
| SGMO@2004-01-02 | SGMO | 0.070% | 49.4% | 1890 |
| HTI@2004-11-01 | HALO | -0.066% | -46.4% | 2517 |
| CYTK@2004-04-29 | CYTK | 0.059% | 41.3% | 1155 |
| CCXI@2012-02-08 | CCXI | 0.058% | 40.9% | 483 |
| RETA@2016-05-26 | RETA | -0.057% | -40.6% | 838 |
| ARCT@2017-11-16 | ARCT | 0.057% | 39.9% | 357 |
| CONN@2004-01-02 | CONN | -0.053% | -37.7% | 1970 |
| MSTR@2004-01-02 | MSTR | 0.049% | 34.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00442 | 96.0% | 0.4246% | 30.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00272 | 134.8% | -0.3670% | -25.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00360 | 87.0% | 0.3131% | 22.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00547 | 57.0% | -0.3120% | -22.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00406 | 74.6% | 0.3031% | 21.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00392 | 73.9% | -0.2899% | -20.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00301 | 95.2% | -0.2866% | -20.3% |  |
| 2020-06-25 | GEB@2004-01-02 | INO | -0.00918 | 30.9% | -0.2839% | -20.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00335 | -84.5% | 0.2835% | 20.0% | yes |
| 2021-04-07 | FGEN@2014-11-14 | FGEN | -0.00622 | -43.0% | 0.2677% | 18.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.16 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **54,336**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
