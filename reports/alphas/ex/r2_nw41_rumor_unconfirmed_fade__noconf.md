# r2_nw41_rumor_unconfirmed_fade__noconf

Control: as main with no confirmation exit (does the exit matter?).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.63 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.88 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -84% / 29% / -83% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0088 / -2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.60% / 2.27% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.70 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.28 | 0.38 |
| residual Sharpe after momentum and reversal | 0.63 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.86 |
| rank IC x 100 | -0.05 | -0.03 |
| IC t-stat | -0.29 | -0.20 |
| P&L t-stat, gross, unsmoothed | 0.90 | 1.23 |
| Sharpe, gross, best-net half-life | 0.67 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.45 |
| best-net half-life | 20 | 10 |
| style R² | 0.14 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.70 | **0.63** | 0.00 | 0.07 | 0.01 |
| unsmoothed (h0) | 0.28 | 0.18 | 0.00 | 0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.22 | 0.01 | 0.03 | -0.09 | -0.14 | 0.02 | -0.11 | 0.05 | -0.10 | 0.04 | 0.08 | 0.07 | 0.01 | 0.01 | 0.14 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.28 | -1.26% | 2.05% | 16.3% |
| 2 | -0.03 | 0.42 | -0.12% | 1.33% | 10.6% |
| 5 | 0.18 | 0.59 | 0.58% | 1.03% | 8.2% |
| 10 | 0.33 | 0.70 | 0.91% | 0.79% | 6.3% |
| 20 | 0.34 | 0.67 | 0.86% | 0.58% | 4.6% |
| 40 | 0.18 | 0.47 | 0.43% | 0.44% | 3.5% |
| 60 | 0.04 | 0.32 | 0.09% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.05 | -0.04 | -0.07 | -0.05 | -0.03 | -0.06 | -0.09 | -0.06 | -0.09 | -0.13 | -0.13 | -0.13 | -0.06 | -0.11 | -0.09 | -0.07 | -0.07 | -0.09 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.65 | 1.88 | 1.53 | 1.80 | 1.16 | 1.56 | 1.24 |
| 2013 | -0.43 | 0.08 | -0.29 | 0.12 | -0.54 | -0.40 | -0.72 |
| 2014 | 0.17 | 1.63 | 1.18 | 2.37 | 1.55 | 1.35 | 0.97 |
| 2015 | 0.05 | 1.31 | 0.79 | -0.61 | -1.44 | 1.62 | 1.19 |
| 2016 | -0.55 | 1.02 | 0.58 | 0.55 | -0.25 | 1.23 | 0.88 |
| 2017 | 0.65 | 2.00 | 1.50 | 0.63 | -0.18 | 2.14 | 1.71 |
| 2018 | 0.31 | -0.18 | -0.65 | -0.64 | -1.48 | 0.04 | -0.35 |
| 2019 | 0.36 | 1.36 | 0.92 | 1.12 | 0.34 | 1.35 | 0.97 |
| 2020 | 0.28 | -0.16 | -0.49 | 0.08 | -0.43 | -0.43 | -0.71 |
| 2021 | -0.72 | -0.30 | -0.53 | -0.96 | -1.32 | -0.23 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.70

- Top 1% of name-days: -84% of the gross P&L (29% of the absolute contributions); top 10 names: -83%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.29% against 1.95%).
- Against the market: long side -0.67% a year (Sharpe -0.38), short side 2.60% (Sharpe 0.84; positive = its names lagged the market); long share -34%. Raw: long 7.20%, short -5.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -44% | -0.85% | -0.72 | 0.18 |
| mid | 68% | 1.33% | 0.79 | 0.26 |
| high | 75% | 1.47% | 0.61 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.447% | -22.9% | 2517 |
| GME@2004-01-02 | GME | -0.305% | -15.6% | 2285 |
| AAPL@2004-01-02 | AAPL | -0.207% | -10.6% | 2517 |
| FB@2012-05-18 | FB | -0.171% | -8.8% | 2162 |
| LEAP@2005-06-29 |  | -0.142% | -7.3% | 564 |
| NFLX@2004-01-02 | NFLX | -0.133% | -6.8% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.119% | -6.1% | 2517 |
| RIMM@2004-01-02 | BB | 0.117% | 6.0% | 2307 |
| TLRY@2018-07-19 | TLRY | -0.106% | -5.5% | 588 |
| AMC@2013-12-18 | AMC | -0.100% | -5.1% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01078 | 112.4% | -1.2112% | -6.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01085 | 103.9% | -1.1274% | -5.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00806 | 134.8% | -1.0865% | -5.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00745 | 95.2% | -0.7095% | -3.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00731 | 92.7% | -0.6776% | -3.5% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00980 | 64.9% | -0.6359% | -3.3% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01173 | 52.7% | -0.6182% | -3.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00902 | 67.9% | -0.6125% | -3.1% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01397 | -41.2% | 0.5754% | 3.0% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00983 | -57.2% | 0.5621% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -333% of the gross P&L (39% of the absolute contributions); top 10 names: -153%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.76% against 1.04%).
- Against the market: long side -0.57% a year (Sharpe -0.31), short side 1.61% (Sharpe 0.39; positive = its names lagged the market); long share -55%. Raw: long 7.35%, short -6.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -78% | -0.82% | -0.54 | 0.19 |
| mid | 85% | 0.88% | 0.44 | 0.26 |
| high | 94% | 0.98% | 0.31 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.613% | -58.8% | 2284 |
| TSLA@2010-06-29 | TSLA | -0.378% | -36.2% | 2516 |
| LEAP@2005-06-29 |  | -0.212% | -20.3% | 564 |
| PLUG@2004-01-02 | PLUG | -0.207% | -19.9% | 441 |
| SNAP@2017-03-02 | SNAP | -0.201% | -19.3% | 966 |
| AAPL@2004-01-02 | AAPL | -0.198% | -19.0% | 2516 |
| AMC@2013-12-18 | AMC | -0.196% | -18.8% | 1490 |
| HOME@2016-08-04 |  | 0.152% | 14.6% | 669 |
| SOLR@2008-07-24 |  | 0.137% | 13.2% | 506 |
| TDSC@2004-01-02 | DDD | 0.121% | 11.6% | 2433 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01509 | 134.8% | -2.0344% | -19.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01704 | 112.4% | -1.9154% | -18.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01704 | 92.7% | -1.5793% | -15.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01252 | 103.9% | -1.3008% | -12.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01740 | 73.9% | -1.2849% | -12.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01133 | 95.2% | -1.0788% | -10.4% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01961 | 51.1% | -1.0018% | -9.6% |  |
| 2021-04-28 | SPOT@2018-04-03 | SPOT | -0.06892 | -12.3% | 0.8489% | 8.1% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.01398 | -57.2% | 0.7994% | 7.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01175 | 67.9% | -0.7976% | -7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.40 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **79,445**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
