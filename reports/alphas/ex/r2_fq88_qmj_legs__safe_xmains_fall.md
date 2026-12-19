# r2_fq88_qmj_legs__safe_xmains_fall

SAFE at equal FQ2 and FQ86 mains (rank residual), held only on sessions after a falling market (previous 63 sessions); no position otherwise.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 2.04 |
| IC t-stat (Newey-West, 10 lags) | 2.66 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 18% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.27 |
| residual Sharpe after momentum and reversal | 0.98 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.32 |
| rank IC x 100 | 0.50 | 0.51 |
| IC t-stat | 2.66 | 1.85 |
| P&L t-stat, gross, unsmoothed | 1.73 | 0.70 |
| Sharpe, gross, best-net half-life | 0.47 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | -0.07 |
| best-net half-life | 10 | 2 |
| style R² | 0.33 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.98** | -0.00 | -0.06 | 0.06 |
| unsmoothed (h0) | 0.75 | 0.98 | -0.00 | -0.06 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.18 | -0.02 | -0.02 | 0.10 | -0.27 | 0.00 | 0.25 | 0.03 | 0.04 | 0.02 | -0.11 | 0.02 | -0.41 | -0.09 | 0.33 | 0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.75 | 0.02% | 0.63% | 5.0% |
| 2 | 0.12 | 0.57 | 0.12% | 0.39% | 3.1% |
| 5 | -0.01 | 0.38 | -0.01% | 0.33% | 2.6% |
| 10 | 0.12 | 0.47 | 0.14% | 0.28% | 2.2% |
| 20 | -0.07 | 0.29 | -0.09% | 0.29% | 2.3% |
| 40 | -0.12 | 0.22 | -0.15% | 0.27% | 2.1% |
| 60 | -0.26 | 0.08 | -0.37% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.35 | 0.43 | 0.38 | 0.44 | 0.34 | 0.29 | 0.10 | 0.11 | 0.11 | 0.06 | 0.02 | 0.10 | 0.02 | 0.10 | 0.13 | 0.14 | 0.10 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 0.35 | -0.22 | 0.35 | -0.22 | 0.19 | -0.29 |
| 2013 | nan | n/a | n/a | n/a | n/a | -2.41 | -2.58 |
| 2014 | 0.67 | 1.23 | -0.31 | 1.23 | -0.31 | 0.67 | 0.15 |
| 2015 | 0.78 | 2.19 | 1.54 | 2.19 | 1.54 | 2.10 | 1.75 |
| 2016 | 0.59 | 1.45 | 0.67 | 1.45 | 0.67 | 0.32 | -0.12 |
| 2017 | -0.93 | -1.39 | -2.82 | -1.39 | -2.82 | -0.62 | -1.10 |
| 2018 | 0.53 | 0.88 | 0.24 | 0.88 | 0.24 | 1.35 | 0.95 |
| 2019 | 0.06 | -0.31 | -1.87 | -0.31 | -1.87 | -1.02 | -1.46 |
| 2020 | 0.79 | 1.05 | 0.87 | 1.05 | 0.87 | 0.87 | 0.69 |
| 2021 | -0.11 | 0.21 | -1.30 | 0.21 | -1.30 | 0.92 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 0.74% against 0.71%).
- Against the market: long side 0.50% a year (Sharpe 0.72), short side 0.21% (Sharpe 0.31; positive = its names lagged the market); long share 70%. Raw: long 2.52%, short -1.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 0.69% | 1.08 | 0.08 |
| mid | -11% | -0.08% | -0.10 | 0.08 |
| high | 14% | 0.10% | 0.24 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UFPI@2004-01-02 | UFPI | 0.025% | 3.5% | 609 |
| MTSI@2012-03-15 | MTSI | -0.025% | -3.5% | 471 |
| NNBR@2004-02-06 | NNBR | 0.022% | 3.1% | 349 |
| CDIS@2004-01-02 | HLX | -0.021% | -2.9% | 467 |
| NEOG@2004-01-02 | NEOG | 0.020% | 2.8% | 550 |
| MW@2004-01-02 | TLRD | 0.020% | 2.8% | 464 |
| WFR@2004-01-02 | SUNE | 0.020% | 2.8% | 178 |
| RGEN@2004-01-02 | RGEN | 0.019% | 2.7% | 519 |
| MGNX@2013-10-10 | MGNX | -0.019% | -2.6% | 471 |
| IPHI@2010-11-11 | IPHI | -0.018% | -2.6% | 428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00070 | 230.9% | -0.1612% | -2.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00078 | 146.0% | -0.1136% | -1.6% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00153 | 68.7% | 0.1054% | 1.5% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | 0.00162 | -64.9% | -0.1051% | -1.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00140 | 62.9% | 0.0880% | 1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00092 | -92.8% | 0.0849% | 1.2% | yes |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00133 | 59.3% | 0.0789% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00061 | 130.0% | -0.0788% | -1.1% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00132 | 58.6% | 0.0773% | 1.1% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00157 | -48.6% | -0.0765% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.01 | 0.20 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **87,733**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
