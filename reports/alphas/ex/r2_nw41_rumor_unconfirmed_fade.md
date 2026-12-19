# r2_nw41_rumor_unconfirmed_fade

Fade unconfirmed takeover rumours: a NARROW rumors-channel article in the close-to-close window of session k with CAR(k-1, k) >= +2%; -zr (CAR over sigma63 sqrt 2, cap 6) on rows k+1 .. k+15, ended from the row a confirming m&a article (W_DEAL word, not rumour-tagged, known_safe) is known; against every other name at 0 (variant a).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.57 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.83 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -98% / 31% / -70% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0070 / -1.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.60% / 2.15% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.63 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.28 | 0.35 |
| residual Sharpe after momentum and reversal | 0.57 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.81 |
| rank IC x 100 | -0.05 | -0.03 |
| IC t-stat | -0.28 | -0.22 |
| P&L t-stat, gross, unsmoothed | 0.89 | 1.12 |
| Sharpe, gross, best-net half-life | 0.59 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.39 |
| best-net half-life | 20 | 10 |
| style R² | 0.11 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.63 | **0.57** | -0.00 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.28 | 0.20 | 0.00 | 0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.16 | -0.04 | 0.05 | -0.09 | -0.16 | -0.00 | -0.09 | 0.04 | -0.06 | 0.05 | 0.07 | 0.09 | 0.01 | -0.01 | 0.11 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.28 | -1.26% | 2.14% | 17.0% |
| 2 | -0.05 | 0.39 | -0.17% | 1.37% | 10.9% |
| 5 | 0.14 | 0.53 | 0.47% | 1.05% | 8.4% |
| 10 | 0.27 | 0.63 | 0.78% | 0.80% | 6.3% |
| 20 | 0.27 | 0.59 | 0.71% | 0.59% | 4.7% |
| 40 | 0.12 | 0.40 | 0.29% | 0.45% | 3.6% |
| 60 | -0.01 | 0.26 | -0.02% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.04 | -0.07 | -0.04 | -0.04 | -0.04 | -0.06 | -0.05 | -0.07 | -0.11 | -0.12 | -0.14 | -0.08 | -0.09 | -0.10 | -0.08 | -0.09 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.69 | 1.89 | 1.54 | 1.98 | 1.36 | 1.49 | 1.18 |
| 2013 | -0.51 | -0.19 | -0.54 | -0.05 | -0.67 | -0.64 | -0.94 |
| 2014 | 0.10 | 1.76 | 1.33 | 2.12 | 1.33 | 1.55 | 1.19 |
| 2015 | 0.14 | 1.50 | 1.01 | -0.07 | -0.86 | 1.74 | 1.32 |
| 2016 | -0.56 | 1.01 | 0.59 | 0.19 | -0.59 | 1.24 | 0.89 |
| 2017 | 0.73 | 1.77 | 1.29 | 0.79 | -0.00 | 1.85 | 1.44 |
| 2018 | 0.40 | -0.32 | -0.77 | -0.78 | -1.62 | -0.10 | -0.48 |
| 2019 | 0.46 | 1.38 | 0.95 | 1.51 | 0.75 | 1.30 | 0.93 |
| 2020 | 0.23 | -0.20 | -0.53 | 0.03 | -0.48 | -0.46 | -0.75 |
| 2021 | -0.83 | -0.54 | -0.76 | -1.07 | -1.43 | -0.44 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.63

- Top 1% of name-days: -98% of the gross P&L (31% of the absolute contributions); top 10 names: -70%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 2.23% against 1.83%).
- Against the market: long side -0.64% a year (Sharpe -0.36), short side 2.48% (Sharpe 0.75; positive = its names lagged the market); long share -35%. Raw: long 7.22%, short -5.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -46% | -0.83% | -0.67 | 0.18 |
| mid | 71% | 1.30% | 0.76 | 0.27 |
| high | 74% | 1.36% | 0.54 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.481% | -26.3% | 2517 |
| GME@2004-01-02 | GME | -0.343% | -18.8% | 2285 |
| AAPL@2004-01-02 | AAPL | -0.210% | -11.5% | 2517 |
| FB@2012-05-18 | FB | -0.182% | -9.9% | 2162 |
| LEAP@2005-06-29 |  | -0.170% | -9.3% | 564 |
| NFLX@2004-01-02 | NFLX | -0.149% | -8.1% | 2517 |
| RIMM@2004-01-02 | BB | 0.138% | 7.5% | 2307 |
| SOLR@2008-07-24 |  | 0.122% | 6.7% | 506 |
| TLRY@2018-07-19 | TLRY | -0.114% | -6.2% | 588 |
| TDSC@2004-01-02 | DDD | 0.111% | 6.1% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01299 | 112.4% | -1.4603% | -8.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01212 | 103.9% | -1.2601% | -6.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00868 | 134.8% | -1.1703% | -6.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00791 | 95.2% | -0.7528% | -4.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00790 | 92.7% | -0.7321% | -4.0% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01378 | 52.7% | -0.7263% | -4.0% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.01390 | -49.1% | 0.6832% | 3.7% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01051 | 64.9% | -0.6819% | -3.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00965 | 67.9% | -0.6550% | -3.6% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01569 | -41.2% | 0.6464% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -302% of the gross P&L (40% of the absolute contributions); top 10 names: -145%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.93% against 1.13%).
- Against the market: long side -0.39% a year (Sharpe -0.21), short side 1.51% (Sharpe 0.35; positive = its names lagged the market); long share -34%. Raw: long 7.46%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -68% | -0.77% | -0.48 | 0.19 |
| mid | 79% | 0.89% | 0.43 | 0.26 |
| high | 89% | 1.01% | 0.30 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.649% | -57.6% | 2283 |
| TSLA@2010-06-29 | TSLA | -0.410% | -36.4% | 2515 |
| LEAP@2005-06-29 |  | -0.261% | -23.1% | 564 |
| PLUG@2004-01-02 | PLUG | -0.247% | -21.9% | 440 |
| AAPL@2004-01-02 | AAPL | -0.213% | -18.9% | 2515 |
| AMC@2013-12-18 | AMC | -0.190% | -16.8% | 1489 |
| SOLR@2008-07-24 |  | 0.165% | 14.7% | 506 |
| HOME@2016-08-04 |  | 0.162% | 14.4% | 668 |
| TDSC@2004-01-02 | DDD | 0.135% | 12.0% | 2432 |
| SNAP@2017-03-02 | SNAP | -0.122% | -10.8% | 965 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.02095 | 112.4% | -2.3547% | -20.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01588 | 134.8% | -2.1416% | -19.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01827 | 92.7% | -1.6938% | -15.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02115 | 73.9% | -1.5622% | -13.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01355 | 103.9% | -1.4086% | -12.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01170 | 95.2% | -1.1140% | -9.9% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.02123 | 51.1% | -1.0846% | -9.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00958 | -92.8% | 0.8882% | 7.9% | yes |
| 2021-01-12 | PLUG@2004-01-02 | PLUG | -0.03853 | 22.3% | -0.8604% | -7.6% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.01502 | -57.2% | 0.8587% | 7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.39 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **78,885**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
