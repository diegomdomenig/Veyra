# r2_nw41_rumor_unconfirmed_fade__ksafe

As main, rumour articles edited after the cut-off of k+1 dropped (known_safe robustness).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.57 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.82 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -102% / 31% / -70% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0066 / -1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.57% / 2.12% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.63 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.27 | 0.33 |
| residual Sharpe after momentum and reversal | 0.57 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.80 |
| rank IC x 100 | -0.05 | -0.03 |
| IC t-stat | -0.28 | -0.22 |
| P&L t-stat, gross, unsmoothed | 0.84 | 1.06 |
| Sharpe, gross, best-net half-life | 0.59 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.39 |
| best-net half-life | 20 | 10 |
| style R² | 0.11 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.62 | **0.57** | -0.01 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.27 | 0.18 | 0.00 | 0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.16 | -0.04 | 0.05 | -0.09 | -0.16 | -0.00 | -0.09 | 0.04 | -0.06 | 0.05 | 0.08 | 0.09 | 0.01 | -0.01 | 0.11 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.27 | -1.33% | 2.14% | 17.0% |
| 2 | -0.06 | 0.38 | -0.22% | 1.37% | 10.9% |
| 5 | 0.13 | 0.52 | 0.44% | 1.05% | 8.4% |
| 10 | 0.26 | 0.62 | 0.77% | 0.80% | 6.3% |
| 20 | 0.27 | 0.59 | 0.71% | 0.59% | 4.7% |
| 40 | 0.11 | 0.40 | 0.27% | 0.45% | 3.6% |
| 60 | -0.02 | 0.25 | -0.05% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.04 | -0.07 | -0.04 | -0.04 | -0.04 | -0.06 | -0.04 | -0.07 | -0.11 | -0.12 | -0.14 | -0.07 | -0.08 | -0.10 | -0.07 | -0.09 | -0.12 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.69 | 1.86 | 1.52 | 1.93 | 1.31 | 1.49 | 1.18 |
| 2013 | -0.50 | -0.19 | -0.54 | 0.02 | -0.60 | -0.64 | -0.94 |
| 2014 | 0.10 | 1.76 | 1.33 | 2.12 | 1.33 | 1.55 | 1.19 |
| 2015 | 0.14 | 1.50 | 1.01 | -0.07 | -0.86 | 1.74 | 1.32 |
| 2016 | -0.56 | 0.99 | 0.56 | 0.16 | -0.61 | 1.22 | 0.88 |
| 2017 | 0.73 | 1.84 | 1.36 | 0.86 | 0.07 | 1.90 | 1.50 |
| 2018 | 0.40 | -0.46 | -0.92 | -0.94 | -1.78 | -0.25 | -0.64 |
| 2019 | 0.45 | 1.38 | 0.96 | 1.51 | 0.75 | 1.30 | 0.93 |
| 2020 | 0.23 | -0.22 | -0.55 | -0.10 | -0.61 | -0.47 | -0.76 |
| 2021 | -0.83 | -0.50 | -0.71 | -1.05 | -1.41 | -0.39 | -0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.62

- Top 1% of name-days: -102% of the gross P&L (31% of the absolute contributions); top 10 names: -70%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.21% against 1.82%).
- Against the market: long side -0.62% a year (Sharpe -0.35), short side 2.44% (Sharpe 0.74; positive = its names lagged the market); long share -34%. Raw: long 7.24%, short -5.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -48% | -0.87% | -0.69 | 0.18 |
| mid | 73% | 1.32% | 0.77 | 0.27 |
| high | 75% | 1.36% | 0.54 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.481% | -26.5% | 2517 |
| GME@2004-01-02 | GME | -0.344% | -19.0% | 2285 |
| AAPL@2004-01-02 | AAPL | -0.210% | -11.6% | 2517 |
| FB@2012-05-18 | FB | -0.182% | -10.0% | 2162 |
| LEAP@2005-06-29 |  | -0.170% | -9.3% | 564 |
| NFLX@2004-01-02 | NFLX | -0.149% | -8.2% | 2517 |
| RIMM@2004-01-02 | BB | 0.137% | 7.6% | 2307 |
| SOLR@2008-07-24 |  | 0.122% | 6.7% | 506 |
| TLRY@2018-07-19 | TLRY | -0.114% | -6.3% | 588 |
| TDSC@2004-01-02 | DDD | 0.111% | 6.1% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01299 | 112.4% | -1.4603% | -8.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01220 | 103.9% | -1.2680% | -7.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00869 | 134.8% | -1.1713% | -6.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00791 | 95.2% | -0.7528% | -4.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00790 | 92.7% | -0.7324% | -4.0% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01381 | 52.7% | -0.7278% | -4.0% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.01390 | -49.1% | 0.6833% | 3.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01053 | 64.9% | -0.6828% | -3.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00966 | 67.9% | -0.6560% | -3.6% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01573 | -41.2% | 0.6480% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -327% of the gross P&L (40% of the absolute contributions); top 10 names: -154%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.86% against 1.06%).
- Against the market: long side -0.39% a year (Sharpe -0.21), short side 1.44% (Sharpe 0.33; positive = its names lagged the market); long share -37%. Raw: long 7.46%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -78% | -0.82% | -0.51 | 0.19 |
| mid | 87% | 0.92% | 0.45 | 0.26 |
| high | 91% | 0.96% | 0.28 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.648% | -61.2% | 2283 |
| TSLA@2010-06-29 | TSLA | -0.409% | -38.6% | 2515 |
| LEAP@2005-06-29 |  | -0.260% | -24.6% | 564 |
| PLUG@2004-01-02 | PLUG | -0.247% | -23.3% | 440 |
| AAPL@2004-01-02 | AAPL | -0.213% | -20.1% | 2515 |
| AMC@2013-12-18 | AMC | -0.189% | -17.8% | 1489 |
| SOLR@2008-07-24 |  | 0.165% | 15.6% | 506 |
| HOME@2016-08-04 |  | 0.162% | 15.3% | 668 |
| TDSC@2004-01-02 | DDD | 0.135% | 12.7% | 2432 |
| SNAP@2017-03-02 | SNAP | -0.124% | -11.7% | 965 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.02095 | 112.4% | -2.3547% | -22.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01588 | 134.8% | -2.1416% | -20.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01827 | 92.7% | -1.6938% | -16.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02115 | 73.9% | -1.5622% | -14.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01355 | 103.9% | -1.4086% | -13.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01170 | 95.2% | -1.1140% | -10.5% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.02123 | 51.1% | -1.0846% | -10.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00958 | -92.8% | 0.8882% | 8.4% | yes |
| 2021-01-12 | PLUG@2004-01-02 | PLUG | -0.03853 | 22.3% | -0.8604% | -8.1% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.01502 | -57.2% | 0.8587% | 8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.39 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **79,529**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
