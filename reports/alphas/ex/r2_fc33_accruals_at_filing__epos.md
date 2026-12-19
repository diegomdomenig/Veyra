# r2_fc33_accruals_at_filing__epos

The main where the same quarter's eps_sue >= 0 (good earnings news; catalogue: faster and smaller); other names neutral; no position on sessions with fewer than 50 live names (FC33 e).

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 21% / -6% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.81 |
| IC t-stat (Newey-West, 10 lags) | 5.00 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0082 / 4.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.90 |
| residual Sharpe after momentum and reversal | 0.91 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.92 |
| rank IC x 100 | 0.25 | 0.28 |
| IC t-stat | 5.00 | 5.47 |
| P&L t-stat, gross, unsmoothed | 2.90 | 2.82 |
| Sharpe, gross, best-net half-life | 0.49 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.91** | 0.03 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.92 | 0.91 | 0.03 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.03 | -0.12 | 0.03 | -0.00 | -0.15 | 0.10 | 0.00 | -0.01 | 0.05 | -0.02 | -0.05 | 0.04 | 0.01 | 0.01 | 0.07 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.92 | -0.91% | 3.21% | 25.4% |
| 2 | -0.26 | 0.64 | -0.63% | 1.98% | 15.7% |
| 5 | -0.48 | 0.36 | -0.92% | 1.38% | 10.9% |
| 10 | -0.17 | 0.48 | -0.27% | 0.80% | 6.3% |
| 20 | -0.08 | 0.46 | -0.12% | 0.57% | 4.5% |
| 40 | 0.02 | 0.50 | 0.03% | 0.45% | 3.6% |
| 60 | 0.05 | 0.49 | 0.07% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.20 | 0.22 | 0.17 | 0.19 | 0.20 | 0.17 | 0.12 | 0.14 | 0.13 | 0.12 | 0.12 | 0.16 | 0.15 | 0.14 | 0.13 | 0.12 | 0.11 | 0.12 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -0.11 | -1.35 | -0.11 | -1.35 | 1.39 | 0.97 |
| 2013 | -0.01 | -0.39 | -2.14 | -0.39 | -2.14 | -0.15 | -0.80 |
| 2014 | 0.40 | 1.28 | -0.34 | 1.28 | -0.34 | 0.50 | 0.02 |
| 2015 | 0.24 | 1.58 | 0.23 | 1.58 | 0.23 | 0.22 | -0.26 |
| 2016 | 0.59 | 2.01 | 0.78 | 2.01 | 0.78 | 1.86 | 1.30 |
| 2017 | 0.13 | 0.02 | -1.41 | 0.02 | -1.41 | 0.34 | -0.11 |
| 2018 | 0.29 | 1.29 | 0.04 | 1.29 | 0.04 | 1.63 | 1.21 |
| 2019 | 0.34 | 1.85 | 0.26 | 1.85 | 0.26 | 0.92 | 0.43 |
| 2020 | 0.09 | -0.50 | -1.32 | -0.50 | -1.32 | -2.01 | -2.37 |
| 2021 | 0.37 | 2.38 | 1.19 | 2.38 | 1.19 | 1.23 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 25% of the gross P&L (21% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.50% against 2.50%).
- Against the market: long side 1.39% a year (Sharpe 0.47), short side 1.10% (Sharpe 0.39; positive = its names lagged the market); long share 56%. Raw: long 7.77%, short -5.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.54% | 0.86 | 0.23 |
| mid | 7% | 0.18% | 0.10 | 0.25 |
| high | 31% | 0.77% | 0.44 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | -0.273% | -10.9% | 252 |
| PAY@2005-04-29 | PAY | 0.163% | 6.5% | 202 |
| FRAN@2011-07-22 | FRAN | -0.145% | -5.8% | 166 |
| LULU@2007-07-30 | LULU | -0.144% | -5.8% | 448 |
| CODX@2017-07-12 | CODX | -0.139% | -5.6% | 118 |
| GIII@2004-01-02 | GIII | 0.135% | 5.4% | 423 |
| TPNL@2018-08-10 | PAYS | -0.132% | -5.3% | 80 |
| LTD@2004-01-02 | LB | 0.132% | 5.3% | 342 |
| DOMO@2018-06-29 | DOMO | 0.131% | 5.3% | 57 |
| CIEN@2004-01-02 | CIEN | 0.121% | 4.8% | 284 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-08 | CONN@2004-01-02 | CONN | 0.06856 | -15.2% | -1.0410% | -4.2% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | -0.05007 | 20.1% | -1.0039% | -4.0% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01440 | 51.9% | 0.7469% | 3.0% |  |
| 2017-09-29 | CMTL@2004-01-02 | CMTL | 0.04399 | 16.6% | 0.7294% | 2.9% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.03748 | -18.3% | -0.6877% | -2.8% |  |
| 2020-04-22 | ACMR@2017-11-03 | ACMR | 0.06041 | 11.3% | 0.6814% | 2.7% |  |
| 2020-06-15 | CODX@2017-07-12 | CODX | -0.05596 | 11.9% | -0.6650% | -2.7% |  |
| 2020-04-06 | ACMR@2017-11-03 | ACMR | 0.03379 | 19.7% | 0.6646% | 2.7% |  |
| 2020-09-11 | CODX@2017-07-12 | CODX | -0.03568 | 18.0% | -0.6417% | -2.6% |  |
| 2020-04-06 | GIII@2004-01-02 | GIII | 0.02004 | 30.8% | 0.6173% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.11 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **80,530**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
