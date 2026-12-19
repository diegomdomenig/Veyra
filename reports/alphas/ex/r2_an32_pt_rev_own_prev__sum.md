# r2_an32_pt_rev_own_prev__sum

As main with the sum of dT over the live brokers (not the mean).

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 24% / 50% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 3.14 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0070 / 3.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.89% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.27% / 0.33% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.42 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | 0.53 | 0.40 |
| residual Sharpe after momentum and reversal | 0.49 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.46 |
| rank IC x 100 | 0.24 | 0.26 |
| IC t-stat | 3.14 | 2.91 |
| P&L t-stat, gross, unsmoothed | 1.79 | 1.37 |
| Sharpe, gross, best-net half-life | 0.52 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.31 |
| best-net half-life | 60 | 40 |
| style R² | 0.69 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.49** | 0.74 | -0.16 | 0.38 |
| unsmoothed (h0) | 0.53 | 0.49 | 0.74 | -0.16 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.15 | 0.14 | 0.05 | -0.04 | -0.05 | 0.79 | 0.01 | 0.36 | 0.17 | -0.34 | -0.34 | -0.27 | -0.24 | 0.26 | 0.69 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.53 | 1.08% | 1.61% | 12.7% |
| 2 | 0.18 | 0.43 | 0.99% | 1.10% | 8.8% |
| 5 | 0.21 | 0.42 | 1.12% | 0.89% | 7.1% |
| 10 | 0.23 | 0.41 | 1.25% | 0.74% | 5.8% |
| 20 | 0.31 | 0.47 | 1.62% | 0.59% | 4.7% |
| 40 | 0.38 | 0.52 | 1.90% | 0.48% | 3.8% |
| 60 | 0.38 | 0.52 | 1.89% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.24 | 0.20 | 0.22 | 0.22 | 0.22 | 0.23 | 0.24 | 0.24 | 0.25 | 0.24 | 0.24 | 0.25 | 0.25 | 0.25 | 0.25 | 0.26 | 0.24 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.35 | -0.09 | 0.35 | -0.09 | 0.65 | 0.49 |
| 2013 | 0.45 | 1.32 | 0.85 | 1.32 | 0.85 | 1.32 | 1.13 |
| 2014 | 0.21 | 1.34 | 0.90 | 1.34 | 0.90 | 1.11 | 0.90 |
| 2015 | 0.42 | 1.34 | 1.02 | 1.34 | 1.02 | 1.00 | 0.88 |
| 2016 | -0.03 | -0.28 | -0.60 | -0.28 | -0.60 | -0.82 | -0.97 |
| 2017 | -0.07 | 0.61 | 0.32 | 0.61 | 0.32 | 1.27 | 1.12 |
| 2018 | 0.32 | 0.73 | 0.36 | 0.73 | 0.36 | 0.76 | 0.62 |
| 2019 | 0.06 | -0.39 | -0.76 | -0.39 | -0.76 | -0.97 | -1.10 |
| 2020 | 0.27 | 0.12 | -0.14 | 0.12 | -0.14 | 0.54 | 0.44 |
| 2021 | 0.50 | 0.79 | 0.39 | 0.79 | 0.39 | 1.13 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 10% of the gross P&L (24% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 2.72% against 2.93%).
- Against the market: long side 2.62% a year (Sharpe 0.64), short side 0.33% (Sharpe 0.08; positive = its names lagged the market); long share 89%. Raw: long 10.49%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.22% | -0.10 | 0.12 |
| mid | 18% | 0.52% | 0.19 | 0.27 |
| high | 90% | 2.64% | 0.59 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.404% | 13.8% | 252 |
| ALNY@2004-05-28 | ALNY | 0.378% | 12.9% | 1286 |
| ZYNE@2015-08-05 | ZYNE | -0.374% | -12.7% | 126 |
| ATW@2004-01-02 | ATW | -0.299% | -10.2% | 471 |
| SM@2004-01-02 | SM | 0.297% | 10.1% | 907 |
| CLVS@2011-11-16 | CLVS | 0.221% | 7.5% | 349 |
| SHOP@2015-05-21 | SHOP | 0.219% | 7.4% | 916 |
| WLL@2004-01-02 | WLL | 0.213% | 7.3% | 903 |
| GPRO@2014-06-26 | GPRO | 0.210% | 7.2% | 420 |
| NVDA@2004-01-02 | NVDA | 0.209% | 7.1% | 1690 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.09067 | -35.5% | 3.2191% | 11.0% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.05636 | 51.7% | 2.9142% | 9.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.03056 | 73.9% | 2.2566% | 7.7% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.04092 | 52.5% | -2.1484% | -7.3% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.09701 | 21.2% | -2.0578% | -7.0% |  |
| 2017-10-02 | ZGNX@2010-11-23 | ZGNX | 0.16719 | 11.0% | 1.8364% | 6.3% |  |
| 2017-09-01 | ESPR@2013-06-26 | ESPR | 0.25952 | 6.8% | 1.7592% | 6.0% |  |
| 2017-09-27 | AXON@2015-06-11 | AXON | -0.15835 | 10.4% | -1.6511% | -5.6% |  |
| 2017-08-24 | ZYNE@2015-08-05 | ZYNE | -0.20234 | 7.5% | -1.5185% | -5.2% |  |
| 2017-10-03 | ZYNE@2015-08-05 | ZYNE | -0.12052 | 12.5% | -1.5117% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.28 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **90,946**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
