# r2_fc33_accruals_at_filing__eneg_h5

Doubt test: __eneg (eps_sue < 0) held 5 sessions; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.24** |
| Sharpe, gross, unsmoothed | 1.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.27 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 14% / 8% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 2.26 |
| IC t-stat (Newey-West, 10 lags) | 3.11 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0145 / 3.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.39% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.24 | 1.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.24 | 1.25 |
| residual Sharpe after momentum and reversal | 1.23 | 1.24 |
| Sharpe, gross, returns clipped at ±30% | 1.27 | 1.27 |
| rank IC x 100 | 0.30 | 0.28 |
| IC t-stat | 3.11 | 3.10 |
| P&L t-stat, gross, unsmoothed | 3.93 | 3.97 |
| Sharpe, gross, best-net half-life | 0.50 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.24 | **1.23** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.24 | 1.23 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | -0.09 | 0.02 | -0.00 | -0.01 | -0.07 | 0.01 | -0.14 | -0.03 | 0.07 | 0.09 | 0.05 | 0.05 | -0.10 | 0.04 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 1.24 | 0.23% | 2.33% | 18.5% |
| 2 | -0.04 | 0.79 | -0.07% | 1.44% | 11.5% |
| 5 | -0.22 | 0.49 | -0.42% | 1.28% | 10.2% |
| 10 | -0.02 | 0.62 | -0.04% | 1.25% | 9.9% |
| 20 | -0.04 | 0.53 | -0.09% | 1.11% | 8.8% |
| 40 | 0.18 | 0.49 | 0.38% | 0.42% | 3.3% |
| 60 | 0.20 | 0.50 | 0.44% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.14 | -0.03 | 0.01 | -0.07 | -0.03 | 0.02 | 0.06 | -0.03 | -0.03 | 0.07 | -0.01 | 0.02 | 0.05 | 0.08 | 0.17 | 0.12 | 0.08 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.09 | -0.87 | 0.09 | -0.87 | 1.42 | 1.16 |
| 2013 | 0.34 | 2.32 | 0.52 | 2.32 | 0.52 | 1.36 | 0.96 |
| 2014 | 0.38 | 0.96 | -0.87 | 0.96 | -0.87 | -1.15 | -1.42 |
| 2015 | 0.91 | 1.83 | 0.58 | 1.83 | 0.58 | 1.10 | 0.74 |
| 2016 | 0.71 | 2.79 | 1.70 | 2.79 | 1.70 | 0.36 | -0.01 |
| 2017 | 0.68 | 3.19 | 1.96 | 3.19 | 1.96 | 0.55 | 0.25 |
| 2018 | 0.04 | 0.54 | -0.47 | 0.54 | -0.47 | 1.47 | 1.12 |
| 2019 | -0.42 | -1.05 | -2.14 | -1.05 | -2.14 | 2.79 | 2.50 |
| 2020 | 0.05 | 1.38 | 0.25 | 1.38 | 0.25 | -3.02 | -3.33 |
| 2021 | 0.20 | 1.26 | 0.55 | 1.26 | 0.55 | 0.93 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.24

- Top 1% of name-days: 31% of the gross P&L (14% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 2.61% against 2.62%).
- Against the market: long side 1.66% a year (Sharpe 0.85), short side 0.96% (Sharpe 0.50; positive = its names lagged the market); long share 63%. Raw: long 2.82%, short -0.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.42% | 1.07 | 0.08 |
| mid | 26% | 0.69% | 0.49 | 0.08 |
| high | 20% | 0.52% | 0.43 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGIO@2013-07-24 | AGIO | 0.129% | 4.9% | 80 |
| OXY@2004-01-02 | OXY | 0.126% | 4.8% | 89 |
| CCXI@2012-02-08 | CCXI | -0.100% | -3.8% | 25 |
| FSLR@2006-11-17 | FSLR | -0.097% | -3.7% | 93 |
| AMTX@2014-06-06 | AMTX | -0.096% | -3.7% | 5 |
| MPET@2004-01-02 | TELL | 0.094% | 3.6% | 24 |
| APA@2004-01-02 | APA | -0.091% | -3.5% | 113 |
| LTRPA@2014-08-28 | LTRPA | 0.085% | 3.2% | 30 |
| PI@2016-07-21 | PI | 0.082% | 3.1% | 29 |
| NVAX@2004-01-02 | NVAX | 0.079% | 3.0% | 57 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.01654 | -61.9% | -1.0250% | -3.9% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.01963 | -50.5% | 0.9910% | 3.8% |  |
| 2021-05-18 | AMTX@2014-06-06 | AMTX | -0.04537 | 20.9% | -0.9502% | -3.6% |  |
| 2014-10-28 | MXWL@2004-01-02 | MXWL | 0.06256 | 13.2% | 0.8235% | 3.1% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.01164 | -53.9% | -0.6270% | -2.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00553 | 112.2% | 0.6200% | 2.4% |  |
| 2020-03-09 | EXTN@2015-11-04 | EXTN | 0.02199 | -23.9% | -0.5247% | -2.0% |  |
| 2013-04-30 | OIS@2004-01-02 | OIS | 0.03132 | 16.7% | 0.5246% | 2.0% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00729 | -69.6% | -0.5075% | -1.9% |  |
| 2019-08-19 | PCG@2004-01-02 | PCG | 0.01981 | -25.3% | -0.5007% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.19 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **81,685**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
