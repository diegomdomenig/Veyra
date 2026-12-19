# r2_an52_pt_batch_relative__ctrl_unb

Control: unbatched dT, every named-broker target change, DECAY(dT, k, 42); overlaps summed.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.27 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.49 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -59% / 28% / 40% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.34% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.97% / 0.13% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.28 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.27 | 0.23 |
| residual Sharpe after momentum and reversal | 0.27 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.35 |
| rank IC x 100 | 0.12 | 0.17 |
| IC t-stat | 1.79 | 2.11 |
| P&L t-stat, gross, unsmoothed | 0.89 | 0.77 |
| Sharpe, gross, best-net half-life | 0.43 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.17 |
| best-net half-life | 40 | 40 |
| style R² | 0.64 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.43 | **0.27** | 0.86 | -0.06 | 0.64 |
| unsmoothed (h0) | 0.27 | 0.21 | 0.65 | -0.21 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.10 | 0.08 | -0.06 | -0.08 | 0.75 | 0.03 | 0.32 | 0.20 | -0.32 | -0.32 | -0.26 | -0.22 | 0.25 | 0.64 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.27 | -0.55% | 1.87% | 14.9% |
| 2 | 0.10 | 0.36 | 0.57% | 1.29% | 10.3% |
| 5 | 0.16 | 0.39 | 0.87% | 1.02% | 8.1% |
| 10 | 0.16 | 0.36 | 0.88% | 0.81% | 6.4% |
| 20 | 0.21 | 0.38 | 1.08% | 0.62% | 4.9% |
| 40 | 0.28 | 0.43 | 1.34% | 0.48% | 3.8% |
| 60 | 0.27 | 0.41 | 1.28% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.14 | 0.19 | 0.14 | 0.14 | 0.15 | 0.19 | 0.21 | 0.20 | 0.20 | 0.20 | 0.19 | 0.16 | 0.15 | 0.16 | 0.17 | 0.16 | 0.17 | 0.18 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -0.03 | -0.23 | -0.44 | -1.01 | -0.03 | -0.23 |
| 2013 | 0.02 | 0.97 | 0.73 | 0.65 | -0.05 | 0.97 | 0.73 |
| 2014 | 0.22 | 1.79 | 1.56 | 1.43 | 0.90 | 1.79 | 1.56 |
| 2015 | 0.36 | 1.42 | 1.28 | 2.22 | 1.81 | 1.42 | 1.28 |
| 2016 | -0.09 | -0.66 | -0.83 | -0.18 | -0.50 | -0.66 | -0.83 |
| 2017 | -0.21 | 0.57 | 0.43 | 0.05 | -0.19 | 0.57 | 0.43 |
| 2018 | 0.18 | 1.00 | 0.85 | -0.27 | -0.70 | 1.00 | 0.85 |
| 2019 | 0.19 | -1.07 | -1.22 | -0.26 | -0.71 | -1.07 | -1.22 |
| 2020 | 0.15 | 0.25 | 0.15 | 0.03 | -0.26 | 0.25 | 0.15 |
| 2021 | 0.28 | 0.91 | 0.75 | 0.09 | -0.38 | 0.91 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.43

- Top 1% of name-days: -59% of the gross P&L (28% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 2.35% against 2.08%).
- Against the market: long side 1.97% a year (Sharpe 0.57), short side 0.13% (Sharpe 0.04; positive = its names lagged the market); long share 94%. Raw: long 9.83%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.27% | -0.22 | 0.13 |
| mid | 28% | 0.57% | 0.32 | 0.27 |
| high | 86% | 1.78% | 0.45 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYNE@2015-08-05 | ZYNE | -0.284% | -13.7% | 425 |
| NVDA@2004-01-02 | NVDA | 0.234% | 11.3% | 2517 |
| MNK@2013-07-01 | MNK | 0.188% | 9.0% | 479 |
| AMD@2004-01-02 | AMD | 0.184% | 8.9% | 1532 |
| TDSC@2004-01-02 | DDD | 0.146% | 7.0% | 2434 |
| VRX@2004-01-02 | BHC | 0.125% | 6.0% | 2517 |
| TGTX@2013-05-30 | TGTX | 0.121% | 5.8% | 1308 |
| SQ@2015-11-19 | SQ | 0.118% | 5.7% | 1278 |
| TSLA@2010-06-29 | TSLA | 0.114% | 5.5% | 2517 |
| URBN@2004-01-02 | URBN | -0.109% | -5.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.06017 | -35.5% | 2.1361% | 10.3% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.02417 | 52.5% | -1.2689% | -6.1% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01831 | 50.0% | -0.9161% | -4.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00911 | 87.7% | -0.7993% | -3.9% |  |
| 2016-09-23 | TWTR@2013-11-07 | TWTR | -0.03173 | 21.4% | -0.6795% | -3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00459 | 145.0% | 0.6654% | 3.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00580 | 112.4% | -0.6517% | -3.1% |  |
| 2017-11-09 | MNK@2013-07-01 | MNK | -0.05838 | 11.1% | -0.6487% | -3.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00674 | 88.3% | -0.5957% | -2.9% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.00954 | -61.6% | 0.5883% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -19% of the gross P&L (25% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 1.14% against 1.57%).
- Against the market: long side 1.44% a year (Sharpe 0.30), short side 0.17% (Sharpe 0.04; positive = its names lagged the market); long share 90%. Raw: long 9.09%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | -0.60% | -0.31 | 0.11 |
| mid | -67% | -1.05% | -0.39 | 0.25 |
| high | 205% | 3.22% | 0.64 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.615% | 39.1% | 1136 |
| ESPR@2013-06-26 | ESPR | -0.470% | -29.9% | 530 |
| MNK@2013-07-01 | MNK | 0.380% | 24.2% | 210 |
| OMER@2009-10-08 | OMER | -0.374% | -23.8% | 230 |
| ZGNX@2010-11-23 | ZGNX | 0.339% | 21.6% | 255 |
| SM@2004-01-02 | SM | 0.302% | 19.2% | 906 |
| ATW@2004-01-02 | ATW | -0.269% | -17.1% | 429 |
| GPRO@2014-06-26 | GPRO | 0.237% | 15.1% | 377 |
| AVII@2004-01-02 | SRPT | 0.198% | 12.6% | 1105 |
| BCEI@2011-12-15 |  | 0.192% | 12.2% | 731 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.14036 | 51.7% | 7.2576% | 46.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.05758 | 73.9% | 4.2523% | 27.1% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.09257 | -35.5% | 3.2864% | 20.9% |  |
| 2017-10-02 | ZGNX@2010-11-23 | ZGNX | 0.24281 | 11.0% | 2.6671% | 17.0% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.02786 | 52.5% | -1.4629% | -9.3% |  |
| 2017-08-03 | CENX@2004-01-02 | CENX | 0.07033 | -20.4% | -1.4326% | -9.1% |  |
| 2017-08-17 | ESPR@2013-06-26 | ESPR | 0.20574 | -6.9% | -1.4182% | -9.0% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.06306 | 21.2% | -1.3377% | -8.5% |  |
| 2017-08-14 | ZYNE@2015-08-05 | ZYNE | -0.14244 | -8.7% | 1.2360% | 7.9% |  |
| 2017-07-25 | SM@2004-01-02 | SM | -0.16615 | 7.3% | -1.2199% | -7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.14 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **93,137**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
