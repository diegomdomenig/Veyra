# r2_an32_pt_rev_own_prev__vol

As main with each dT divided by sigma[k] * sqrt(sessions since the broker's previous target; 63 if unknown, clipped 5 .. 400).

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.44 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 21% / 42% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.70 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0070 / 3.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.44% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.65% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.52 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.52 |
| residual Sharpe after momentum and reversal | 0.44 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.53 |
| rank IC x 100 | 0.31 | 0.40 |
| IC t-stat | 3.70 | 4.04 |
| P&L t-stat, gross, unsmoothed | 1.75 | 1.70 |
| Sharpe, gross, best-net half-life | 0.54 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.44** | 0.74 | -0.00 | 0.75 |
| unsmoothed (h0) | 0.52 | 0.48 | 0.56 | -0.14 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.14 | 0.06 | -0.06 | -0.05 | 0.82 | -0.02 | 0.36 | 0.19 | -0.37 | -0.32 | -0.28 | -0.23 | 0.27 | 0.74 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.52 | 0.56% | 1.58% | 12.6% |
| 2 | 0.05 | 0.36 | 0.23% | 1.09% | 8.7% |
| 5 | 0.06 | 0.33 | 0.27% | 0.88% | 7.0% |
| 10 | 0.14 | 0.37 | 0.56% | 0.72% | 5.7% |
| 20 | 0.25 | 0.46 | 1.01% | 0.57% | 4.5% |
| 40 | 0.36 | 0.54 | 1.39% | 0.45% | 3.6% |
| 60 | 0.37 | 0.54 | 1.44% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.29 | 0.29 | 0.28 | 0.26 | 0.25 | 0.27 | 0.27 | 0.26 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.31 | 0.30 | 0.30 | 0.31 | 0.28 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.52 | 0.30 | 0.42 | -0.20 | 0.52 | 0.30 |
| 2013 | 0.51 | 1.25 | 1.01 | 1.02 | 0.34 | 1.25 | 1.01 |
| 2014 | 0.12 | 0.97 | 0.69 | 0.96 | 0.35 | 0.97 | 0.69 |
| 2015 | 0.44 | 0.79 | 0.63 | 1.16 | 0.77 | 0.79 | 0.63 |
| 2016 | -0.22 | -1.25 | -1.45 | -0.58 | -1.05 | -1.25 | -1.45 |
| 2017 | -0.06 | 2.18 | 1.99 | 0.73 | 0.44 | 2.18 | 1.99 |
| 2018 | 0.47 | 1.06 | 0.89 | 1.23 | 0.79 | 1.06 | 0.89 |
| 2019 | 0.20 | -1.10 | -1.26 | 0.00 | -0.45 | -1.10 | -1.26 |
| 2020 | 0.42 | 0.33 | 0.21 | -0.03 | -0.36 | 0.33 | 0.21 |
| 2021 | 0.95 | 1.65 | 1.48 | 0.91 | 0.43 | 1.65 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: -53% of the gross P&L (21% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 2.18% against 2.09%).
- Against the market: long side 1.65% a year (Sharpe 0.67), short side 0.46% (Sharpe 0.20; positive = its names lagged the market); long share 78%. Raw: long 9.51%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.02 | 0.16 |
| mid | 55% | 1.15% | 0.71 | 0.30 |
| high | 46% | 0.96% | 0.37 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.199% | 9.5% | 2363 |
| SQ@2015-11-19 | SQ | 0.131% | 6.3% | 1279 |
| TDSC@2004-01-02 | DDD | 0.116% | 5.6% | 2434 |
| NVDA@2004-01-02 | NVDA | 0.110% | 5.3% | 2517 |
| INHX@2004-06-04 |  | 0.092% | 4.4% | 40 |
| AMD@2004-01-02 | AMD | 0.088% | 4.2% | 1532 |
| ESV@2004-01-02 |  | 0.081% | 3.9% | 1658 |
| FOSL@2004-01-02 | FOSL | -0.073% | -3.5% | 2053 |
| ESPR@2013-06-26 | ESPR | 0.073% | 3.5% | 1762 |
| RNG@2013-09-27 | RNG | 0.071% | 3.4% | 1272 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00632 | 140.1% | 0.8856% | 4.2% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.02306 | -35.5% | 0.8187% | 3.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00707 | 87.7% | -0.6206% | -3.0% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01232 | 50.0% | -0.6166% | -2.9% |  |
| 2018-01-09 | NKTR@2004-01-02 | NKTR | 0.03162 | 18.5% | 0.5857% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00285 | 171.6% | -0.4894% | -2.3% |  |
| 2018-03-02 | NKTR@2004-01-02 | NKTR | 0.01783 | 21.7% | 0.3864% | 1.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00506 | 71.9% | -0.3643% | -1.7% |  |
| 2017-11-15 | PTBI@2014-12-19 | ABEO | 0.03311 | 10.9% | 0.3618% | 1.7% |  |
| 2015-08-14 | AAVL@2014-07-31 | AAVL | -0.01270 | -27.6% | 0.3507% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: 18% of the gross P&L (21% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 2.21% against 2.39%).
- Against the market: long side 2.04% a year (Sharpe 0.64), short side 0.36% (Sharpe 0.11; positive = its names lagged the market); long share 85%. Raw: long 9.91%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.39% | 0.27 | 0.13 |
| mid | 24% | 0.58% | 0.25 | 0.28 |
| high | 60% | 1.43% | 0.40 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.469% | 19.6% | 252 |
| KITE@2014-06-20 | KITE | -0.372% | -15.5% | 87 |
| ALNY@2004-05-28 | ALNY | 0.324% | 13.6% | 1286 |
| NKTR@2004-01-02 | NKTR | 0.303% | 12.7% | 839 |
| ATW@2004-01-02 | ATW | -0.259% | -10.8% | 471 |
| NCMI@2007-02-08 | NCMI | 0.234% | 9.8% | 404 |
| ESPR@2013-06-26 | ESPR | 0.229% | 9.6% | 649 |
| WPI@2004-01-02 | AGN | 0.205% | 8.6% | 882 |
| ACOR@2006-02-10 | ACOR | -0.164% | -6.9% | 274 |
| AAOI@2013-09-26 | AAOI | -0.145% | -6.0% | 386 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.10560 | -35.5% | 3.7491% | 15.7% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.05506 | 51.7% | 2.8471% | 11.9% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | -0.09789 | 28.0% | -2.7410% | -11.5% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.06789 | -34.1% | -2.3135% | -9.7% |  |
| 2017-09-01 | ESPR@2013-06-26 | ESPR | 0.24797 | 6.8% | 1.6809% | 7.0% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.05983 | -26.1% | 1.5597% | 6.5% |  |
| 2017-10-02 | ZGNX@2010-11-23 | ZGNX | 0.11080 | 11.0% | 1.2171% | 5.1% |  |
| 2017-09-05 | ESPR@2013-06-26 | ESPR | 0.23602 | -5.1% | -1.1987% | -5.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01618 | 73.9% | 1.1949% | 5.0% |  |
| 2017-09-27 | AXON@2015-06-11 | AXON | -0.10781 | 10.4% | -1.1241% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.31 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **91,016**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
