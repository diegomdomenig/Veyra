# r2_fq16_loss_firm_rd_driven__small

Main score in the less liquid half (63-session dollar volume; names outside at 0).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 19% / 9% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.72 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 2.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 2.28% |
| daily turnover | 4.0% |
| cost-model cost a year | 4.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.52% / 0.52% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.35 |
| residual Sharpe after momentum and reversal | 0.48 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.64 |
| rank IC x 100 | 0.16 | 0.22 |
| IC t-stat | 2.72 | 3.54 |
| P&L t-stat, gross, unsmoothed | 1.12 | 1.10 |
| Sharpe, gross, best-net half-life | 0.50 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.48** | 0.08 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.35 | 0.35 | 0.08 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | -0.04 | -0.01 | 0.05 | -0.05 | 0.04 | 0.01 | 0.02 | 0.07 | -0.05 | -0.08 | 0.05 | -0.01 | 0.04 | 0.02 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.35 | 1.19% | 0.78% | 6.2% |
| 2 | 0.32 | 0.46 | 2.05% | 0.65% | 5.2% |
| 5 | 0.25 | 0.38 | 1.63% | 0.59% | 4.6% |
| 10 | 0.21 | 0.33 | 1.33% | 0.55% | 4.3% |
| 20 | 0.23 | 0.35 | 1.42% | 0.52% | 4.1% |
| 40 | 0.33 | 0.45 | 2.01% | 0.50% | 4.0% |
| 60 | 0.37 | 0.50 | 2.28% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.17 | 0.18 | 0.17 | 0.17 | 0.18 | 0.18 | 0.18 | 0.16 | 0.14 | 0.16 | 0.14 | 0.15 | 0.13 | 0.14 | 0.17 | 0.15 | 0.13 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 0.96 | 0.84 | -0.16 | -0.31 | 0.96 | 0.84 |
| 2013 | -0.02 | 0.56 | 0.45 | 1.00 | 0.84 | 0.56 | 0.45 |
| 2014 | 0.27 | -0.16 | -0.27 | 0.64 | 0.49 | -0.16 | -0.27 |
| 2015 | -0.03 | 0.94 | 0.82 | 0.86 | 0.70 | 0.94 | 0.82 |
| 2016 | -0.04 | -1.51 | -1.67 | -0.51 | -0.68 | -1.51 | -1.67 |
| 2017 | -0.08 | -1.45 | -1.56 | -1.67 | -1.83 | -1.45 | -1.56 |
| 2018 | 0.74 | 2.54 | 2.40 | 1.72 | 1.54 | 2.54 | 2.40 |
| 2019 | 0.25 | -0.40 | -0.54 | -0.62 | -0.79 | -0.40 | -0.54 |
| 2020 | 0.10 | 1.57 | 1.43 | 0.21 | 0.03 | 1.57 | 1.43 |
| 2021 | 0.60 | 1.83 | 1.71 | 2.03 | 1.87 | 1.83 | 1.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: 29% of the gross P&L (19% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 3.59% against 3.03%).
- Against the market: long side 2.52% a year (Sharpe 0.32), short side 0.52% (Sharpe 0.07; positive = its names lagged the market); long share 83%. Raw: long 10.37%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 121% | 3.65% | 0.70 | 0.64 |
| mid | -27% | -0.81% | -0.22 | 0.35 |
| high | 6% | 0.19% | 0.37 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITMN@2004-01-02 |  | -0.528% | -17.4% | 564 |
| HTI@2004-11-01 | HALO | 0.496% | 16.4% | 2429 |
| ALNY@2004-05-28 | ALNY | 0.495% | 16.3% | 2517 |
| ISIS@2004-01-02 | IONS | 0.440% | 14.5% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.425% | 14.0% | 694 |
| DXCM@2005-04-14 | DXCM | -0.351% | -11.6% | 2480 |
| CSOD@2011-03-17 |  | -0.350% | -11.6% | 2381 |
| AEGR@2010-10-22 | AEGR | -0.335% | -11.1% | 816 |
| PCRX@2011-02-03 | PCRX | -0.312% | -10.3% | 2346 |
| AVAN@2008-04-07 | CLDX | 0.298% | 9.9% | 920 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.02116 | 170.8% | -3.6129% | -11.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01752 | 168.1% | -2.9456% | -9.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.02550 | 95.9% | 2.4466% | 8.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01724 | 130.4% | 2.2485% | 7.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00926 | 230.9% | 2.1386% | 7.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.02107 | 92.4% | 1.9476% | 6.4% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.04927 | 38.4% | 1.8936% | 6.3% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | 0.03321 | 53.0% | 1.7611% | 5.8% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.02552 | -61.9% | -1.5796% | -5.2% |  |
| 2012-02-08 | IMA@2004-01-02 | ALR | -0.18216 | 8.6% | -1.5749% | -5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -15% of the gross P&L (13% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 2.86% against 2.22%).
- Against the market: long side 1.99% a year (Sharpe 0.25), short side 0.24% (Sharpe 0.03; positive = its names lagged the market); long share 89%. Raw: long 9.25%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 2.16% | 0.41 | 0.67 |
| mid | 3% | 0.06% | 0.02 | 0.32 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HTI@2004-11-01 | HALO | 0.436% | 19.7% | 1553 |
| FOLD@2007-05-31 | FOLD | -0.410% | -18.4% | 921 |
| ITMN@2004-01-02 | ITMN | -0.353% | -15.9% | 413 |
| STRP@2013-08-01 |  | -0.336% | -15.1% | 482 |
| ITCI@2014-01-31 | ITCI | -0.333% | -15.0% | 1395 |
| AXSM@2015-11-19 | AXSM | 0.324% | 14.6% | 467 |
| TGTX@2013-05-30 | TGTX | 0.297% | 13.4% | 1239 |
| SGMO@2004-01-02 | SGMO | 0.283% | 12.7% | 1674 |
| AEGR@2010-10-22 | AEGR | -0.280% | -12.6% | 361 |
| DXCM@2005-04-14 | DXCM | -0.260% | -11.7% | 503 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.02069 | 170.8% | -3.5339% | -15.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.02063 | 130.4% | 2.6912% | 12.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01548 | 168.1% | -2.6015% | -11.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.02642 | 95.9% | 2.5343% | 11.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.01351 | 151.2% | -2.0431% | -9.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00865 | 230.9% | 1.9973% | 9.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.02141 | 92.4% | 1.9785% | 8.9% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.03442 | -49.8% | -1.7127% | -7.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00981 | 171.6% | -1.6839% | -7.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.01763 | 89.7% | 1.5813% | 7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.13 | -6.58 |

## Trials

Trials in this window, every evaluation counted: **29,738**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
