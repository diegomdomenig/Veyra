# dx_gov_distress_score

Minus a severity-weighted, exponentially decayed (half-life w/2, cut after 1,008 sessions) count of warning filings (non-reliance 3, delisting notice 2, debt acceleration 2, late filing 2, auditor change 1, impairment 1, amended report 0.5), active when at least two distinct types fired in the last w sessions [w=252, rank].

Family D, catalogue idea EV1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.83 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.92 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -100% / 32% / -25% |
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.61 |
| IC t-stat (Newey-West, 10 lags) | -2.00 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0071 / -2.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 1.86% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 2.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.84 | **0.83** | 0.04 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.75 | 0.72 | 0.05 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | -0.16 | 0.10 | -0.01 | -0.20 | 0.02 | 0.03 | 0.05 | 0.12 | -0.09 | -0.08 | 0.01 | -0.04 | 0.01 | 0.09 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.50 | 0.75 | 1.61% | 0.57% | 4.5% |
| 2 | 0.55 | 0.76 | 1.75% | 0.44% | 3.5% |
| 5 | 0.57 | 0.78 | 1.81% | 0.40% | 3.2% |
| 10 | 0.57 | 0.77 | 1.80% | 0.38% | 3.0% |
| 20 | 0.59 | 0.79 | 1.82% | 0.36% | 2.8% |
| 40 | 0.63 | 0.83 | 1.88% | 0.34% | 2.7% |
| 60 | 0.64 | 0.84 | 1.86% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.37 | -0.34 | -0.35 | -0.35 | -0.33 | -0.33 | -0.32 | -0.30 | -0.32 | -0.31 | -0.28 | -0.28 | -0.31 | -0.31 | -0.31 | -0.29 | -0.31 | -0.30 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.20 | -1.06 | -1.29 | -1.04 | -1.36 | -1.06 | -1.29 |
| 2013 | -0.21 | 1.56 | 1.26 | 1.17 | 0.80 | 1.56 | 1.26 |
| 2014 | -0.74 | 0.66 | 0.41 | 1.50 | 1.20 | 0.66 | 0.41 |
| 2015 | -0.48 | 0.89 | 0.63 | 0.44 | 0.12 | 0.89 | 0.63 |
| 2016 | 0.34 | 1.22 | 0.96 | 0.56 | 0.25 | 1.22 | 0.96 |
| 2017 | -0.16 | 2.27 | 2.04 | 1.83 | 1.53 | 2.27 | 2.04 |
| 2018 | 0.35 | 3.82 | 3.60 | 3.46 | 3.18 | 3.82 | 3.60 |
| 2019 | 0.12 | 0.60 | 0.39 | 0.88 | 0.61 | 0.60 | 0.39 |
| 2020 | 0.25 | 0.30 | 0.11 | 0.04 | -0.18 | 0.30 | 0.11 |
| 2021 | -1.88 | 0.01 | -0.12 | 0.00 | -0.17 | 0.01 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.84

- Top 1% of name-days: -100% of the gross P&L (32% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.54% against 2.44%).
- Against the market: long side 0.30% a year (Sharpe 0.18), short side 2.09% (Sharpe 0.60; positive = its names lagged the market); long share 13%. Raw: long 8.17%, short -5.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.56% | 0.87 | 0.40 |
| mid | 23% | 0.57% | 0.33 | 0.33 |
| high | 13% | 0.31% | 0.18 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.216% | 8.9% | 1929 |
| NVAX@2004-01-02 | NVAX | -0.202% | -8.3% | 985 |
| HIBB@2004-01-02 | HIBB | -0.170% | -6.9% | 2517 |
| MARA@2014-07-28 | MARA | -0.168% | -6.9% | 251 |
| BE@2018-07-25 | BE | -0.158% | -6.5% | 547 |
| AVII@2004-01-02 | SRPT | -0.108% | -4.4% | 2328 |
| ITMN@2004-01-02 |  | -0.104% | -4.3% | 691 |
| CSC@2004-01-02 |  | -0.103% | -4.2% | 1340 |
| XON@2013-08-08 |  | 0.099% | 4.1% | 1343 |
| MDXG@2013-04-25 | MDXG | 0.096% | 3.9% | 964 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00682 | 199.7% | -1.3617% | -5.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00521 | 170.8% | -0.8893% | -3.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00878 | 72.5% | -0.6369% | -2.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00672 | 85.8% | -0.5763% | -2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00360 | 145.0% | -0.5212% | -2.1% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.00988 | 46.8% | -0.4622% | -1.9% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00712 | -62.3% | 0.4440% | 1.8% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00680 | -64.1% | 0.4354% | 1.8% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.01050 | -41.2% | 0.4323% | 1.8% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | -0.00923 | 46.2% | -0.4259% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: -128% of the gross P&L (36% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.43% against 2.43%).
- Against the market: long side 0.27% a year (Sharpe 0.16), short side 2.11% (Sharpe 0.56; positive = its names lagged the market); long share 11%. Raw: long 8.16%, short -5.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.61% | 0.83 | 0.40 |
| mid | 27% | 0.66% | 0.34 | 0.33 |
| high | 7% | 0.16% | 0.08 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.255% | -10.5% | 547 |
| UNT@2004-01-02 | UNT | 0.197% | 8.1% | 1929 |
| MDP@2004-01-02 |  | 0.186% | 7.7% | 2498 |
| DXPE@2004-01-02 | DXPE | -0.181% | -7.4% | 2161 |
| SAVE@2011-05-26 | SAVE | -0.168% | -6.9% | 2412 |
| MARA@2014-07-28 | MARA | -0.157% | -6.5% | 251 |
| NVAX@2004-01-02 | NVAX | -0.154% | -6.3% | 985 |
| SOLR@2008-07-24 |  | 0.147% | 6.0% | 495 |
| PLT@2004-01-02 | POLY | -0.143% | -5.9% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.143% | 5.9% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00604 | 199.7% | -1.2058% | -5.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00613 | 170.8% | -1.0466% | -4.3% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00981 | -64.1% | 0.6281% | 2.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00657 | -92.8% | 0.6096% | 2.5% | yes |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00835 | 72.5% | -0.6058% | -2.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00675 | 85.8% | -0.5793% | -2.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00806 | 64.9% | -0.5226% | -2.2% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00832 | -62.3% | 0.5184% | 2.1% |  |
| 2019-08-01 | PS@2018-05-17 | PS | -0.01292 | -39.5% | 0.5105% | 2.1% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.01210 | -41.8% | 0.5052% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.36 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **63,625**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
