# r2_an33_pt_rev_net_of_price__vol_w10

As vol over the last 10 sessions.

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.12** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.12 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.16 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 93% / 24% / 41% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.22 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 2.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.93 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.77 |
| Sharpe, net, traded one session later | 0.77 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 1.85% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.77% / 0.93% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 1.26 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.61 | 0.54 |
| residual Sharpe after momentum and reversal | 1.12 | 1.29 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 1.31 |
| rank IC x 100 | 0.11 | 0.11 |
| IC t-stat | 2.22 | 2.34 |
| P&L t-stat, gross, unsmoothed | 1.93 | 1.69 |
| Sharpe, gross, best-net half-life | 1.12 | 1.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.77 | 0.99 |
| best-net half-life | 40 | 40 |
| style R² | 0.04 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.12 | **1.12** | -0.06 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.61 | 0.58 | -0.03 | 0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.10 | 0.04 | -0.01 | 0.02 | -0.01 | -0.10 | -0.09 | -0.05 | -0.09 | 0.00 | 0.09 | 0.03 | 0.07 | -0.03 | 0.04 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.61 | -1.94% | 5.09% | 40.4% |
| 2 | 0.15 | 0.73 | 0.82% | 2.91% | 23.1% |
| 5 | 0.43 | 0.93 | 1.84% | 1.94% | 15.4% |
| 10 | 0.50 | 0.95 | 1.70% | 1.32% | 10.5% |
| 20 | 0.61 | 1.01 | 1.65% | 0.87% | 6.9% |
| 40 | 0.77 | 1.12 | 1.85% | 0.61% | 4.9% |
| 60 | 0.72 | 1.06 | 1.66% | 0.54% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.14 | 0.10 | 0.12 | 0.10 | 0.10 | 0.07 | 0.05 | 0.07 | 0.02 | 0.01 | 0.04 | 0.03 | -0.01 | -0.02 | -0.00 | -0.02 | -0.00 | 0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -1.12 | -1.52 | -0.45 | -1.57 | -1.12 | -1.52 |
| 2013 | 0.17 | 0.24 | -0.58 | 2.15 | -0.03 | 0.24 | -0.58 |
| 2014 | -0.09 | 1.15 | 0.69 | 1.31 | 0.38 | 1.15 | 0.69 |
| 2015 | 0.24 | 0.10 | -0.19 | -0.50 | -1.24 | 0.10 | -0.19 |
| 2016 | 0.12 | -0.20 | -0.52 | 1.36 | 0.50 | -0.20 | -0.52 |
| 2017 | 0.38 | 3.14 | 2.98 | 0.51 | 0.18 | 3.14 | 2.98 |
| 2018 | -0.07 | 2.68 | 2.39 | -0.42 | -1.53 | 2.68 | 2.39 |
| 2019 | 0.18 | 0.86 | 0.30 | 0.63 | -0.80 | 0.86 | 0.30 |
| 2020 | 0.14 | 0.80 | 0.33 | 2.69 | 1.24 | 0.80 | 0.33 |
| 2021 | 0.17 | 2.10 | 1.53 | 1.85 | 0.29 | 2.10 | 1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.12

