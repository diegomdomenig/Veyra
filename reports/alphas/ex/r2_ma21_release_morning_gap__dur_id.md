# r2_ma21_release_morning_gap__dur_id

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: Bw(DUR) x TLT's purged move from the open to 15:30 (the bond market's intraday revision of the release), orthogonal to the stock's residual move to 15:30, hold 1.

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 1.98 |
| IC t-stat (Newey-West, 10 lags) | 3.01 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0070 / 3.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.76 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / -0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.58 |
| residual Sharpe after momentum and reversal | 0.61 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.59 |
| rank IC x 100 | 0.61 | 0.70 |
| IC t-stat | 3.01 | 2.60 |
| P&L t-stat, gross, unsmoothed | 2.07 | 1.97 |
| Sharpe, gross, best-net half-life | 0.29 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.61** | 0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.64 | 0.61 | 0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.18 | 0.21 | -0.04 | 0.08 | -0.08 | 0.18 | 0.11 | 0.28 | -0.03 | -0.21 | -0.30 | -0.29 | -0.30 | 0.20 | 0.27 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.76 | 0.64 | -3.70% | 4.23% | 33.6% |
| 2 | -1.70 | 0.21 | -2.84% | 3.02% | 24.0% |
| 5 | -1.18 | 0.05 | -2.28% | 2.13% | 16.9% |
| 10 | -0.26 | 0.42 | -0.50% | 1.04% | 8.2% |
| 20 | -0.19 | 0.36 | -0.35% | 0.75% | 5.9% |
| 40 | -0.19 | 0.27 | -0.34% | 0.57% | 4.5% |
| 60 | -0.13 | 0.29 | -0.24% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.21 | 0.15 | -0.05 | -0.36 | -0.02 | -0.26 | 0.05 | 0.35 | 0.28 | 0.04 | 0.08 | -0.06 | -0.56 | 0.56 | -0.03 | 0.10 | 0.20 | 0.28 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.69 | 0.87 | -5.98 | 0.87 | -5.98 | 0.36 | -0.20 |
| 2013 | 0.80 | 1.04 | -6.74 | 1.04 | -6.74 | -2.23 | -3.14 |
| 2014 | 0.53 | 0.67 | -7.09 | 0.67 | -7.09 | 0.85 | 0.27 |
| 2015 | 0.91 | 1.46 | -4.02 | 1.46 | -4.02 | 1.57 | 1.04 |
| 2016 | 0.22 | -0.09 | -5.24 | -0.09 | -5.24 | -0.44 | -0.75 |
| 2017 | 0.78 | 1.34 | -5.89 | 1.34 | -5.89 | -1.25 | -1.88 |
| 2018 | -0.18 | -0.39 | -5.88 | -0.39 | -5.88 | 1.33 | 0.84 |
| 2019 | 0.54 | 0.25 | -3.04 | 0.25 | -3.04 | -0.49 | -1.06 |
| 2020 | 0.92 | 1.16 | -1.45 | 1.16 | -1.45 | 2.20 | 1.85 |
| 2021 | 0.88 | 0.86 | -3.68 | 0.86 | -3.68 | -0.74 | -1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: 30% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.62% against 0.58%).
- Against the market: long side 0.25% a year (Sharpe 0.40), short side 0.33% (Sharpe 0.57; positive = its names lagged the market); long share 43%. Raw: long 1.25%, short -0.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.14% | 0.42 | 0.06 |
| mid | 36% | 0.21% | 0.55 | 0.06 |
| high | 40% | 0.23% | 0.45 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.019% | -3.3% | 436 |
| VPRT@2005-09-30 | CMPR | 0.017% | 3.0% | 479 |
| SSP@2004-01-02 | SSP | 0.015% | 2.7% | 394 |
| KRA@2009-12-17 | KRA | 0.015% | 2.5% | 470 |
| KBH@2004-01-02 | KBH | -0.015% | -2.5% | 479 |
| HIBB@2004-01-02 | HIBB | -0.014% | -2.4% | 479 |
| NVAX@2004-01-02 | NVAX | -0.014% | -2.3% | 190 |
| PCR@2004-01-02 | TPC | 0.013% | 2.2% | 479 |
| DK@2006-05-04 | DK | -0.012% | -2.1% | 479 |
| CNK@2007-04-24 | CNK | 0.012% | 2.1% | 479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | SM@2004-01-02 | SM | 0.00191 | -61.3% | -0.1169% | -2.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00127 | -84.5% | -0.1075% | -1.8% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00093 | 99.8% | 0.0927% | 1.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00140 | -64.1% | -0.0900% | -1.5% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00223 | 37.3% | 0.0831% | 1.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00131 | 60.8% | 0.0794% | 1.4% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00131 | 50.9% | -0.0666% | -1.1% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00079 | 83.9% | -0.0665% | -1.1% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | 0.00098 | -62.3% | -0.0611% | -1.0% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00101 | 58.7% | -0.0592% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 0.91 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **42,492**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
