# r2_fl28_rare_item_reaction_drift__all

FL28 control: sum of z0 over every non-earnings 8-K, rarity ignored (generic filing-news momentum), held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 15% / 29% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / 0.42% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | -0.06 |
| residual Sharpe after momentum and reversal | 0.28 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.26 |
| rank IC x 100 | -0.04 | -0.04 |
| IC t-stat | -0.47 | -0.49 |
| P&L t-stat, gross, unsmoothed | -0.08 | -0.18 |
| Sharpe, gross, best-net half-life | 0.33 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.28** | 0.15 | -0.05 | 0.28 |
| unsmoothed (h0) | -0.03 | 0.31 | 0.02 | -0.17 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.24 | -0.01 | 0.04 | -0.02 | -0.13 | 0.46 | 0.12 | 0.14 | 0.24 | -0.19 | -0.21 | -0.13 | -0.20 | 0.11 | 0.31 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.40 | -0.03 | -3.71% | 3.42% | 27.1% |
| 2 | -1.86 | 0.05 | -2.66% | 2.49% | 19.8% |
| 5 | -1.52 | 0.12 | -2.02% | 1.93% | 15.3% |
| 10 | -1.20 | 0.12 | -1.51% | 1.42% | 11.2% |
| 20 | -0.81 | 0.19 | -1.01% | 1.00% | 8.0% |
| 40 | -0.48 | 0.29 | -0.61% | 0.73% | 5.8% |
| 60 | -0.33 | 0.33 | -0.44% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.07 | -0.11 | -0.06 | -0.11 | -0.03 | 0.06 | 0.06 | 0.08 | 0.02 | 0.07 | 0.08 | 0.00 | -0.12 | -0.09 | -0.12 | -0.06 | -0.04 | -0.02 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | 0.46 | -0.27 | -0.96 | -4.22 | 0.46 | -0.27 |
| 2013 | 0.15 | 0.88 | 0.01 | 1.25 | -1.89 | 0.88 | 0.01 |
| 2014 | 0.01 | 1.53 | 0.74 | 0.31 | -3.03 | 1.53 | 0.74 |
| 2015 | -0.05 | 1.20 | 0.63 | 0.42 | -2.16 | 1.20 | 0.63 |
| 2016 | -0.07 | -1.33 | -2.05 | 0.77 | -1.76 | -1.33 | -2.05 |
| 2017 | 0.13 | 1.33 | 0.51 | -0.61 | -3.36 | 1.33 | 0.51 |
| 2018 | -0.28 | 0.56 | -0.13 | -1.54 | -4.08 | 0.56 | -0.13 |
| 2019 | 0.22 | -0.84 | -1.60 | -0.56 | -3.14 | -0.84 | -1.60 |
| 2020 | 0.02 | -0.88 | -1.35 | -0.77 | -2.22 | -0.88 | -1.35 |
| 2021 | -0.24 | 1.33 | 0.70 | 1.61 | -0.40 | 1.33 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: -64% of the gross P&L (15% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.37% against 0.44%).
- Against the market: long side 0.04% a year (Sharpe 0.05), short side 0.42% (Sharpe 0.43; positive = its names lagged the market); long share 8%. Raw: long 7.89%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.10% | 0.13 | 0.32 |
| mid | 67% | 0.29% | 0.39 | 0.32 |
| high | 11% | 0.05% | 0.06 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.068% | -15.5% | 1595 |
| GME@2004-01-02 | GME | 0.065% | 14.7% | 2285 |
| MGNX@2013-10-10 | MGNX | -0.050% | -11.4% | 1742 |
| IMMU@2004-01-02 |  | 0.039% | 8.9% | 926 |
| TDSC@2004-01-02 | DDD | 0.039% | 8.8% | 2434 |
| AERI@2013-10-25 | AERI | -0.037% | -8.5% | 1723 |
| CWH@2016-10-07 | CWH | 0.036% | 8.1% | 1070 |
| AAOI@2013-09-26 | AAOI | 0.035% | 8.0% | 1553 |
| WTW@2004-01-02 | WW | 0.035% | 7.9% | 2411 |
| ESV@2004-01-02 |  | 0.033% | 7.6% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00472 | 86.9% | -0.4102% | -9.4% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | -0.00682 | 37.5% | -0.2555% | -5.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00109 | 230.9% | -0.2523% | -5.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00165 | 151.2% | 0.2493% | 5.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00081 | 295.4% | 0.2380% | 5.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00162 | 134.8% | 0.2179% | 5.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00217 | -81.2% | -0.1759% | -4.0% | yes |
| 2020-08-04 | SRNE@2013-10-25 | SRNE | 0.00494 | 31.4% | 0.1552% | 3.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00206 | 74.6% | -0.1535% | -3.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00100 | 146.0% | 0.1467% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 296% of the gross P&L (19% of the absolute contributions); top 10 names: -910%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against -0.04%).
- Against the market: long side -0.44% a year (Sharpe -0.39), short side 0.39% (Sharpe 0.31; positive = its names lagged the market); long share 827%. Raw: long 7.42%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -955% | 0.38% | 0.42 | 0.30 |
| mid | 231% | -0.09% | -0.10 | 0.32 |
| high | 824% | -0.33% | -0.36 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.099% | -245.5% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.069% | -172.2% | 985 |
| TGTX@2013-05-30 | TGTX | 0.054% | -133.7% | 1579 |
| MGNX@2013-10-10 | MGNX | -0.052% | 130.2% | 1742 |
| RUN@2015-08-05 | RUN | 0.050% | -124.9% | 1300 |
| LXU@2004-01-02 | LXU | 0.050% | -124.0% | 1592 |
| ACOR@2006-02-10 | ACOR | 0.048% | -118.6% | 1929 |
| AAOI@2013-09-26 | AAOI | 0.047% | -115.8% | 1553 |
| PATK@2004-01-02 | PATK | 0.045% | -111.6% | 1491 |
| SM@2004-01-02 | SM | -0.043% | 106.2% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00152 | 230.9% | -0.3514% | 87.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00179 | 172.2% | -0.3085% | 76.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00209 | 134.8% | 0.2815% | -70.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00211 | 130.4% | -0.2751% | 68.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00266 | -81.2% | -0.2160% | 53.8% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00207 | 103.9% | -0.2149% | 53.5% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00240 | 81.4% | 0.1956% | -48.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00204 | 96.0% | 0.1954% | -48.7% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00255 | -69.4% | 0.1767% | -44.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00204 | -85.4% | 0.1739% | -43.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.04 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **22,094**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
