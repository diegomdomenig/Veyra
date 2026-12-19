# r2_fc33_accruals_at_filing__gap2_h5

__gap2 (accruals new at the 10-Q) held 5 sessions; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.85 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 20% / -9% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 2.71 |
| IC t-stat (Newey-West, 10 lags) | 4.36 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0144 / 4.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / -0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 26% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.95 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.95 |
| residual Sharpe after momentum and reversal | 0.85 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 1.06 |
| rank IC x 100 | 0.34 | 0.37 |
| IC t-stat | 4.36 | 4.27 |
| P&L t-stat, gross, unsmoothed | 2.61 | 3.14 |
| Sharpe, gross, best-net half-life | 0.42 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.82 | **0.85** | -0.02 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.79 | 0.78 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.07 | -0.17 | 0.07 | -0.03 | -0.09 | -0.18 | 0.01 | -0.21 | 0.01 | 0.12 | 0.11 | 0.11 | 0.10 | -0.17 | 0.10 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.79 | -1.34% | 2.53% | 20.1% |
| 2 | -0.37 | 0.82 | -0.53% | 1.59% | 12.7% |
| 5 | -0.54 | 0.48 | -0.80% | 1.40% | 11.1% |
| 10 | -0.35 | 0.59 | -0.53% | 1.27% | 10.1% |
| 20 | -0.18 | 0.56 | -0.30% | 1.00% | 8.0% |
| 40 | -0.00 | 0.40 | -0.01% | 0.40% | 3.2% |
| 60 | 0.04 | 0.42 | 0.07% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.26 | 0.18 | 0.05 | -0.02 | 0.10 | 0.11 | 0.05 | 0.12 | 0.04 | 0.13 | 0.13 | 0.06 | 0.01 | -0.00 | -0.01 | 0.09 | 0.11 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.66 | -0.50 | 0.91 | -0.81 | 1.08 | 0.69 |
| 2013 | 0.32 | 1.66 | -0.06 | 1.36 | -0.95 | -0.36 | -0.88 |
| 2014 | 0.21 | -0.06 | -1.23 | 0.08 | -1.57 | -0.96 | -1.37 |
| 2015 | 0.71 | 2.81 | 1.60 | 2.65 | 0.88 | 1.49 | 1.04 |
| 2016 | 0.46 | 1.06 | -0.23 | 1.40 | -0.35 | 1.01 | 0.58 |
| 2017 | 0.81 | 1.54 | 0.12 | 2.34 | 0.09 | -0.32 | -0.71 |
| 2018 | 0.42 | 0.79 | -0.49 | 0.76 | -1.29 | 1.03 | 0.68 |
| 2019 | -0.03 | -0.04 | -1.22 | -0.60 | -1.68 | 2.12 | 1.74 |
| 2020 | -0.02 | -0.09 | -1.03 | -0.57 | -1.95 | -0.81 | -1.12 |
| 2021 | 0.18 | 0.32 | -0.65 | 1.04 | -0.37 | 0.47 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.82

