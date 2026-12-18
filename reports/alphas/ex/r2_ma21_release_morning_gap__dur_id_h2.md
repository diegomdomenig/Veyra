# r2_ma21_release_morning_gap__dur_id_h2

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: ``__dur_id`` held 2 sessions.

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 2.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.42 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.49 |
| residual Sharpe after momentum and reversal | 0.75 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.51 |
| rank IC x 100 | 0.44 | 0.38 |
| IC t-stat | 2.42 | 1.55 |
| P&L t-stat, gross, unsmoothed | 2.32 | 1.60 |
| Sharpe, gross, best-net half-life | 0.41 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.40 |
| best-net half-life | 20 | 20 |
| style R² | 0.09 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.75** | 0.02 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.73 | 0.75 | 0.02 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | 0.10 | -0.06 | 0.08 | -0.06 | -0.01 | 0.10 | 0.12 | -0.09 | -0.05 | -0.12 | -0.14 | -0.15 | -0.00 | 0.09 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.42 | 0.73 | -3.14% | 3.94% | 31.3% |
| 2 | -1.89 | -0.02 | -3.30% | 3.10% | 24.6% |
| 5 | -1.08 | 0.03 | -2.11% | 1.93% | 15.3% |
| 10 | -0.65 | 0.11 | -1.25% | 1.20% | 9.5% |
| 20 | -0.20 | 0.41 | -0.37% | 0.87% | 6.9% |
| 40 | -0.30 | 0.20 | -0.54% | 0.66% | 5.2% |
| 60 | -0.21 | 0.25 | -0.37% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.15 | 0.04 | -0.24 | -0.21 | -0.19 | -0.20 | 0.23 | 0.35 | 0.17 | 0.06 | -0.01 | -0.22 | -0.03 | 0.27 | 0.07 | 0.13 | 0.23 | 0.25 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.79 | 0.96 | -3.97 | 0.96 | -3.97 | 1.39 | 0.67 |
| 2013 | 0.27 | 0.69 | -5.37 | 0.69 | -5.37 | -0.55 | -1.99 |
| 2014 | -0.03 | -0.19 | -5.89 | -0.19 | -5.89 | 1.22 | 0.19 |
| 2015 | 0.47 | 0.95 | -3.04 | 0.95 | -3.04 | 1.16 | 0.51 |
| 2016 | 0.03 | 0.10 | -3.91 | 0.10 | -3.91 | -0.09 | -0.59 |
| 2017 | 0.98 | 2.67 | -2.64 | 2.67 | -2.64 | -0.51 | -1.73 |
| 2018 | -0.15 | -0.08 | -4.53 | -0.08 | -4.53 | 1.40 | 0.64 |
| 2019 | -0.09 | -0.44 | -2.83 | -0.44 | -2.83 | -1.05 | -1.75 |
| 2020 | 0.45 | 0.87 | -0.97 | 0.87 | -0.97 | 1.28 | 0.92 |
| 2021 | 1.73 | 2.56 | -0.02 | 2.56 | -0.02 | 0.18 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: 22% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 0.93% against 0.89%).
- Against the market: long side 0.29% a year (Sharpe 0.36), short side 0.60% (Sharpe 0.76; positive = its names lagged the market); long share 32%. Raw: long 2.54%, short -1.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.31% | 0.71 | 0.10 |
| mid | 50% | 0.44% | 0.78 | 0.11 |
| high | 15% | 0.14% | 0.21 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.022% | -2.5% | 761 |
| PCR@2004-01-02 | TPC | 0.021% | 2.3% | 839 |
| NVAX@2004-01-02 | NVAX | -0.019% | -2.1% | 344 |
| VPRT@2005-09-30 | CMPR | 0.019% | 2.1% | 839 |
| CLF@2004-01-02 | CLF | 0.016% | 1.8% | 739 |
| MTDR@2012-02-02 | MTDR | -0.014% | -1.6% | 560 |
| APA@2004-01-02 | APA | -0.014% | -1.6% | 830 |
| OLN@2004-01-02 | OLN | 0.014% | 1.5% | 839 |
| VNDA@2006-04-12 | VNDA | -0.014% | -1.5% | 705 |
| CRR@2004-01-02 | CRR | 0.014% | 1.5% | 555 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | SM@2004-01-02 | SM | 0.00191 | -61.3% | -0.1169% | -1.3% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00170 | 65.2% | 0.1109% | 1.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00127 | -84.5% | -0.1075% | -1.2% | yes |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00133 | 71.6% | 0.0952% | 1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00093 | 99.8% | 0.0927% | 1.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00106 | -87.3% | -0.0922% | -1.0% | yes |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00120 | 76.2% | 0.0912% | 1.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00140 | -64.1% | -0.0900% | -1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00094 | 91.1% | 0.0855% | 1.0% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00107 | 78.7% | -0.0840% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.63 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **42,604**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
