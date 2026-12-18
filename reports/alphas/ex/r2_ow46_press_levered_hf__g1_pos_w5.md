# r2_ow46_press_levered_hf__g1_pos_w5

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; __g1_pos, w = 5.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.11 / 1.16 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.78 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 16% / 20% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.56 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.93 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 5.4% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.85% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.54 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.67 | 0.47 |
| residual Sharpe after momentum and reversal | 1.11 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.54 |
| rank IC x 100 | 0.24 | 0.14 |
| IC t-stat | 2.56 | 1.20 |
| P&L t-stat, gross, unsmoothed | 2.23 | 1.45 |
| Sharpe, gross, best-net half-life | 0.65 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.68 | **1.11** | 0.09 | -0.35 | 0.22 |
| unsmoothed (h0) | 0.67 | 1.16 | 0.06 | -0.41 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.01 | 0.28 | 0.01 | -0.05 | 0.22 | 0.47 | -0.08 | 0.40 | 0.00 | -0.40 | -0.33 | -0.47 | -0.31 | 0.38 | 0.52 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.45 | 0.67 | -7.94% | 9.85% | 78.2% |
| 2 | -0.93 | 0.68 | -2.67% | 4.37% | 34.7% |
| 5 | -0.57 | 0.62 | -1.41% | 2.70% | 21.5% |
| 10 | -0.27 | 0.58 | -0.65% | 1.81% | 14.4% |
| 20 | 0.06 | 0.63 | 0.16% | 1.19% | 9.4% |
| 40 | 0.26 | 0.66 | 0.69% | 0.81% | 6.4% |
| 60 | 0.32 | 0.65 | 0.87% | 0.67% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.21 | 0.03 | -0.02 | 0.04 | 0.11 | 0.04 | 0.05 | 0.14 | 0.06 | 0.05 | 0.02 | 0.04 | 0.19 | 0.08 | 0.06 | 0.17 | 0.10 | 0.17 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 2.03 | -1.20 | 1.42 | -5.33 | 0.81 | 0.08 |
| 2013 | -0.18 | -1.12 | -4.79 | -0.30 | -7.87 | -0.58 | -1.22 |
| 2014 | 0.23 | 3.39 | 0.84 | 2.86 | -2.07 | 2.62 | 2.15 |
| 2015 | 0.50 | 1.63 | 0.00 | 1.20 | -2.52 | 0.98 | 0.75 |
| 2016 | 0.12 | 1.91 | 0.04 | 2.33 | -1.70 | -1.48 | -1.85 |
| 2017 | 0.23 | 1.31 | -0.97 | 1.74 | -2.75 | 1.35 | 0.92 |
| 2018 | 0.31 | 0.63 | -1.58 | 0.02 | -4.92 | 0.94 | 0.61 |
| 2019 | 0.68 | 2.31 | 0.32 | 2.17 | -1.93 | 1.46 | 1.06 |
| 2020 | 0.27 | -1.01 | -1.74 | -0.79 | -2.07 | 1.13 | 0.92 |
| 2021 | 0.02 | -0.06 | -1.86 | 0.75 | -3.08 | -0.51 | -0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.68

- Top 1% of name-days: 69% of the gross P&L (16% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 2.09% against 1.95%).
- Against the market: long side 1.78% a year (Sharpe 0.78), short side 0.16% (Sharpe 0.09; positive = its names lagged the market); long share 92%. Raw: long 9.67%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.41% | 0.30 | 0.36 |
| mid | 55% | 1.08% | 0.75 | 0.34 |
| high | 24% | 0.47% | 0.42 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | 0.067% | 3.4% | 1298 |
| AVII@2004-01-02 | SRPT | 0.051% | 2.6% | 2326 |
| AAOI@2013-09-26 | AAOI | 0.046% | 2.4% | 1551 |
| PEGA@2004-01-02 | PEGA | 0.046% | 2.4% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.046% | 2.3% | 2012 |
| EBIX@2004-01-02 | EBIX | 0.046% | 2.3% | 2517 |
| MPET@2004-01-02 | TELL | -0.045% | -2.3% | 520 |
| ZGNX@2010-11-23 | ZGNX | 0.045% | 2.3% | 1572 |
| ACOR@2006-02-10 | ACOR | 0.042% | 2.1% | 1929 |
| NVRO@2014-11-06 | NVRO | 0.041% | 2.1% | 1550 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00400 | 71.9% | 0.2878% | 1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00154 | 170.8% | 0.2635% | 1.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00310 | -84.5% | -0.2619% | -1.3% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00149 | 172.2% | 0.2573% | 1.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00307 | 83.0% | 0.2547% | 1.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00333 | 73.9% | 0.2457% | 1.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00223 | 106.0% | 0.2360% | 1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00207 | 112.4% | -0.2322% | -1.2% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | 0.00423 | -51.0% | -0.2157% | -1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00138 | 151.2% | 0.2085% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 121% of the gross P&L (18% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.33% against 2.16%).
- Against the market: long side 1.92% a year (Sharpe 0.75), short side 0.23% (Sharpe 0.11; positive = its names lagged the market); long share 89%. Raw: long 9.84%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.98% | 0.63 | 0.36 |
| mid | 38% | 0.83% | 0.54 | 0.34 |
| high | 16% | 0.35% | 0.29 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.079% | 3.6% | 1998 |
| SNTA@2007-02-06 | MDGL | 0.060% | 2.8% | 1310 |
| AERI@2013-10-25 | AERI | 0.058% | 2.7% | 1710 |
| INSM@2004-01-02 | INSM | 0.056% | 2.6% | 2039 |
| AAOI@2013-09-26 | AAOI | 0.055% | 2.6% | 1544 |
| AVII@2004-01-02 | SRPT | 0.053% | 2.5% | 2312 |
| FN@2010-06-25 | FN | 0.049% | 2.3% | 2505 |
| ZFGN@2014-06-19 | ZFGN | 0.048% | 2.2% | 245 |
| PEGA@2004-01-02 | PEGA | 0.047% | 2.2% | 2505 |
| CTMX@2015-10-08 | CTMX | -0.045% | -2.1% | 938 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00180 | 281.1% | 0.5056% | 2.3% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00548 | 71.9% | 0.3945% | 1.8% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | 0.00526 | -61.8% | -0.3255% | -1.5% |  |
| 2012-10-31 | OPNT@2004-01-02 | OPNT | 0.01002 | 31.0% | 0.3108% | 1.4% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.00539 | 55.9% | 0.3013% | 1.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00334 | -89.9% | -0.2999% | -1.4% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00352 | -84.5% | -0.2973% | -1.4% | yes |
| 2016-02-12 | AXL@2004-01-02 | AXL | 0.01286 | 22.5% | 0.2889% | 1.3% |  |
| 2019-06-05 | GME@2004-01-02 | GME | 0.00812 | -35.5% | -0.2888% | -1.3% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.00551 | -51.9% | -0.2856% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.24 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **42,786**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
