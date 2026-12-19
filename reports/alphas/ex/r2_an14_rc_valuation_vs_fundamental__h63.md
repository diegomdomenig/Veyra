# r2_an14_rc_valuation_vs_fundamental__h63

As main, DECAY over 63 sessions.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -67% / 20% / 61% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.79 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 2.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.72% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.33 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.33 |
| residual Sharpe after momentum and reversal | 0.16 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.37 |
| rank IC x 100 | 0.17 | 0.26 |
| IC t-stat | 2.79 | 3.77 |
| P&L t-stat, gross, unsmoothed | 1.13 | 1.03 |
| Sharpe, gross, best-net half-life | 0.41 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.16** | 0.45 | 0.02 | 0.58 |
| unsmoothed (h0) | 0.35 | 0.28 | 0.37 | -0.08 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.15 | 0.11 | 0.06 | -0.05 | -0.03 | 0.71 | -0.04 | 0.28 | 0.18 | -0.31 | -0.28 | -0.24 | -0.20 | 0.23 | 0.57 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.35 | -0.33% | 1.37% | 10.9% |
| 2 | -0.08 | 0.27 | -0.29% | 0.99% | 7.9% |
| 5 | -0.07 | 0.25 | -0.25% | 0.82% | 6.5% |
| 10 | -0.07 | 0.22 | -0.22% | 0.68% | 5.4% |
| 20 | -0.04 | 0.23 | -0.12% | 0.55% | 4.4% |
| 40 | 0.07 | 0.31 | 0.18% | 0.44% | 3.5% |
| 60 | 0.17 | 0.41 | 0.46% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.20 | 0.20 | 0.20 | 0.20 | 0.18 | 0.20 | 0.17 | 0.18 | 0.18 | 0.19 | 0.17 | 0.17 | 0.17 | 0.16 | 0.16 | 0.17 | 0.17 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.75 | 0.46 | 1.05 | 0.39 | 0.75 | 0.46 |
| 2013 | 0.37 | 1.01 | 0.70 | 1.53 | 0.85 | 1.01 | 0.70 |
| 2014 | 0.24 | 0.88 | 0.51 | 1.39 | 0.69 | 0.88 | 0.51 |
| 2015 | 0.33 | 0.68 | 0.41 | 1.01 | 0.41 | 0.68 | 0.41 |
| 2016 | -0.29 | -1.40 | -1.67 | -1.46 | -1.97 | -1.40 | -1.67 |
| 2017 | -0.06 | 0.93 | 0.68 | 0.83 | 0.53 | 0.93 | 0.68 |
| 2018 | 0.10 | -0.81 | -1.04 | 0.06 | -0.33 | -0.81 | -1.04 |
| 2019 | 0.19 | -0.11 | -0.32 | 0.13 | -0.32 | -0.11 | -0.32 |
| 2020 | 0.32 | 0.96 | 0.79 | -0.20 | -0.58 | 0.96 | 0.79 |
| 2021 | 0.41 | 1.54 | 1.30 | 0.32 | -0.18 | 1.54 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -67% of the gross P&L (20% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.06% against 1.09%).
- Against the market: long side 0.38% a year (Sharpe 0.22), short side 0.72% (Sharpe 0.37; positive = its names lagged the market); long share 35%. Raw: long 8.24%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.05% | -0.05 | 0.16 |
| mid | 30% | 0.33% | 0.27 | 0.30 |
| high | 74% | 0.81% | 0.42 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.130% | 11.9% | 1279 |
| NFLX@2004-01-02 | NFLX | 0.118% | 10.8% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.118% | 10.7% | 464 |
| ADNT@2016-10-31 | ADNT | 0.108% | 9.8% | 994 |
| ARWR@2004-09-03 | ARWR | 0.100% | 9.1% | 1247 |
| AMD@2004-01-02 | AMD | 0.090% | 8.3% | 1532 |
| FB@2012-05-18 | FB | 0.084% | 7.6% | 2162 |
| AAPL@2004-01-02 | AAPL | -0.080% | -7.3% | 2438 |
| ESPR@2013-06-26 | ESPR | 0.072% | 6.6% | 1750 |
| PI@2016-07-21 | PI | -0.072% | -6.6% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-06-18 | ARWR@2004-09-03 | ARWR | 0.02058 | 24.0% | 0.4945% | 4.5% |  |
| 2018-06-26 | PBYI@2012-10-19 | PBYI | -0.01515 | 24.4% | -0.3691% | -3.4% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.01186 | 28.7% | 0.3403% | 3.1% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00933 | -35.5% | 0.3312% | 3.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00343 | 95.2% | 0.3269% | 3.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00381 | 85.8% | -0.3267% | -3.0% |  |
| 2018-05-08 | PI@2016-07-21 | PI | -0.01144 | 28.1% | -0.3219% | -2.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00405 | 74.6% | -0.3022% | -2.8% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00395 | 74.6% | 0.2949% | 2.7% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00432 | 62.5% | 0.2701% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -6% of the gross P&L (16% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.30% against 1.29%).
- Against the market: long side 0.53% a year (Sharpe 0.21), short side 0.77% (Sharpe 0.27; positive = its names lagged the market); long share 41%. Raw: long 8.39%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.21% | 0.15 | 0.13 |
| mid | 40% | 0.52% | 0.28 | 0.29 |
| high | 44% | 0.57% | 0.21 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.472% | 36.6% | 850 |
| MNK@2013-07-01 | MNK | 0.294% | 22.8% | 260 |
| NLNK@2011-11-11 | NLNK | -0.237% | -18.4% | 79 |
| APA@2004-01-02 | APA | -0.178% | -13.8% | 1064 |
| ZYNE@2015-08-05 | ZYNE | 0.178% | 13.8% | 63 |
| BLUE@2013-06-19 | BLUE | -0.164% | -12.7% | 594 |
| ARWR@2004-09-03 | ARWR | 0.156% | 12.1% | 252 |
| PRTA@2012-12-21 | PRTA | -0.149% | -11.5% | 126 |
| SEDG@2015-03-26 | SEDG | 0.143% | 11.0% | 563 |
| URBN@2004-01-02 | URBN | -0.116% | -9.0% | 1268 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.07734 | -35.5% | 2.7458% | 21.3% |  |
| 2017-12-13 | FNSR@2004-01-02 | FNSR | -0.08838 | 22.8% | -2.0148% | -15.6% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.07682 | 20.8% | 1.5969% | 12.4% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.02031 | 52.5% | 1.0665% | 8.3% |  |
| 2017-08-03 | CENX@2004-01-02 | CENX | 0.05066 | -20.4% | -1.0320% | -8.0% |  |
| 2018-05-08 | VRX@2004-01-02 | VRX | 0.09297 | 8.9% | 0.8243% | 6.4% |  |
| 2018-05-10 | PBYI@2012-10-19 | PBYI | -0.03925 | -20.7% | 0.8114% | 6.3% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.03744 | 21.2% | -0.7942% | -6.2% |  |
| 2017-12-18 | VRX@2004-01-02 | VRX | 0.10374 | 7.6% | 0.7842% | 6.1% |  |
| 2017-12-11 | FNSR@2004-01-02 | FNSR | -0.09076 | 8.4% | -0.7651% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.10 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **89,273**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
