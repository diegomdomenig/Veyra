# r2_fl28_rare_item_reaction_drift__level_h3

FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of the filing's item surprisal for the firm among the prior 231 sessions' filings; held sessions t0+1 .. t0+3.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.87 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.91 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 23% / 17% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.68 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | 0.0067 / 4.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.64 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.80% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.95 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.67 | 0.72 |
| residual Sharpe after momentum and reversal | 0.87 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.93 |
| rank IC x 100 | -0.08 | 0.02 |
| IC t-stat | -0.68 | 0.19 |
| P&L t-stat, gross, unsmoothed | 2.08 | 2.32 |
| Sharpe, gross, best-net half-life | 0.76 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.92 | **0.87** | 0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.67 | 0.62 | 0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.12 | -0.08 | 0.09 | 0.01 | -0.18 | 0.13 | 0.09 | 0.19 | 0.07 | -0.11 | -0.13 | 0.01 | -0.17 | 0.04 | 0.12 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.07 | 0.67 | -7.80% | 8.82% | 70.0% |
| 2 | -2.64 | 0.92 | -4.00% | 5.15% | 40.8% |
| 5 | -1.61 | 0.82 | -2.14% | 2.98% | 23.6% |
| 10 | -0.99 | 0.68 | -1.25% | 1.85% | 14.7% |
| 20 | -0.48 | 0.64 | -0.60% | 1.16% | 9.2% |
| 40 | -0.10 | 0.68 | -0.13% | 0.75% | 6.0% |
| 60 | 0.11 | 0.76 | 0.14% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | 0.15 | 0.00 | -0.14 | -0.23 | -0.05 | -0.09 | -0.03 | -0.03 | -0.07 | -0.01 | 0.03 | 0.01 | -0.02 | -0.12 | -0.03 | -0.07 | -0.05 | -0.02 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | 1.21 | -2.87 | 1.30 | -4.31 | -0.28 | -1.09 |
| 2013 | -0.35 | 0.89 | -3.57 | 0.65 | -5.02 | 0.29 | -0.56 |
| 2014 | 0.28 | 1.53 | -3.00 | 1.71 | -4.03 | 0.53 | -0.24 |
| 2015 | 0.07 | 0.31 | -3.49 | 0.38 | -4.65 | 2.36 | 1.76 |
| 2016 | 0.02 | 0.93 | -2.69 | -0.05 | -4.87 | 0.71 | 0.06 |
| 2017 | -0.05 | 0.62 | -3.17 | 0.39 | -4.24 | -0.43 | -1.22 |
| 2018 | 0.05 | 0.17 | -3.44 | -0.33 | -5.14 | 1.93 | 1.25 |
| 2019 | 0.09 | 1.71 | -1.82 | 1.08 | -3.61 | -0.05 | -0.70 |
| 2020 | -0.22 | 0.90 | -1.60 | 1.26 | -2.30 | 1.17 | 0.61 |
| 2021 | -0.34 | 1.16 | -2.02 | 0.40 | -3.86 | 0.74 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.92

- Top 1% of name-days: 40% of the gross P&L (23% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.31% against 1.40%).
- Against the market: long side 0.49% a year (Sharpe 0.38), short side 0.99% (Sharpe 0.76; positive = its names lagged the market); long share 33%. Raw: long 8.29%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.60% | 0.60 | 0.30 |
| mid | 27% | 0.37% | 0.36 | 0.32 |
| high | 31% | 0.43% | 0.46 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VVUS@2004-01-02 | VVUS | 0.075% | 5.3% | 628 |
| ZGNX@2010-11-23 | ZGNX | 0.065% | 4.7% | 1574 |
| X@2004-01-02 | X | -0.064% | -4.6% | 2517 |
| ACTG@2004-01-02 | ACTG | 0.063% | 4.5% | 1007 |
| WDC@2004-01-02 | WDC | 0.054% | 3.8% | 2517 |
| FLR@2004-01-02 | FLR | 0.053% | 3.8% | 2517 |
| SM@2004-01-02 | SM | -0.052% | -3.7% | 2307 |
| RF@2004-01-02 | RF | -0.050% | -3.6% | 2496 |
| PENN@2004-01-02 | PENN | 0.049% | 3.5% | 2517 |
| RETA@2016-05-26 | RETA | 0.049% | 3.5% | 838 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00392 | 172.2% | 0.6744% | 4.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00203 | 230.9% | -0.4691% | -3.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00568 | -81.2% | 0.4608% | 3.3% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00450 | 64.9% | -0.2920% | -2.1% |  |
| 2020-08-04 | SRNE@2013-10-25 | SRNE | -0.00883 | 31.4% | -0.2774% | -2.0% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.00447 | 56.9% | -0.2546% | -1.8% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00397 | 57.0% | 0.2260% | 1.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00280 | 77.5% | 0.2174% | 1.6% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.00364 | -55.0% | -0.2000% | -1.4% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.00378 | -52.4% | 0.1980% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 19% of the gross P&L (30% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.10% against 1.27%).
- Against the market: long side 0.63% a year (Sharpe 0.38), short side 0.72% (Sharpe 0.44; positive = its names lagged the market); long share 47%. Raw: long 8.43%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.55% | 0.44 | 0.30 |
| mid | 37% | 0.47% | 0.36 | 0.32 |
| high | 20% | 0.25% | 0.21 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VVUS@2004-01-02 | VVUS | 0.098% | 7.7% | 628 |
| TGI@2004-01-02 | TGI | -0.079% | -6.2% | 2517 |
| LCC@2005-09-27 | AAL | -0.073% | -5.8% | 2516 |
| RF@2004-01-02 | RF | -0.071% | -5.6% | 2496 |
| CHEF@2011-07-28 | CHEF | 0.070% | 5.5% | 796 |
| SM@2004-01-02 | SM | -0.069% | -5.4% | 2307 |
| CVI@2007-10-23 | CVI | -0.067% | -5.3% | 2517 |
| ACTG@2004-01-02 | ACTG | 0.063% | 5.0% | 1007 |
| ZGNX@2010-11-23 | ZGNX | 0.061% | 4.8% | 1574 |
| NVAX@2004-01-02 | NVAX | -0.059% | -4.6% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00490 | 172.2% | 0.8435% | 6.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00562 | 74.6% | 0.4191% | 3.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00510 | -81.2% | 0.4136% | 3.3% | yes |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00684 | 57.0% | 0.3901% | 3.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.00642 | -55.0% | -0.3530% | -2.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00460 | 76.3% | -0.3515% | -2.8% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00529 | 66.3% | 0.3509% | 2.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00507 | 64.9% | -0.3289% | -2.6% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | -0.00505 | -64.7% | 0.3265% | 2.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00414 | 77.5% | 0.3207% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.14 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **23,270**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
