# r2_fl49_shelf_runup_hazard__post126

FL49 after the takedown: -1 for 126 sessions from an offering prospectus (424B2/4/5, no note programmes, known by 15:30) by a firm whose non-automatic shelf was open (known in the 252 sessions before, unused) the session before; others 0, sessions with none NaN.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.80 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.74 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -31% / 43% / -60% |
| rank IC (1 session ahead), mean | -0.0079 |
| IC information ratio, annualised | -0.92 |
| IC t-stat (Newey-West, 10 lags) | -2.98 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0117 / -1.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 2.79% |
| daily turnover | 3.6% |
| cost-model cost a year | 2.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 2.82% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.46 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.44 | 0.33 |
| residual Sharpe after momentum and reversal | 0.80 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.58 |
| rank IC x 100 | -0.79 | -0.14 |
| IC t-stat | -2.98 | -0.81 |
| P&L t-stat, gross, unsmoothed | 1.38 | 1.00 |
| Sharpe, gross, best-net half-life | 0.64 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.39 |
| best-net half-life | 60 | 40 |
| style R² | 0.19 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.80** | -0.34 | -0.03 | 0.08 |
| unsmoothed (h0) | 0.44 | 0.50 | -0.30 | 0.07 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | -0.25 | 0.08 | 0.01 | -0.23 | -0.29 | 0.02 | -0.09 | 0.05 | 0.10 | 0.17 | 0.28 | 0.17 | -0.09 | 0.19 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.44 | 1.92% | 0.77% | 6.1% |
| 2 | 0.34 | 0.47 | 2.24% | 0.61% | 4.8% |
| 5 | 0.38 | 0.50 | 2.46% | 0.55% | 4.4% |
| 10 | 0.42 | 0.54 | 2.64% | 0.52% | 4.1% |
| 20 | 0.47 | 0.59 | 2.83% | 0.49% | 3.9% |
| 40 | 0.51 | 0.64 | 2.91% | 0.46% | 3.7% |
| 60 | 0.51 | 0.64 | 2.79% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.79 | -0.80 | -0.78 | -0.75 | -0.71 | -0.72 | -0.71 | -0.72 | -0.73 | -0.75 | -0.79 | -0.78 | -0.77 | -0.77 | -0.78 | -0.73 | -0.74 | -0.75 | -0.76 | -0.76 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.56 | 1.98 | 1.83 | 1.63 | 1.46 | 1.98 | 1.83 |
| 2013 | -0.22 | 0.97 | 0.81 | 0.31 | 0.11 | 0.97 | 0.81 |
| 2014 | -1.17 | -0.79 | -0.93 | -1.45 | -1.59 | -0.79 | -0.93 |
| 2015 | -1.22 | 1.41 | 1.28 | 2.35 | 2.17 | 1.41 | 1.28 |
| 2016 | 0.17 | 2.00 | 1.84 | 1.78 | 1.61 | 2.00 | 1.84 |
| 2017 | -1.01 | 0.33 | 0.18 | -0.25 | -0.42 | 0.33 | 0.18 |
| 2018 | -0.37 | 1.33 | 1.21 | 1.42 | 1.28 | 1.33 | 1.21 |
| 2019 | -0.31 | 0.53 | 0.41 | 1.00 | 0.84 | 0.53 | 0.41 |
| 2020 | -0.12 | -0.79 | -0.90 | -1.00 | -1.11 | -0.79 | -0.90 |
| 2021 | -2.06 | 0.60 | 0.47 | -0.32 | -0.49 | 0.60 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: -31% of the gross P&L (43% of the absolute contributions); top 10 names: -60%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 3.66% against 3.50%).
- Against the market: long side 0.69% a year (Sharpe 0.22), short side 2.82% (Sharpe 0.41; positive = its names lagged the market); long share 20%. Raw: long 8.55%, short -5.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 3.00% | 0.82 | 0.42 |
| mid | 22% | 0.76% | 0.22 | 0.32 |
| high | -7% | -0.26% | -0.12 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.551% | -15.8% | 985 |
| ITMN@2004-01-02 |  | -0.396% | -11.3% | 691 |
| RCPT@2013-05-09 |  | -0.349% | -10.0% | 295 |
| MGNX@2013-10-10 | MGNX | -0.295% | -8.4% | 1700 |
| TNDM@2013-11-14 | TNDM | -0.269% | -7.7% | 861 |
| LBIO@2015-02-26 | IOVA | -0.253% | -7.2% | 904 |
| GERN@2004-01-02 | GERN | 0.251% | 7.2% | 81 |
| AMC@2013-12-18 | AMC | -0.239% | -6.8% | 1449 |
| TGTX@2013-05-30 | TGTX | -0.230% | -6.6% | 1537 |
| MJES@2005-01-26 | PTE | 0.225% | 6.4% | 230 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.02505 | 145.0% | -3.6318% | -10.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.01299 | 230.9% | -3.0004% | -8.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01273 | 170.8% | -2.1738% | -6.2% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.02592 | -62.9% | 1.6307% | 4.7% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | -0.02182 | 53.0% | -1.1570% | -3.3% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.01823 | 62.5% | -1.1401% | -3.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01196 | 95.2% | -1.1391% | -3.3% |  |
| 2014-10-28 | RCPT@2013-05-09 | RCPT | -0.02637 | 41.4% | -1.0909% | -3.1% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.02451 | 42.9% | -1.0510% | -3.0% |  |
| 2020-03-04 | CDLX@2018-02-09 | CDLX | -0.02717 | -36.7% | 0.9975% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -20% of the gross P&L (50% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 3.30% against 2.94%).
- Against the market: long side 0.65% a year (Sharpe 0.21), short side 2.31% (Sharpe 0.30; positive = its names lagged the market); long share 22%. Raw: long 8.51%, short -5.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 2.48% | 0.52 | 0.42 |
| mid | 33% | 0.98% | 0.24 | 0.32 |
| high | -18% | -0.52% | -0.20 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.539% | -18.3% | 985 |
| ITMN@2004-01-02 |  | -0.413% | -14.1% | 691 |
| MGNX@2013-10-10 | MGNX | -0.398% | -13.5% | 1700 |
| RCPT@2013-05-09 |  | -0.367% | -12.5% | 295 |
| MXWL@2004-01-02 | MXWL | 0.346% | 11.8% | 901 |
| MJES@2005-01-26 | PTE | 0.339% | 11.5% | 230 |
| AMC@2013-12-18 | AMC | -0.327% | -11.1% | 1449 |
| GERN@2004-01-02 | GERN | 0.322% | 11.0% | 81 |
| AAOI@2013-09-26 | AAOI | -0.269% | -9.1% | 1511 |
| DPII@2004-01-02 | INFI | 0.254% | 8.6% | 920 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.02070 | 230.9% | -4.7812% | -16.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.02771 | 145.0% | -4.0165% | -13.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01874 | 170.8% | -3.1998% | -10.9% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.03350 | -62.9% | 2.1080% | 7.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.02073 | 92.4% | -1.9158% | -6.5% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.02292 | -69.2% | 1.5854% | 5.4% |  |
| 2012-04-27 | MXWL@2004-01-02 | MXWL | -0.03904 | -39.2% | 1.5318% | 5.2% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | -0.02811 | 53.0% | -1.4907% | -5.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01495 | 95.2% | -1.4234% | -4.8% |  |
| 2016-03-10 | FBST@2004-01-02 | EFOI | -0.03453 | -40.9% | 1.4128% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.70 | -0.58 | -0.76 |

## Trials

Trials in this window, every evaluation counted: **50,892**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
