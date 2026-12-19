# r2_fq88_qmj_legs__small

The total outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -61% / 12% / 15% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 4.40 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 5.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 5.4% |
| cost-model cost a year | 3.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.72% / -0.03% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.05 |
| residual Sharpe after momentum and reversal | 0.71 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.20 |
| rank IC x 100 | 0.37 | 0.55 |
| IC t-stat | 4.40 | 4.87 |
| P&L t-stat, gross, unsmoothed | 1.56 | 0.15 |
| Sharpe, gross, best-net half-life | 0.58 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | -0.13 |
| best-net half-life | 0 | 0 |
| style R² | 0.42 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.71** | -0.12 | -0.05 | 0.04 |
| unsmoothed (h0) | 0.58 | 0.71 | -0.12 | -0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.10 | -0.37 | 0.02 | 0.08 | -0.26 | -0.20 | 0.07 | -0.20 | 0.17 | 0.27 | 0.16 | 0.53 | 0.01 | -0.26 | 0.42 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.58 | 0.75% | 0.68% | 5.4% |
| 2 | 0.25 | 0.49 | 0.72% | 0.46% | 3.6% |
| 5 | 0.24 | 0.46 | 0.69% | 0.40% | 3.1% |
| 10 | 0.21 | 0.42 | 0.61% | 0.36% | 2.9% |
| 20 | 0.17 | 0.38 | 0.48% | 0.34% | 2.7% |
| 40 | 0.14 | 0.34 | 0.39% | 0.33% | 2.6% |
| 60 | 0.13 | 0.34 | 0.36% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.37 | 0.34 | 0.35 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.35 | 0.36 | 0.35 | 0.35 | 0.34 | 0.33 | 0.33 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | -0.28 | -0.72 | -0.28 | -0.72 | -0.28 | -0.72 |
| 2013 | 0.20 | -0.51 | -0.93 | -0.51 | -0.93 | -0.51 | -0.93 |
| 2014 | 0.71 | 0.98 | 0.60 | 0.98 | 0.60 | 0.98 | 0.60 |
| 2015 | 0.67 | 2.34 | 1.96 | 2.34 | 1.96 | 2.34 | 1.96 |
| 2016 | 0.51 | 1.87 | 1.53 | 1.87 | 1.53 | 1.87 | 1.53 |
| 2017 | 0.13 | -1.06 | -1.43 | -1.06 | -1.43 | -1.06 | -1.43 |
| 2018 | 0.72 | 1.95 | 1.61 | 1.95 | 1.61 | 1.95 | 1.61 |
| 2019 | -0.39 | -1.20 | -1.57 | -1.20 | -1.57 | -1.20 | -1.57 |
| 2020 | -0.24 | -0.65 | -0.88 | -0.65 | -0.88 | -0.65 | -0.88 |
| 2021 | 0.95 | 2.54 | 2.27 | 2.54 | 2.27 | 2.54 | 2.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: -61% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.03% against 1.69%).
- Against the market: long side 1.72% a year (Sharpe 0.64), short side -0.03% (Sharpe -0.01; positive = its names lagged the market); long share 102%. Raw: long 9.60%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 119% | 2.01% | 1.00 | 0.63 |
| mid | -4% | -0.07% | -0.04 | 0.34 |
| high | -15% | -0.25% | -0.44 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | 0.124% | 7.4% | 2465 |
| USNA@2004-01-02 | USNA | 0.112% | 6.6% | 2431 |
| AMBA@2012-10-10 | AMBA | 0.110% | 6.5% | 1919 |
| HEES@2006-01-31 | HEES | 0.102% | 6.0% | 2307 |
| ITRI@2004-01-02 | ITRI | -0.096% | -5.7% | 2167 |
| MDAS@2007-12-13 |  | -0.095% | -5.6% | 1025 |
| ICPT@2012-10-11 | ICPT | -0.083% | -4.9% | 891 |
| SYNA@2004-01-02 | SYNA | 0.080% | 4.8% | 1858 |
| AMHC@2004-01-02 | TVTY | -0.076% | -4.5% | 2466 |
| AAON@2004-01-02 | AAON | 0.076% | 4.5% | 2291 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00199 | 281.1% | -0.5584% | -3.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00246 | 199.7% | -0.4915% | -2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00240 | 168.1% | -0.4033% | -2.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00354 | 112.4% | -0.3975% | -2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00228 | 171.6% | -0.3912% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00153 | 230.9% | -0.3523% | -2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00112 | 295.4% | -0.3313% | -2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00280 | 114.4% | -0.3202% | -1.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00320 | 97.6% | -0.3121% | -1.8% |  |
| 2012-02-16 | ITRI@2004-01-02 | ITRI | -0.01429 | 20.2% | -0.2892% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.21 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **86,767**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
