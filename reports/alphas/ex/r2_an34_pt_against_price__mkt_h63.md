# r2_an34_pt_against_price__mkt_h63

As mkt, DECAY over 63 sessions.

Family AN, catalogue idea AN34; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 16% / 51% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.63 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | 1.12% |
| daily turnover | 9.9% |
| cost-model cost a year | 9.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.27% / 0.30% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.88.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.46 |
| residual Sharpe after momentum and reversal | 0.33 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.48 |
| rank IC x 100 | 0.04 | 0.13 |
| IC t-stat | 0.63 | 2.13 |
| P&L t-stat, gross, unsmoothed | 1.27 | 1.51 |
| Sharpe, gross, best-net half-life | 0.40 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.28 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.33** | 0.11 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.33 | 0.11 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | 0.11 | -0.01 | 0.01 | 0.01 | 0.10 | -0.04 | 0.09 | -0.03 | -0.09 | -0.05 | -0.02 | -0.06 | 0.08 | 0.03 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.40 | 1.12% | 1.25% | 9.9% |
| 2 | 0.14 | 0.31 | 0.86% | 0.88% | 7.0% |
| 5 | -0.09 | 0.05 | -0.59% | 0.72% | 5.7% |
| 10 | -0.29 | -0.15 | -1.78% | 0.62% | 4.9% |
| 20 | -0.31 | -0.17 | -1.66% | 0.52% | 4.1% |
| 40 | -0.21 | -0.07 | -0.98% | 0.43% | 3.4% |
| 60 | -0.11 | 0.03 | -0.47% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.04 | 0.05 | 0.09 | 0.09 | 0.07 | 0.08 | 0.07 | 0.07 | 0.06 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 | 0.05 | 0.05 | 0.08 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -1.09 | -1.35 | -1.09 | -1.35 | -1.09 | -1.35 |
| 2013 | -0.01 | -0.34 | -0.63 | -0.34 | -0.63 | -0.34 | -0.63 |
| 2014 | -0.04 | 1.43 | 1.25 | 1.43 | 1.25 | 1.43 | 1.25 |
| 2015 | -0.11 | 0.59 | 0.39 | 0.59 | 0.39 | 0.59 | 0.39 |
| 2016 | 0.01 | -1.09 | -1.33 | -1.09 | -1.33 | -1.09 | -1.33 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.01 | 1.14 | 0.90 | 1.14 | 0.90 | 1.14 | 0.90 |
| 2019 | -0.18 | -0.75 | -1.00 | -0.75 | -1.00 | -0.75 | -1.00 |
| 2020 | 0.58 | 2.55 | 2.29 | 2.55 | 2.29 | 2.55 | 2.29 |
| 2021 | 0.12 | 1.49 | 1.25 | 1.49 | 1.25 | 1.49 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 63% of the gross P&L (16% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 2.53% against 2.56%).
- Against the market: long side 2.27% a year (Sharpe 0.47), short side 0.30% (Sharpe 0.06; positive = its names lagged the market); long share 88%. Raw: long 9.22%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.48% | 0.18 | 0.11 |
| mid | 89% | 2.27% | 0.53 | 0.22 |
| high | -7% | -0.19% | -0.04 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | 0.551% | 21.5% | 63 |
| FB@2012-05-18 | FB | 0.464% | 18.1% | 533 |
| SPWRA@2008-09-30 | SPWR | -0.429% | -16.7% | 272 |
| DGI@2009-05-14 | DGI | -0.404% | -15.8% | 28 |
| ARNA@2004-01-02 | ARNA | -0.382% | -14.9% | 80 |
| ALGN@2004-01-02 | ALGN | 0.371% | 14.5% | 106 |
| AUXL@2004-07-23 | AUXL | 0.316% | 12.3% | 63 |
| FANG@2012-10-12 | FANG | 0.277% | 10.8% | 573 |
| MU@2004-01-02 | MU | 0.276% | 10.8% | 628 |
| P@2011-06-15 | P | 0.267% | 10.4% | 300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.06747 | 44.9% | 3.0288% | 11.8% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | -0.09165 | 28.7% | -2.6303% | -10.3% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.04819 | 50.0% | -2.4115% | -9.4% |  |
| 2015-04-27 | AERI@2013-10-25 | AERI | -0.14205 | -16.9% | 2.3951% | 9.4% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | -0.05017 | -40.0% | 2.0048% | 7.8% |  |
| 2016-09-14 | SPWRA@2008-09-30 | SPWR | 0.13911 | -13.9% | -1.9291% | -7.5% |  |
| 2012-06-22 | ARNA@2004-01-02 | ARNA | -0.12353 | -15.4% | 1.9038% | 7.4% |  |
| 2014-09-18 | ZONA@2004-01-02 | RPRX | -0.08701 | -21.7% | 1.8848% | 7.4% |  |
| 2012-07-24 | DGI@2009-05-14 | DGI | -0.11006 | 16.8% | -1.8515% | -7.2% |  |
| 2015-10-19 | PMCS@2004-01-02 | PMCS | -0.11579 | 14.6% | -1.6849% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.01 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **92,241**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
