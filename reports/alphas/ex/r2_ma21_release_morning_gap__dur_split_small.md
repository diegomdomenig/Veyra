# r2_ma21_release_morning_gap__dur_split_small

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: ``__dur_split`` in half S only (the less liquid half).

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.99 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 12% / 13% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 3.06 |
| IC t-stat (Newey-West, 10 lags) | 4.33 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0094 / 4.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.32 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -1.84 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 6.8% |
| cost-model cost a year | 3.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / -0.93% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.74 |
| residual Sharpe after momentum and reversal | 0.99 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.76 |
| rank IC x 100 | 0.58 | 0.63 |
| IC t-stat | 4.33 | 4.06 |
| P&L t-stat, gross, unsmoothed | 3.19 | 2.61 |
| Sharpe, gross, best-net half-life | -0.01 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.63 |
| best-net half-life | 20 | 60 |
| style R² | 0.11 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.99** | -0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.96 | 0.99 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.11 | -0.10 | -0.04 | 0.04 | -0.13 | -0.22 | 0.08 | -0.14 | -0.05 | 0.15 | 0.11 | 0.14 | 0.06 | -0.15 | 0.11 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.32 | 0.96 | -3.31% | 4.16% | 33.0% |
| 2 | -1.42 | 0.47 | -2.44% | 3.07% | 24.4% |
| 5 | -0.93 | 0.36 | -1.91% | 2.41% | 19.1% |
| 10 | -0.65 | 0.07 | -1.33% | 1.22% | 9.7% |
| 20 | -0.56 | -0.01 | -1.13% | 0.86% | 6.8% |
| 40 | -0.58 | -0.12 | -1.17% | 0.68% | 5.4% |
| 60 | -0.57 | -0.14 | -1.16% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.39 | -0.06 | -0.04 | -0.19 | 0.11 | -0.09 | 0.05 | 0.14 | 0.16 | -0.07 | 0.05 | 0.09 | -0.00 | 0.13 | -0.48 | -0.02 | -0.11 | 0.14 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.81 | 1.97 | -4.98 | 1.97 | -4.98 | -0.14 | -0.70 |
| 2013 | 0.36 | 0.71 | -5.49 | 0.71 | -5.49 | 0.12 | -0.72 |
| 2014 | -0.12 | -1.10 | -7.03 | -1.10 | -7.03 | 0.11 | -1.02 |
| 2015 | 0.58 | 1.48 | -3.38 | 1.48 | -3.38 | 2.05 | 1.50 |
| 2016 | 0.97 | 1.00 | -4.23 | 1.00 | -4.23 | 1.35 | 0.89 |
| 2017 | 0.34 | 0.56 | -6.18 | 0.56 | -6.18 | -2.34 | -3.12 |
| 2018 | 0.43 | 0.97 | -4.43 | 0.97 | -4.43 | 0.47 | -0.48 |
| 2019 | 1.17 | 1.62 | -2.02 | 1.62 | -2.02 | -1.15 | -1.81 |
| 2020 | 0.49 | 1.07 | -1.38 | 1.07 | -1.38 | -0.31 | -0.60 |
| 2021 | 0.82 | 1.34 | -2.80 | 1.34 | -2.80 | -0.27 | -0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 7% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 0.92% against 0.90%).
- Against the market: long side 0.30% a year (Sharpe 0.29), short side 0.60% (Sharpe 0.57; positive = its names lagged the market); long share 33%. Raw: long 1.30%, short -0.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.48% | 0.65 | 0.12 |
| mid | 47% | 0.42% | 0.89 | 0.07 |
| high | 0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KRA@2009-12-17 | KRA | 0.042% | 4.6% | 470 |
| OMER@2009-10-08 | OMER | -0.039% | -4.3% | 272 |
| SSP@2004-01-02 | SSP | 0.036% | 4.0% | 394 |
| KOP@2006-02-01 | KOP | 0.029% | 3.2% | 476 |
| LGIH@2013-11-07 | LGIH | 0.026% | 2.8% | 228 |
| TSE@2014-06-12 | TSE | 0.025% | 2.8% | 200 |
| PCR@2004-01-02 | TPC | 0.025% | 2.8% | 479 |
| CLB@2004-01-02 | CLB | -0.025% | -2.8% | 97 |
| SCHN@2004-01-02 | SCHN | 0.025% | 2.7% | 479 |
| SPWRA@2008-09-30 | SPWR | -0.024% | -2.6% | 151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | SM@2004-01-02 | SM | -0.00383 | -61.3% | 0.2344% | 2.6% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00291 | 60.8% | 0.1770% | 2.0% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00192 | 83.9% | -0.1607% | -1.8% |  |
| 2020-03-18 | CHEF@2011-07-28 | CHEF | -0.00271 | -53.1% | 0.1438% | 1.6% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00253 | 55.7% | -0.1410% | -1.6% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00274 | 50.9% | -0.1396% | -1.6% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00219 | -62.3% | 0.1366% | 1.5% |  |
| 2020-03-13 | SM@2004-01-02 | SM | -0.00342 | 35.5% | -0.1214% | -1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00095 | 119.6% | -0.1138% | -1.3% |  |
| 2020-03-09 | CLB@2004-01-02 | CLB | 0.00253 | -43.3% | -0.1095% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.64 | 6.58 |

## Trials

Trials in this window, every evaluation counted: **42,856**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
