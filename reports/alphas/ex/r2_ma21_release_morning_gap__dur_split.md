# r2_ma21_release_morning_gap__dur_split

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: Bw(DUR) x (TLT's open-to-15:30 move minus its overnight move): follow the intraday revision, fade the opening read; orthogonal to the stock's residual move to 15:30, hold 1.

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 2.44 |
| IC t-stat (Newey-West, 10 lags) | 3.53 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0084 / 3.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.89 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.51 |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 6.4% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.72% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.71 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.84 | 0.65 |
| residual Sharpe after momentum and reversal | 0.86 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.70 |
| rank IC x 100 | 0.75 | 0.89 |
| IC t-stat | 3.53 | 3.08 |
| P&L t-stat, gross, unsmoothed | 2.89 | 2.22 |
| Sharpe, gross, best-net half-life | -0.07 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.55 |
| best-net half-life | 20 | 20 |
| style R² | 0.13 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.86** | -0.00 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.84 | 0.86 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.14 | -0.13 | -0.06 | 0.05 | -0.10 | -0.24 | 0.07 | -0.17 | -0.06 | 0.17 | 0.13 | 0.15 | 0.10 | -0.17 | 0.13 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.51 | 0.84 | -3.44% | 4.16% | 33.0% |
| 2 | -1.40 | 0.53 | -2.34% | 3.05% | 24.2% |
| 5 | -0.92 | 0.43 | -1.78% | 2.37% | 18.8% |
| 10 | -0.83 | -0.10 | -1.63% | 1.19% | 9.4% |
| 20 | -0.62 | -0.07 | -1.20% | 0.81% | 6.4% |
| 40 | -0.68 | -0.23 | -1.34% | 0.65% | 5.1% |
| 60 | -0.67 | -0.24 | -1.31% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.40 | 0.06 | 0.06 | -0.21 | 0.18 | -0.27 | 0.07 | 0.12 | 0.23 | -0.09 | 0.03 | 0.34 | -0.27 | 0.13 | -0.38 | 0.08 | -0.14 | 0.18 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 1.49 | -5.45 | 1.49 | -5.45 | -0.40 | -1.04 |
| 2013 | -0.05 | -0.25 | -6.95 | -0.25 | -6.95 | -0.56 | -1.51 |
| 2014 | -0.21 | -0.75 | -7.72 | -0.75 | -7.72 | 0.95 | -0.51 |
| 2015 | 0.97 | 1.54 | -4.02 | 1.54 | -4.02 | 2.07 | 1.53 |
| 2016 | 1.10 | 0.09 | -4.86 | 0.09 | -4.86 | 0.33 | -0.14 |
| 2017 | 0.87 | 1.09 | -6.28 | 1.09 | -6.28 | -1.17 | -1.98 |
| 2018 | 0.78 | 1.27 | -4.72 | 1.27 | -4.72 | 0.85 | -0.54 |
| 2019 | 1.85 | 1.86 | -1.50 | 1.86 | -1.50 | -0.64 | -1.21 |
| 2020 | 0.48 | 0.65 | -1.76 | 0.65 | -1.76 | -1.23 | -1.48 |
| 2021 | 1.13 | 1.24 | -3.15 | 1.24 | -3.15 | 0.47 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 10% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 0.76% against 0.76%).
- Against the market: long side 0.34% a year (Sharpe 0.54), short side 0.42% (Sharpe 0.73; positive = its names lagged the market); long share 44%. Raw: long 1.34%, short -0.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.14% | 0.42 | 0.06 |
| mid | 46% | 0.35% | 0.92 | 0.06 |
| high | 35% | 0.27% | 0.51 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.036% | -4.8% | 190 |
| SSP@2004-01-02 | SSP | 0.019% | 2.6% | 394 |
| KRA@2009-12-17 | KRA | 0.019% | 2.5% | 470 |
| OMER@2009-10-08 | OMER | -0.017% | -2.3% | 272 |
| CRZO@2004-01-02 | CRZO | -0.015% | -1.9% | 378 |
| TSLA@2010-06-29 | TSLA | 0.013% | 1.7% | 444 |
| KOP@2006-02-01 | KOP | 0.013% | 1.7% | 476 |
| UAUA@2006-02-02 | UAL | -0.012% | -1.6% | 479 |
| RDC@2004-01-02 |  | 0.012% | 1.6% | 341 |
| NKTR@2004-01-02 | NKTR | 0.012% | 1.5% | 478 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | SM@2004-01-02 | SM | -0.00191 | -61.3% | 0.1169% | 1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00127 | -84.5% | -0.1075% | -1.4% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00093 | 99.8% | 0.0927% | 1.2% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00140 | -64.1% | 0.0900% | 1.2% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00223 | 37.3% | 0.0831% | 1.1% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00131 | 60.8% | 0.0794% | 1.0% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00131 | 50.9% | -0.0666% | -0.9% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00079 | 83.9% | -0.0665% | -0.9% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00098 | -62.3% | 0.0611% | 0.8% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00101 | 58.7% | 0.0592% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.82 | 0.88 |

## Trials

Trials in this window, every evaluation counted: **42,534**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