- Top 1% of name-days: 14% of the gross P&L (20% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.23% against 1.15%).
- Against the market: long side 0.87% a year (Sharpe 0.61), short side 0.28% (Sharpe 0.22; positive = its names lagged the market); long share 75%. Raw: long 2.65%, short -1.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.79% | 0.82 | 0.10 |
| mid | 33% | 0.38% | 0.39 | 0.10 |
| high | -1% | -0.01% | -0.01 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANF@2004-01-02 | ANF | 0.098% | 8.5% | 37 |
| CLB@2004-01-02 | CLB | 0.078% | 6.7% | 585 |
| MANH@2004-01-02 | MANH | -0.075% | -6.5% | 657 |
| FTI@2004-01-02 | FTI | -0.073% | -6.3% | 466 |
| PII@2004-01-02 | PII | -0.073% | -6.3% | 491 |
| MW@2004-01-02 | TLRD | -0.069% | -6.0% | 10 |
| NCR@2004-01-02 | NCR | 0.065% | 5.6% | 472 |
| STGS@2004-01-02 | SSI | 0.063% | 5.4% | 25 |
| CVLT@2006-09-22 | CVLT | -0.061% | -5.3% | 547 |
| MXB@2007-11-15 | MSCI | -0.061% | -5.3% | 450 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.05233 | 16.5% | 0.8646% | 7.5% |  |
| 2014-10-29 | ORB@2004-01-02 | ORB | 0.04824 | -16.8% | -0.8101% | -7.0% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.01017 | -61.9% | -0.6301% | -5.5% |  |
| 2012-11-05 | BMRN@2004-01-02 | BMRN | 0.02004 | 31.2% | 0.6245% | 5.4% |  |
| 2020-05-01 | LRCX@2004-01-02 | LRCX | -0.06703 | -7.9% | 0.5320% | 4.6% |  |
| 2018-02-09 | ESIO@2004-01-02 | ESIO | -0.05828 | 8.2% | -0.4757% | -4.1% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00556 | 69.6% | -0.3871% | -3.4% |  |
| 2016-04-04 | STGS@2004-01-02 | SSI | -0.06166 | -5.9% | 0.3646% | 3.2% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | -0.01017 | 35.7% | -0.3626% | -3.1% |  |
| 2017-09-15 | FRED@2004-01-02 | FRED | 0.03897 | 9.0% | 0.3501% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.79

- Top 1% of name-days: -12% of the gross P&L (15% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.39% against 1.25%).
- Against the market: long side 0.98% a year (Sharpe 0.70), short side 0.27% (Sharpe 0.20; positive = its names lagged the market); long share 78%. Raw: long 2.40%, short -1.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.59% | 0.53 | 0.08 |
| mid | 44% | 0.55% | 0.56 | 0.08 |
| high | 9% | 0.12% | 0.13 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATNX@2017-06-14 | ATNX | -0.105% | -8.3% | 10 |
| KPTI@2013-11-06 | KPTI | -0.064% | -5.1% | 22 |
| NCR@2004-01-02 | NCR | 0.063% | 5.1% | 164 |
| PII@2004-01-02 | PII | -0.063% | -5.1% | 120 |
| CLB@2004-01-02 | CLB | 0.063% | 5.0% | 123 |
| CVLT@2006-09-22 | CVLT | -0.061% | -4.9% | 140 |
| TGI@2004-01-02 | TGI | 0.061% | 4.9% | 53 |
| MANH@2004-01-02 | MANH | -0.060% | -4.8% | 140 |
| AA@2004-01-02 | HWM | 0.058% | 4.6% | 134 |
| MXB@2007-11-15 | MSCI | -0.058% | -4.6% | 150 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-19 | ATNX@2017-06-14 | ATNX | -0.03450 | 35.7% | -1.2303% | -9.8% |  |
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.05233 | 16.5% | 0.8646% | 6.9% |  |
| 2014-10-29 | ORB@2004-01-02 | ORB | 0.04824 | -16.8% | -0.8101% | -6.5% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00828 | 69.6% | -0.5769% | -4.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00923 | -61.9% | -0.5716% | -4.6% |  |
| 2020-05-01 | LRCX@2004-01-02 | LRCX | -0.06703 | -7.9% | 0.5320% | 4.2% |  |
| 2012-11-05 | BMRN@2004-01-02 | BMRN | 0.01658 | 31.2% | 0.5168% | 4.1% |  |
| 2018-02-09 | ESIO@2004-01-02 | ESIO | -0.05828 | 8.2% | -0.4757% | -3.8% |  |
| 2021-11-17 | PTIE@2004-01-02 | SAVA | -0.01904 | -23.7% | 0.4512% | 3.6% |  |
| 2016-04-04 | STGS@2004-01-02 | SSI | -0.06166 | -5.9% | 0.3646% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.24 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **81,797**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
