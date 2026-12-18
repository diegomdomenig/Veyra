# r2_fc6_sue_streak__blend_er

Mean of the centred ranks of the EPS streak score (main) and the revenue streak score (__rev), over those available.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -120% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0092 |
| IC information ratio, annualised | 2.42 |
| IC t-stat (Newey-West, 10 lags) | 7.54 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0092 / 7.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.38 |
| residual Sharpe after momentum and reversal | 0.37 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.44 |
| rank IC x 100 | 0.92 | 1.03 |
| IC t-stat | 7.54 | 7.06 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.21 |
| Sharpe, gross, best-net half-life | 0.39 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.37** | 0.44 | 0.03 | 0.66 |
| unsmoothed (h0) | 0.56 | 0.37 | 0.44 | 0.03 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | 0.14 | 0.04 | -0.03 | 0.06 | 0.66 | -0.08 | 0.49 | 0.12 | -0.41 | -0.40 | -0.18 | -0.29 | 0.56 | 0.73 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.56 | 0.25% | 0.89% | 7.1% |
| 2 | 0.10 | 0.43 | 0.24% | 0.56% | 4.5% |
| 5 | 0.09 | 0.37 | 0.21% | 0.44% | 3.5% |
| 10 | 0.14 | 0.38 | 0.33% | 0.35% | 2.8% |
| 20 | 0.15 | 0.38 | 0.37% | 0.32% | 2.5% |
| 40 | 0.16 | 0.38 | 0.39% | 0.29% | 2.3% |
| 60 | 0.17 | 0.39 | 0.42% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.92 | 0.86 | 0.84 | 0.84 | 0.81 | 0.82 | 0.81 | 0.79 | 0.78 | 0.75 | 0.76 | 0.76 | 0.76 | 0.73 | 0.73 | 0.72 | 0.72 | 0.71 | 0.71 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.85 | 0.91 | 0.18 | 0.91 | 0.18 | 0.06 | -0.26 |
| 2013 | 0.59 | -0.06 | -0.95 | -0.06 | -0.95 | -0.49 | -0.88 |
| 2014 | 0.84 | 1.28 | 0.32 | 1.28 | 0.32 | 1.81 | 1.39 |
| 2015 | 1.74 | 2.00 | 1.51 | 2.00 | 1.51 | 1.92 | 1.68 |
| 2016 | 0.22 | -1.31 | -1.81 | -1.31 | -1.81 | -1.76 | -1.97 |
| 2017 | 1.79 | 2.77 | 2.13 | 2.77 | 2.13 | 1.59 | 1.34 |
| 2018 | 0.93 | 1.37 | 0.64 | 1.37 | 0.64 | 1.14 | 0.87 |
| 2019 | 0.25 | -0.74 | -1.29 | -0.74 | -1.29 | -0.71 | -0.96 |
| 2020 | 0.68 | -0.08 | -0.32 | -0.08 | -0.32 | 0.43 | 0.30 |
| 2021 | 1.35 | 1.75 | 1.29 | 1.75 | 1.29 | 0.76 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: -120% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.52% against 1.39%).
- Against the market: long side 1.04% a year (Sharpe 0.75), short side 0.34% (Sharpe 0.25; positive = its names lagged the market); long share 76%. Raw: long 8.91%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.51% | 0.55 | 0.32 |
| mid | 46% | 0.64% | 0.60 | 0.33 |
| high | 17% | 0.24% | 0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.066% | -4.7% | 1858 |
| NVAX@2004-01-02 | NVAX | -0.042% | -3.0% | 882 |
| PTCT@2013-06-20 | PTCT | 0.035% | 2.5% | 1631 |
| FLGT@2016-09-29 | FLGT | 0.034% | 2.5% | 402 |
| IDXX@2004-01-02 | IDXX | 0.033% | 2.4% | 2384 |
| MPWR@2004-11-19 | MPWR | 0.032% | 2.3% | 2214 |
| STRP@2013-08-01 |  | -0.032% | -2.3% | 508 |
| NFLX@2004-01-02 | NFLX | 0.029% | 2.1% | 2371 |
| AA@2016-11-01 | AA | 0.028% | 2.0% | 1001 |
| NVCR@2015-10-02 | NVCR | 0.028% | 2.0% | 995 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00090 | 295.4% | -0.2670% | -1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00099 | 199.7% | 0.1977% | 1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00068 | 281.1% | 0.1914% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00094 | 193.5% | 0.1820% | 1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00130 | 134.8% | -0.1748% | -1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00158 | 103.9% | -0.1645% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00120 | 130.0% | 0.1559% | 1.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00163 | -81.2% | -0.1322% | -1.0% | yes |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00137 | 92.5% | 0.1271% | 0.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00136 | -92.8% | 0.1265% | 0.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.94 | 0.84 | 1.01 |

## Trials

Trials in this window, every evaluation counted: **46,720**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
