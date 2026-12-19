# r2_fc31_cfo_resid_10q__h2

r = SUR(cfo_q / assets[1]) minus its cross-sectional OLS fit on SUR(net_income_q / assets[1]), each session over names whose 10-Q became usable in the last 63 sessions; DECAY(r, 2) from the 10-Q (FC10's event horizon); other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.08** |
| Sharpe, gross, unsmoothed | 2.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.09 / 2.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.11 / 2.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 13% / 11% |
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 5.71 |
| IC t-stat (Newey-West, 10 lags) | 6.52 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0283 / 8.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.08 | 1.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.08 | 1.97 |
| residual Sharpe after momentum and reversal | 2.09 | 1.98 |
| Sharpe, gross, returns clipped at ±30% | 2.11 | 1.99 |
| rank IC x 100 | 0.74 | 0.72 |
| IC t-stat | 6.52 | 6.78 |
| P&L t-stat, gross, unsmoothed | 5.25 | 5.17 |
| Sharpe, gross, best-net half-life | 0.62 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.08 | **2.09** | 0.02 | -0.01 | 0.01 |
| unsmoothed (h0) | 2.08 | 2.09 | 0.02 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.02 | 0.01 | -0.00 | -0.07 | 0.28 | 0.06 | 0.10 | 0.03 | -0.10 | -0.13 | -0.02 | -0.12 | 0.15 | 0.11 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 2.08 | -0.47% | 3.74% | 29.7% |
| 2 | -0.09 | 1.58 | -0.12% | 2.06% | 16.3% |
| 5 | -0.24 | 1.28 | -0.29% | 1.72% | 13.6% |
| 10 | -0.33 | 1.06 | -0.42% | 1.63% | 12.9% |
| 20 | -0.47 | 0.66 | -0.65% | 1.36% | 10.8% |
| 40 | 0.12 | 0.57 | 0.19% | 0.44% | 3.5% |
| 60 | 0.20 | 0.62 | 0.33% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.30 | 0.18 | 0.16 | 0.26 | 0.16 | 0.05 | 0.15 | 0.08 | 0.36 | 0.20 | 0.04 | 0.03 | 0.07 | 0.11 | 0.11 | 0.10 | 0.05 | 0.10 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 1.26 | -2.05 | 1.26 | -2.05 | 1.01 | 0.55 |
| 2013 | 0.54 | 2.66 | -0.07 | 2.66 | -0.07 | 1.15 | 0.58 |
| 2014 | 0.66 | 2.06 | -0.37 | 2.06 | -0.37 | 0.04 | -0.51 |
| 2015 | 0.75 | 3.27 | 0.85 | 3.27 | 0.85 | 2.23 | 1.79 |
| 2016 | 1.54 | 2.77 | 0.88 | 2.77 | 0.88 | -0.69 | -1.17 |
| 2017 | 1.86 | 3.94 | 1.76 | 3.94 | 1.76 | 0.73 | 0.36 |
| 2018 | 1.17 | 2.78 | 0.09 | 2.78 | 0.09 | 2.58 | 2.18 |
| 2019 | 0.48 | 1.22 | -1.47 | 1.22 | -1.47 | 0.27 | -0.11 |
| 2020 | 0.20 | 0.46 | -1.60 | 0.46 | -1.60 | -1.83 | -2.19 |
| 2021 | 0.19 | 0.69 | -1.50 | 0.69 | -1.50 | 1.55 | 1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.08

- Top 1% of name-days: 12% of the gross P&L (13% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 2.11 (return a year 3.29% against 3.33%).
- Against the market: long side 2.05% a year (Sharpe 1.52), short side 1.29% (Sharpe 0.97; positive = its names lagged the market); long share 61%. Raw: long 2.57%, short 0.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.59% | 1.54 | 0.06 |
| mid | 26% | 0.86% | 0.90 | 0.07 |
| high | 26% | 0.88% | 0.97 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLSK@2020-01-24 | CLSK | -0.096% | -2.9% | 4 |
| OLG@2004-01-02 | BRS | 0.086% | 2.6% | 26 |
| MXIM@2004-01-02 | MXIM | 0.078% | 2.3% | 29 |
| ENTA@2013-03-21 | ENTA | 0.073% | 2.2% | 38 |
| VNDA@2006-04-12 | VNDA | -0.068% | -2.1% | 65 |
| CRBP@2015-04-16 | CRBP | 0.068% | 2.0% | 21 |
| PTEN@2004-01-02 | PTEN | 0.062% | 1.8% | 53 |
| DBD@2004-01-02 | DBD | 0.060% | 1.8% | 54 |
| VRSN@2004-01-02 | VRSN | 0.059% | 1.8% | 74 |
| MXL@2010-03-24 | MXL | 0.058% | 1.7% | 48 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.03139 | 25.9% | -0.8120% | -2.4% |  |
| 2015-10-28 | MXIM@2004-01-02 | MXIM | 0.07272 | 9.3% | 0.6733% | 2.0% |  |
| 2016-02-10 | OLG@2004-01-02 | BRS | -0.04081 | -14.2% | 0.5783% | 1.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00561 | 95.9% | -0.5385% | -1.6% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.01039 | 51.3% | 0.5328% | 1.6% |  |
| 2014-05-15 | ONE@2010-06-17 | ONE | -0.01775 | -24.9% | 0.4410% | 1.3% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.05066 | -8.3% | 0.4227% | 1.3% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.02220 | -18.3% | -0.4073% | -1.2% |  |
| 2019-10-28 | ASPS@2009-08-10 | ASPS | -0.05258 | -7.5% | 0.3931% | 1.2% |  |
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.02346 | 16.5% | 0.3876% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.11 | 0.55 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **73,411**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
