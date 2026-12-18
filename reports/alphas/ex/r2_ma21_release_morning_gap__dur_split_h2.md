# r2_ma21_release_morning_gap__dur_split_h2

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: ``__dur_split`` held 2 sessions (the split predicts over two days).

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 1.93 |
| IC t-stat (Newey-West, 10 lags) | 3.51 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 3.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.15 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -1.27% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.75% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.30.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.94 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.94 |
| residual Sharpe after momentum and reversal | 1.11 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.94 |
| rank IC x 100 | 0.60 | 0.75 |
| IC t-stat | 3.51 | 3.50 |
| P&L t-stat, gross, unsmoothed | 3.38 | 3.20 |
| Sharpe, gross, best-net half-life | -0.18 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.66 |
| best-net half-life | 60 | 5 |
| style R² | 0.12 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **1.11** | -0.02 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.99 | 1.11 | -0.02 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.14 | -0.14 | -0.05 | 0.05 | -0.11 | -0.23 | 0.06 | -0.15 | -0.06 | 0.16 | 0.11 | 0.14 | 0.09 | -0.16 | 0.12 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.15 | 0.99 | -2.77% | 3.90% | 30.9% |
| 2 | -1.53 | 0.40 | -2.63% | 3.12% | 24.8% |
| 5 | -0.94 | 0.31 | -1.83% | 2.19% | 17.4% |
| 10 | -0.85 | 0.02 | -1.71% | 1.51% | 12.0% |
| 20 | -0.72 | -0.04 | -1.42% | 1.09% | 8.6% |
| 40 | -0.68 | -0.16 | -1.32% | 0.77% | 6.1% |
| 60 | -0.65 | -0.18 | -1.27% | 0.66% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.30 | 0.09 | -0.11 | -0.10 | -0.12 | -0.20 | 0.15 | 0.24 | 0.12 | -0.01 | 0.15 | 0.06 | -0.07 | -0.10 | -0.13 | -0.01 | 0.01 | 0.14 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.23 | -5.21 | -0.23 | -5.21 | -0.26 | -0.83 |
| 2013 | 0.06 | 0.12 | -5.44 | 0.12 | -5.44 | -0.90 | -1.71 |
| 2014 | -0.37 | -1.23 | -6.53 | -1.23 | -6.53 | 0.37 | -0.74 |
| 2015 | 1.08 | 2.28 | -1.80 | 2.28 | -1.80 | 1.94 | 1.51 |
| 2016 | 0.94 | 1.02 | -2.85 | 1.02 | -2.85 | 0.08 | -0.32 |
| 2017 | 0.55 | 1.52 | -4.05 | 1.52 | -4.05 | -0.83 | -1.68 |
| 2018 | 0.47 | 1.83 | -2.88 | 1.83 | -2.88 | 0.51 | -0.66 |
| 2019 | 1.19 | 1.52 | -0.80 | 1.52 | -0.80 | -1.30 | -1.77 |
| 2020 | 0.21 | 0.13 | -1.61 | 0.13 | -1.61 | -1.12 | -1.36 |
| 2021 | 1.71 | 2.72 | 0.14 | 2.72 | 0.14 | 0.38 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: 13% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.22% against 1.21%).
- Against the market: long side 0.45% a year (Sharpe 0.56), short side 0.76% (Sharpe 0.97; positive = its names lagged the market); long share 37%. Raw: long 2.71%, short -1.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.30% | 0.68 | 0.10 |
| mid | 46% | 0.56% | 0.99 | 0.11 |
| high | 29% | 0.35% | 0.53 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.042% | -3.4% | 344 |
| CLF@2004-01-02 | CLF | 0.021% | 1.7% | 739 |
| PCR@2004-01-02 | TPC | 0.020% | 1.6% | 839 |
| KRA@2009-12-17 | KRA | 0.019% | 1.5% | 823 |
| RDC@2004-01-02 |  | 0.018% | 1.5% | 593 |
| SSP@2004-01-02 | SSP | 0.018% | 1.5% | 694 |
| CRZO@2004-01-02 | CRZO | -0.018% | -1.5% | 657 |
| UNT@2004-01-02 | UNT | 0.017% | 1.4% | 629 |
| TSLA@2010-06-29 | TSLA | 0.016% | 1.3% | 779 |
| CVNA@2017-04-28 | CVNA | 0.016% | 1.3% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | SM@2004-01-02 | SM | -0.00191 | -61.3% | 0.1169% | 1.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00170 | 65.2% | 0.1109% | 0.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00127 | -84.5% | -0.1075% | -0.9% | yes |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00133 | 71.6% | 0.0952% | 0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00093 | 99.8% | 0.0927% | 0.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00120 | 76.2% | 0.0912% | 0.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00140 | -64.1% | 0.0900% | 0.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00094 | 91.1% | -0.0855% | -0.7% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00107 | 78.7% | -0.0840% | -0.7% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00223 | 37.3% | 0.0831% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.61 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **42,576**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
