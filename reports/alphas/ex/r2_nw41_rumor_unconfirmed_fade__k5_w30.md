# r2_nw41_rumor_unconfirmed_fade__k5_w30

Post-hoc: as main, starting at row k+5, 30 rows.

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -175% / 33% / -74% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.26 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0063 / -1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.46% / 1.75% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.55 |
| residual Sharpe after momentum and reversal | 0.52 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.78 |
| rank IC x 100 | -0.04 | -0.00 |
| IC t-stat | -0.26 | -0.03 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.71 |
| Sharpe, gross, best-net half-life | 0.50 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.30 |
| best-net half-life | 10 | 10 |
| style R² | 0.08 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.52** | -0.02 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.53 | 0.52 | -0.02 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.13 | -0.04 | 0.02 | -0.04 | -0.17 | -0.04 | -0.08 | 0.03 | -0.03 | 0.06 | 0.06 | 0.08 | 0.01 | -0.01 | 0.08 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.53 | 0.03% | 1.28% | 10.1% |
| 2 | 0.08 | 0.47 | 0.21% | 0.87% | 6.9% |
| 5 | 0.13 | 0.49 | 0.36% | 0.72% | 5.7% |
| 10 | 0.17 | 0.50 | 0.43% | 0.61% | 4.8% |
| 20 | 0.13 | 0.44 | 0.32% | 0.50% | 3.9% |
| 40 | -0.03 | 0.26 | -0.06% | 0.41% | 3.2% |
| 60 | -0.14 | 0.13 | -0.32% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.06 | -0.08 | -0.08 | -0.08 | -0.09 | -0.08 | -0.07 | -0.06 | -0.06 | -0.06 | -0.05 | -0.06 | -0.08 | -0.04 | -0.05 | -0.09 | -0.10 | -0.12 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.86 | 0.26 | -0.16 | 0.26 | -0.16 | -0.01 | -0.27 |
| 2013 | -0.39 | 0.38 | -0.17 | 0.38 | -0.17 | -0.74 | -1.07 |
| 2014 | 0.15 | 2.22 | 1.58 | 2.22 | 1.58 | 1.83 | 1.45 |
| 2015 | 0.04 | 1.81 | 1.09 | 1.81 | 1.09 | 2.55 | 2.11 |
| 2016 | -0.57 | 0.11 | -0.53 | 0.11 | -0.53 | 0.65 | 0.27 |
| 2017 | 0.84 | 0.91 | 0.23 | 0.91 | 0.23 | 1.75 | 1.34 |
| 2018 | 0.65 | 0.25 | -0.37 | 0.25 | -0.37 | 0.53 | 0.12 |
| 2019 | 0.56 | 1.50 | 0.93 | 1.50 | 0.93 | 1.37 | 0.99 |
| 2020 | 0.30 | 0.55 | 0.06 | 0.55 | 0.06 | -0.34 | -0.66 |
| 2021 | -1.17 | -0.86 | -1.21 | -0.86 | -1.21 | -0.66 | -0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: -175% of the gross P&L (33% of the absolute contributions); top 10 names: -74%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.06% against 1.55%).
- Against the market: long side -0.43% a year (Sharpe -0.25), short side 1.99% (Sharpe 0.60; positive = its names lagged the market); long share -27%. Raw: long 7.43%, short -5.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -43% | -0.67% | -0.58 | 0.18 |
| mid | 77% | 1.20% | 0.64 | 0.27 |
| high | 66% | 1.03% | 0.42 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.311% | -20.0% | 2285 |
| TSLA@2010-06-29 | TSLA | -0.241% | -15.5% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.157% | -10.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.154% | -9.9% | 2328 |
| TLRY@2018-07-19 | TLRY | -0.139% | -8.9% | 588 |
| NVAX@2004-01-02 | NVAX | -0.130% | -8.4% | 985 |
| FB@2012-05-18 | FB | -0.129% | -8.3% | 2162 |
| NFLX@2004-01-02 | NFLX | -0.123% | -7.9% | 2517 |
| APT@2004-01-02 | APT | 0.123% | 7.9% | 315 |
| SOLR@2008-07-24 |  | 0.114% | 7.3% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01096 | 199.7% | -2.1896% | -14.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01031 | 134.8% | -1.3908% | -9.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00946 | 112.4% | -1.0629% | -6.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01069 | 92.7% | -0.9906% | -6.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01000 | 95.2% | -0.9525% | -6.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00806 | 103.9% | -0.8372% | -5.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01209 | 64.9% | -0.7841% | -5.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01018 | 67.9% | -0.6907% | -4.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00990 | -60.0% | 0.5937% | 3.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00914 | -62.9% | 0.5750% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.56 | -0.39 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **79,893**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
