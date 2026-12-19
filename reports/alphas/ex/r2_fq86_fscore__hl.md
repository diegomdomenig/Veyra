# r2_fq86_fscore__hl

Piotroski's high-minus-low: +1 for F-score >= 7, -1 for F-score <= 3, the middle at 0.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.06 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.21 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1898% / 23% / -23% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.43 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.21 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.24% / 0.47% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.08 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.07 | 0.08 |
| residual Sharpe after momentum and reversal | 0.06 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.20 |
| rank IC x 100 | 0.12 | 0.60 |
| IC t-stat | 1.43 | 5.62 |
| P&L t-stat, gross, unsmoothed | 0.21 | 0.23 |
| Sharpe, gross, best-net half-life | 0.06 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.04 |
| best-net half-life | 20 | 2 |
| style R² | 0.30 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.07 | **0.06** | 0.03 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.07 | 0.06 | 0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.06 | -0.30 | 0.03 | 0.02 | -0.23 | -0.02 | 0.00 | -0.07 | 0.13 | 0.13 | 0.10 | 0.48 | 0.11 | -0.07 | 0.30 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.07 | -0.72% | 0.79% | 6.3% |
| 2 | -0.13 | 0.06 | -0.60% | 0.62% | 4.9% |
| 5 | -0.14 | 0.04 | -0.61% | 0.55% | 4.4% |
| 10 | -0.13 | 0.05 | -0.56% | 0.50% | 4.0% |
| 20 | -0.11 | 0.06 | -0.46% | 0.45% | 3.6% |
| 40 | -0.12 | 0.05 | -0.45% | 0.41% | 3.3% |
| 60 | -0.13 | 0.04 | -0.50% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.09 | 0.08 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.20 | -0.46 | -0.20 | -0.46 | -0.82 | -0.97 |
| 2013 | -0.03 | -1.23 | -1.53 | -1.23 | -1.53 | -1.05 | -1.26 |
| 2014 | -0.10 | 1.18 | 0.96 | 1.18 | 0.96 | 1.05 | 0.88 |
| 2015 | -0.18 | 0.96 | 0.72 | 0.96 | 0.72 | 0.67 | 0.48 |
| 2016 | 0.30 | 0.56 | 0.31 | 0.56 | 0.31 | 0.40 | 0.20 |
| 2017 | 0.19 | -0.82 | -1.05 | -0.82 | -1.05 | -1.10 | -1.28 |
| 2018 | 0.41 | 0.87 | 0.65 | 0.87 | 0.65 | 1.62 | 1.45 |
| 2019 | 0.09 | -0.70 | -0.96 | -0.70 | -0.96 | -1.02 | -1.23 |
| 2020 | 0.09 | -1.14 | -1.30 | -1.14 | -1.30 | -0.62 | -0.76 |
| 2021 | 0.54 | 1.38 | 1.19 | 1.38 | 1.19 | 1.26 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.07

- Top 1% of name-days: -1898% of the gross P&L (23% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.90% against 0.31%).
- Against the market: long side -0.08% a year (Sharpe -0.04), short side 0.40% (Sharpe 0.08; positive = its names lagged the market); long share -25%. Raw: long 7.80%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 99% | 0.31% | 0.11 | 0.36 |
| mid | -29% | -0.09% | -0.03 | 0.34 |
| high | 30% | 0.09% | 0.04 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMCC@2004-01-02 | AMCC | -0.287% | -91.8% | 700 |
| JCP@2004-01-02 | JCP | 0.267% | 85.3% | 789 |
| HTI@2004-11-01 | HALO | -0.228% | -73.0% | 501 |
| SOLR@2008-07-24 |  | 0.227% | 72.5% | 66 |
| INSM@2004-01-02 | INSM | -0.217% | -69.3% | 613 |
| PI@2016-07-21 | PI | -0.204% | -65.1% | 524 |
| TTWO@2004-01-02 | TTWO | 0.188% | 60.0% | 1675 |
| WFR@2004-01-02 | SUNE | 0.178% | 57.0% | 282 |
| END@2004-06-15 | END | 0.177% | 56.7% | 118 |
| AXSM@2015-11-19 | AXSM | -0.173% | -55.2% | 394 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00924 | 171.6% | -1.5859% | -50.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.01236 | 119.6% | -1.4779% | -47.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01289 | 97.6% | -1.2589% | -40.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.01260 | 89.7% | -1.1301% | -36.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01216 | -92.8% | 1.1278% | 36.1% | yes |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01336 | 81.1% | -1.0829% | -34.6% |  |
| 2012-08-02 | FSLR@2006-11-17 | FSLR | -0.04807 | 21.1% | -1.0166% | -32.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00878 | 112.2% | -0.9851% | -31.5% |  |
| 2012-06-12 | FSLR@2006-11-17 | FSLR | -0.04527 | 21.2% | -0.9620% | -30.8% |  |
| 2012-11-12 | TIE@2004-01-02 | TIE | -0.02252 | 42.6% | -0.9596% | -30.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.24 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **82,882**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
