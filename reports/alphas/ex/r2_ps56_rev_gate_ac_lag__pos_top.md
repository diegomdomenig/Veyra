# r2_ps56_rev_gate_ac_lag__pos_top

The follow side (rho > 0) within the more liquid half.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.01 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.16 / -0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2337% / 19% / -924% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.89 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 57% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -2.37% |
| daily turnover | 16.0% |
| cost-model cost a year | 3.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -0.40% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | -0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.43 | -0.16 |
| residual Sharpe after momentum and reversal | 0.01 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.16 | -0.19 |
| rank IC x 100 | -0.07 | -0.03 |
| IC t-stat | -0.89 | -0.29 |
| P&L t-stat, gross, unsmoothed | -1.29 | -0.58 |
| Sharpe, gross, best-net half-life | -0.03 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.03 | **0.01** | 0.50 | -0.34 | 0.54 |
| unsmoothed (h0) | -0.43 | 0.04 | -0.02 | -0.39 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.28 | 0.03 | 0.08 | -0.08 | -0.14 | 0.58 | 0.33 | 0.27 | 0.25 | -0.27 | -0.34 | -0.26 | -0.25 | 0.20 | 0.56 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.58 | -0.43 | -16.38% | 15.05% | 119.5% |
| 2 | -4.10 | -0.81 | -13.07% | 10.23% | 81.2% |
| 5 | -3.12 | -0.92 | -10.26% | 6.98% | 55.4% |
| 10 | -2.42 | -0.81 | -7.90% | 5.00% | 39.7% |
| 20 | -1.67 | -0.52 | -5.48% | 3.52% | 27.9% |
| 40 | -0.99 | -0.20 | -3.39% | 2.46% | 19.5% |
| 60 | -0.68 | -0.03 | -2.37% | 2.01% | 16.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | 0.09 | -0.12 | 0.01 | -0.15 | -0.07 | -0.08 | -0.00 | -0.01 | -0.07 | -0.07 | 0.02 | 0.00 | 0.09 | -0.02 | -0.00 | -0.17 | 0.13 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -0.53 | -1.14 | -1.26 | -9.88 | -0.53 | -1.14 |
| 2013 | -0.31 | 0.58 | -0.43 | -1.73 | -12.13 | 0.58 | -0.43 |
| 2014 | 0.37 | 0.40 | -0.50 | 0.15 | -8.83 | 0.40 | -0.50 |
| 2015 | -0.39 | 1.38 | 0.77 | -1.14 | -8.70 | 1.38 | 0.77 |
| 2016 | 0.05 | -1.23 | -2.14 | 0.54 | -7.72 | -1.23 | -2.14 |
| 2017 | -0.30 | -0.44 | -1.46 | -1.82 | -11.12 | -0.44 | -1.46 |
| 2018 | 0.27 | 0.33 | -0.45 | 0.35 | -8.32 | 0.33 | -0.45 |
| 2019 | 0.38 | -1.54 | -2.42 | 0.63 | -7.42 | -1.54 | -2.42 |
| 2020 | -0.32 | -0.16 | -0.52 | -1.52 | -4.69 | -0.16 | -0.52 |
| 2021 | -0.15 | 0.39 | -0.15 | 0.96 | -3.27 | 0.39 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.03

- Top 1% of name-days: 2337% of the gross P&L (19% of the absolute contributions); top 10 names: -924%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.52% against -0.11%).
- Against the market: long side 0.27% a year (Sharpe 0.09), short side -0.40% (Sharpe -0.17; positive = its names lagged the market); long share -209%. Raw: long 8.13%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | -0.02% | -0.13 | 0.01 |
| mid | 78% | -0.09% | -0.05 | 0.36 |
| high | 2% | -0.00% | -0.00 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.299% | -262.5% | 2327 |
| MVIS@2004-01-02 | MVIS | 0.171% | -149.8% | 231 |
| APHA@2018-11-02 |  | 0.150% | -132.0% | 141 |
| IPOC@2020-06-12 | CLOV | 0.125% | -109.7% | 127 |
| CPE@2004-01-02 | CPE | 0.100% | -87.8% | 1056 |
| MARA@2014-07-28 | MARA | 0.094% | -82.5% | 250 |
| TACX@2004-01-27 | HMNY | -0.092% | 81.2% | 80 |
| TERP@2014-07-18 |  | 0.070% | -61.5% | 1280 |
| FTSV@2018-06-28 |  | 0.068% | -59.7% | 51 |
| TCK@2006-06-29 | TECK | 0.068% | -59.7% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01437 | 199.7% | 2.8708% | -252.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.01647 | 85.8% | 1.4135% | -124.3% |  |
| 2021-02-11 | MVIS@2004-01-02 | MVIS | 0.01892 | 30.8% | 0.5824% | -51.2% |  |
| 2021-06-07 | IPOC@2020-06-12 | CLOV | 0.01707 | 32.4% | 0.5538% | -48.7% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.01172 | 47.2% | -0.5527% | 48.6% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.01689 | 31.8% | 0.5377% | -47.3% |  |
| 2021-02-08 | MVIS@2004-01-02 | MVIS | 0.01934 | 27.6% | 0.5328% | -46.8% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00854 | 61.9% | 0.5289% | -46.5% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00814 | 61.9% | -0.5034% | 44.3% |  |
| 2021-02-16 | MVIS@2004-01-02 | MVIS | 0.01636 | 29.4% | 0.4811% | -42.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.43

- Top 1% of name-days: 39% of the gross P&L (14% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe -0.52 (return a year -1.24% against -1.07%).
- Against the market: long side -0.67% a year (Sharpe -0.30), short side -0.41% (Sharpe -0.19; positive = its names lagged the market); long share 62%. Raw: long 7.21%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | n/a | 0.00 |
| mid | 30% | -0.32% | -0.27 | 0.33 |
| high | 70% | -0.75% | -0.41 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.202% | -18.8% | 2249 |
| OSTK@2004-01-02 | OSTK | 0.080% | -7.5% | 887 |
| ARIA@2004-01-02 |  | 0.063% | -5.8% | 1113 |
| RRC@2004-01-02 | RRC | -0.056% | 5.2% | 2329 |
| WLL@2004-01-02 | WLL | 0.055% | -5.1% | 1968 |
| SOLR@2008-07-24 |  | -0.054% | 5.0% | 379 |
| AGIO@2013-07-24 | AGIO | -0.053% | 5.0% | 952 |
| GDP@2004-01-02 | GDP | 0.047% | -4.4% | 417 |
| SCTY@2012-12-13 |  | 0.046% | -4.3% | 750 |
| TWOU@2014-03-28 | TWOU | 0.046% | -4.3% | 859 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | 0.00511 | 103.9% | 0.5313% | -4.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00363 | 134.8% | 0.4900% | -4.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00227 | 199.7% | 0.4537% | -4.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00426 | 67.9% | 0.2890% | -2.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00306 | 92.7% | 0.2840% | -2.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00428 | -60.0% | -0.2568% | 2.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00315 | 77.5% | -0.2441% | 2.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00264 | -84.5% | -0.2233% | 2.1% | yes |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00298 | 72.9% | 0.2170% | -2.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00232 | -92.8% | -0.2149% | 2.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.15 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **66,425**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
