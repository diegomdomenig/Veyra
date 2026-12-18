# r2_fs88_line_item_withdrawal

Minus the summed weights of watched lines withdrawn in filings known in the last 126 sessions: a line (weight 1: cogs, gross profit, operating income; 0.5: R&D, SG&A, receivables, inventory stages, allowance, warranty, rpo, remaining buyback authorisation) absent from an original 10-Q (10-K) after being reported in each of the previous six 10-Qs (three 10-Ks); tag switches (another tag carries the line's comparative value) dropped; gross profit only with cogs gone; ASC 606 / CECL adoption years masked; known at filed + 1; other names 0.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.18** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.16 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -813% / 28% / -204% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | -0.09 |
| residual Sharpe after momentum and reversal | 0.27 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.22 |
| rank IC x 100 | 0.16 | -0.11 |
| IC t-stat | 0.97 | -0.69 |
| P&L t-stat, gross, unsmoothed | -0.28 | -0.28 |
| Sharpe, gross, best-net half-life | 0.18 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.18 | **0.27** | 0.02 | -0.07 | 0.02 |
| unsmoothed (h0) | -0.08 | -0.02 | 0.02 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.00 | -0.00 | 0.02 | -0.07 | -0.04 | 0.03 | 0.14 | 0.09 | 0.06 | -0.01 | -0.06 | -0.08 | -0.02 | 0.01 | 0.04 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | -0.08 | -0.97% | 0.54% | 4.3% |
| 2 | -0.40 | -0.12 | -0.94% | 0.43% | 3.4% |
| 5 | -0.37 | -0.11 | -0.87% | 0.39% | 3.1% |
| 10 | -0.36 | -0.10 | -0.83% | 0.36% | 2.9% |
| 20 | -0.28 | -0.02 | -0.61% | 0.33% | 2.6% |
| 40 | -0.16 | 0.09 | -0.34% | 0.30% | 2.4% |
| 60 | -0.08 | 0.18 | -0.17% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.20 | 0.19 | 0.17 | 0.19 | 0.17 | 0.17 | 0.19 | 0.17 | 0.16 | 0.16 | 0.18 | 0.17 | 0.16 | 0.16 | 0.13 | 0.11 | 0.11 | 0.13 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.96 | 0.13 | -0.04 | -0.02 | -0.23 | 0.13 | -0.04 |
| 2013 | 0.15 | 1.02 | 0.83 | 0.67 | 0.36 | 1.02 | 0.83 |
| 2014 | 0.65 | -1.03 | -1.28 | -1.02 | -1.42 | -1.03 | -1.28 |
| 2015 | -0.54 | 1.67 | 1.37 | 1.13 | 0.85 | 1.67 | 1.37 |
| 2016 | -0.56 | -0.95 | -1.22 | -1.23 | -1.56 | -0.95 | -1.22 |
| 2017 | 0.99 | 0.39 | 0.12 | -0.12 | -0.47 | 0.39 | 0.12 |
| 2018 | 0.50 | 0.35 | 0.01 | -0.58 | -0.93 | 0.35 | 0.01 |
| 2019 | 0.42 | -0.13 | -0.47 | 0.35 | -0.05 | -0.13 | -0.47 |
| 2020 | 0.87 | 0.02 | -0.23 | -1.09 | -1.40 | 0.02 | -0.23 |
| 2021 | -0.50 | 0.13 | -0.17 | 1.15 | 0.79 | 0.13 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.18

- Top 1% of name-days: -813% of the gross P&L (28% of the absolute contributions); top 10 names: -204%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.31% against 0.36%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side 0.37% (Sharpe 0.18; positive = its names lagged the market); long share -2%. Raw: long 7.65%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.13% | 0.10 | 0.25 |
| mid | 78% | 0.28% | 0.20 | 0.30 |
| high | -14% | -0.05% | -0.04 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNXLD@2010-12-10 | UNXL | 0.257% | 72.2% | 381 |
| SGMS@2004-01-02 | SGMS | -0.202% | -56.8% | 2375 |
| GOOG@2004-08-19 | GOOG | -0.175% | -49.3% | 841 |
| YHOO@2004-01-02 | AABA | -0.166% | -46.8% | 1285 |
| ITT@2004-01-02 | ITT | -0.129% | -36.4% | 2375 |
| WFR@2004-01-02 | SUNE | 0.120% | 33.8% | 671 |
| OMI@2004-01-02 | OMI | -0.116% | -32.6% | 2225 |
| CRR@2004-01-02 | CRR | -0.106% | -29.9% | 1579 |
| ICUI@2004-01-02 | ICUI | -0.103% | -29.1% | 2375 |
| SWKS@2004-01-02 | SWKS | -0.102% | -28.7% | 2375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.03303 | -26.0% | 0.8585% | 24.2% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.03134 | -23.1% | 0.7241% | 20.4% |  |
| 2013-07-08 | UNXLD@2010-12-10 | UNXL | -0.02975 | 16.1% | -0.4790% | -13.5% |  |
| 2012-08-03 | ITT@2004-01-02 | ITT | -0.04098 | 11.5% | -0.4711% | -13.3% |  |
| 2013-10-31 | CRR@2004-01-02 | CRR | -0.01645 | 28.3% | -0.4659% | -13.1% |  |
| 2013-01-31 | CBT@2004-01-02 | CBT | -0.03555 | -12.9% | 0.4576% | 12.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00465 | 98.0% | -0.4554% | -12.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00520 | -87.3% | 0.4540% | 12.8% | yes |
| 2012-11-13 | AKS@2004-01-02 | AKS | -0.02449 | -17.6% | 0.4306% | 12.1% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00521 | 81.4% | -0.4236% | -11.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 2332% of the gross P&L (35% of the absolute contributions); top 10 names: 356%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.20% against -0.20%).
- Against the market: long side 0.27% a year (Sharpe 0.24), short side -0.46% (Sharpe -0.18; positive = its names lagged the market); long share -144%. Raw: long 7.75%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 199% | -0.40% | -0.25 | 0.25 |
| mid | -235% | 0.47% | 0.29 | 0.29 |
| high | 136% | -0.27% | -0.20 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | 0.182% | -91.5% | 671 |
| MRO@2004-01-02 | MRO | -0.158% | 79.4% | 2245 |
| SGMS@2004-01-02 | SGMS | -0.148% | 74.4% | 2308 |
| FMI@2013-09-25 |  | -0.122% | 61.5% | 862 |
| INSP@2004-01-02 | BCOR | -0.121% | 60.9% | 2308 |
| UNXLD@2010-12-10 | UNXL | 0.121% | -60.9% | 381 |
| GOOG@2004-08-19 | GOOG | -0.120% | 60.5% | 774 |
| SYNA@2004-01-02 | SYNA | -0.117% | 58.8% | 2308 |
| CREE@2004-01-02 | WOLF | -0.116% | 58.4% | 2308 |
| CBT@2004-01-02 | CBT | -0.110% | 55.0% | 2308 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01540 | -87.3% | 1.3451% | -67.7% | yes |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01536 | 45.6% | -0.7007% | 35.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00693 | 98.0% | -0.6788% | 34.1% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.01578 | 41.7% | -0.6583% | 33.1% |  |
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.02364 | -26.0% | 0.6146% | -30.9% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.02370 | -23.1% | 0.5475% | -27.5% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.01396 | 37.7% | -0.5258% | 26.4% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.01548 | 33.0% | -0.5114% | 25.7% |  |
| 2014-02-06 | AKAM@2004-01-02 | AKAM | -0.02386 | 20.6% | -0.4910% | 24.7% |  |
| 2012-08-03 | ITT@2004-01-02 | ITT | -0.04108 | 11.5% | -0.4722% | 23.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.22 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **48,050**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