- Top 1% of name-days: 93% of the gross P&L (24% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 2.68% against 2.71%).
- Against the market: long side 1.77% a year (Sharpe 0.76), short side 0.93% (Sharpe 0.44; positive = its names lagged the market); long share 65%. Raw: long 9.30%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.48% | 0.46 | 0.13 |
| mid | 33% | 0.90% | 0.55 | 0.28 |
| high | 49% | 1.34% | 0.76 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.687% | 25.3% | 2171 |
| FOSL@2004-01-02 | FOSL | 0.397% | 14.6% | 2001 |
| TGTX@2013-05-30 | TGTX | 0.155% | 5.7% | 1308 |
| ACHN@2006-10-26 | ACHN | -0.129% | -4.8% | 776 |
| SOLR@2008-07-24 |  | 0.121% | 4.5% | 472 |
| AVII@2004-01-02 | SRPT | -0.106% | -3.9% | 2175 |
| CRZO@2004-01-02 |  | -0.098% | -3.6% | 1476 |
| RIG@2004-01-02 | RIG | 0.097% | 3.6% | 1422 |
| AERI@2013-10-25 | AERI | -0.089% | -3.3% | 1131 |
| P@2011-06-15 |  | 0.088% | 3.2% | 1411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-10 | FOSL@2004-01-02 | FOSL | 0.09906 | 16.2% | 1.6044% | 5.9% |  |
| 2018-01-09 | NKTR@2004-01-02 | NKTR | 0.07450 | 18.5% | 1.3796% | 5.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.01108 | 87.7% | 0.9719% | 3.6% |  |
| 2017-11-10 | PEN@2015-09-18 | PEN | -0.09906 | -8.3% | 0.8208% | 3.0% |  |
| 2017-12-07 | NKTR@2004-01-02 | NKTR | 0.07754 | 10.3% | 0.8021% | 3.0% |  |
| 2018-01-24 | PBYI@2012-10-19 | PBYI | -0.02773 | -28.8% | 0.7992% | 2.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00739 | -92.8% | 0.6850% | 2.5% | yes |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00911 | 71.9% | -0.6553% | -2.4% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00793 | 81.6% | -0.6470% | -2.4% |  |
| 2015-11-06 | ZSPH@2014-06-18 | ZSPH | -0.01579 | 40.6% | -0.6417% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: 28% of the gross P&L (23% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 3.15% against 3.38%).
- Against the market: long side 3.00% a year (Sharpe 0.66), short side 0.40% (Sharpe 0.09; positive = its names lagged the market); long share 88%. Raw: long 10.52%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.98% | -0.40 | 0.10 |
| mid | 39% | 1.33% | 0.35 | 0.23 |
| high | 89% | 3.02% | 0.74 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | -0.670% | -19.8% | 296 |
| AUXL@2004-07-23 | AUXL | 0.446% | 13.2% | 68 |
| AERI@2013-10-25 | AERI | -0.436% | -12.9% | 110 |
| CJES@2011-07-29 | CJES | 0.348% | 10.3% | 70 |
| LPI@2011-12-15 | LPI | -0.315% | -9.3% | 156 |
| OSG@2004-01-02 | OSG | 0.306% | 9.0% | 10 |
| NKTR@2004-01-02 | NKTR | 0.306% | 9.0% | 194 |
| ZYNE@2015-08-05 | ZYNE | -0.287% | -8.5% | 17 |
| ICPT@2012-10-11 | ICPT | 0.258% | 7.6% | 225 |
| JOYG@2004-01-02 | JOY | 0.251% | 7.4% | 139 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.09959 | 44.9% | 4.4705% | 13.3% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.09816 | -37.5% | -3.6856% | -10.9% |  |
| 2016-08-05 | PTCT@2013-06-20 | PTCT | -0.08090 | 27.6% | -2.2317% | -6.6% |  |
| 2016-10-06 | TWTR@2013-11-07 | TWTR | -0.10411 | -20.1% | 2.0932% | 6.2% |  |
| 2016-05-25 | LPI@2011-12-15 | LPI | -0.20203 | 9.9% | -1.9934% | -5.9% |  |
| 2015-08-28 | CJES@2011-07-29 | CJES | 0.07684 | 22.1% | 1.7014% | 5.0% |  |
| 2016-08-09 | SINA@2004-01-02 | SINA | 0.11099 | 15.2% | 1.6817% | 5.0% |  |
| 2012-03-15 | OSG@2004-01-02 | OSG | 0.14424 | 11.5% | 1.6594% | 4.9% |  |
| 2017-03-09 | MW@2004-01-02 | TLRD | -0.05135 | -32.2% | 1.6544% | 4.9% |  |
| 2015-10-19 | PMCS@2004-01-02 | PMCS | -0.10627 | 14.6% | -1.5463% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.13 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **91,863**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
