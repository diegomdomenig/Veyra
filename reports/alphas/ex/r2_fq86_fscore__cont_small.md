# r2_fq86_fscore__cont_small

__cont outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.03 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -352% / 12% / 59% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.97 |
| IC t-stat (Newey-West, 10 lags) | 5.81 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0066 / 6.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 4.0% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | -0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | -0.07 |
| residual Sharpe after momentum and reversal | 0.03 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.11 |
| rank IC x 100 | 0.40 | 0.44 |
| IC t-stat | 5.81 | 5.58 |
| P&L t-stat, gross, unsmoothed | 0.61 | -0.21 |
| Sharpe, gross, best-net half-life | 0.13 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.35 |
| best-net half-life | 2 | 10 |
| style R² | 0.34 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **0.03** | 0.20 | 0.03 | 0.11 |
| unsmoothed (h0) | 0.19 | 0.03 | 0.20 | 0.03 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | -0.17 | -0.02 | 0.04 | -0.08 | 0.29 | -0.04 | 0.05 | 0.18 | -0.02 | -0.07 | 0.36 | -0.01 | 0.12 | 0.34 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.19 | -0.46% | 0.72% | 5.7% |
| 2 | -0.16 | 0.13 | -0.42% | 0.50% | 4.0% |
| 5 | -0.16 | 0.10 | -0.42% | 0.44% | 3.5% |
| 10 | -0.16 | 0.09 | -0.43% | 0.41% | 3.2% |
| 20 | -0.18 | 0.06 | -0.46% | 0.37% | 3.0% |
| 40 | -0.21 | 0.02 | -0.54% | 0.35% | 2.8% |
| 60 | -0.23 | 0.00 | -0.59% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.38 | 0.37 | 0.36 | 0.37 | 0.36 | 0.35 | 0.35 | 0.33 | 0.32 | 0.33 | 0.33 | 0.33 | 0.33 | 0.34 | 0.33 | 0.33 | 0.33 | 0.32 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | -0.40 | -0.88 | -0.40 | -0.88 | -0.41 | -0.76 |
| 2013 | 0.55 | 1.10 | 0.61 | 1.10 | 0.61 | 0.74 | 0.35 |
| 2014 | 0.61 | 0.67 | 0.29 | 0.67 | 0.29 | 0.65 | 0.35 |
| 2015 | 0.57 | 1.09 | 0.71 | 1.09 | 0.71 | 0.87 | 0.57 |
| 2016 | 0.30 | -0.04 | -0.40 | -0.04 | -0.40 | -0.27 | -0.55 |
| 2017 | 0.51 | -0.20 | -0.58 | -0.20 | -0.58 | -0.45 | -0.74 |
| 2018 | 0.49 | 0.92 | 0.55 | 0.92 | 0.55 | 0.76 | 0.47 |
| 2019 | -0.26 | -1.89 | -2.30 | -1.89 | -2.30 | -1.79 | -2.11 |
| 2020 | -0.05 | -1.05 | -1.33 | -1.05 | -1.33 | -1.01 | -1.24 |
| 2021 | 0.89 | 2.22 | 1.89 | 2.22 | 1.89 | 2.36 | 2.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: -352% of the gross P&L (12% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.99% against 0.51%).
- Against the market: long side 0.80% a year (Sharpe 0.28), short side -0.33% (Sharpe -0.10; positive = its names lagged the market); long share 171%. Raw: long 8.67%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.20% | 0.11 | 0.62 |
| mid | 78% | 0.40% | 0.26 | 0.34 |
| high | -16% | -0.08% | -0.12 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.086% | 16.7% | 85 |
| AVII@2004-01-02 | SRPT | -0.080% | -15.6% | 1222 |
| SYNA@2004-01-02 | SYNA | 0.079% | 15.3% | 1858 |
| REGI@2012-01-19 | REGI | 0.077% | 15.0% | 2094 |
| FLGT@2016-09-29 | FLGT | 0.077% | 15.0% | 441 |
| MDAS@2007-12-13 |  | -0.066% | -12.8% | 1026 |
| MED@2004-01-02 | MED | 0.065% | 12.7% | 2402 |
| STRP@2013-08-01 |  | -0.065% | -12.6% | 562 |
| PACB@2010-10-27 | PACB | 0.064% | 12.6% | 620 |
| ALGT@2006-12-08 | ALGT | 0.064% | 12.4% | 1931 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00298 | 199.7% | -0.5944% | -11.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00306 | 171.6% | -0.5253% | -10.2% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00913 | -48.6% | -0.4436% | -8.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00396 | -92.8% | 0.3677% | 7.2% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00120 | 281.1% | -0.3383% | -6.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00193 | 170.8% | -0.3291% | -6.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00319 | 97.6% | -0.3115% | -6.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00202 | 151.2% | -0.3055% | -6.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00331 | 91.1% | 0.3012% | 5.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00421 | 66.2% | 0.2789% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.49 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **82,700**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
