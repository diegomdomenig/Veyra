# r2_an14_rc_valuation_vs_fundamental__f_muted

Cell F, unconfirmed by 15:30 of k (a * z1530[k] < 0.66), sign a, DECAY 21.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 13% / 24% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.23 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0066 / 2.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.70% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.54 |
| residual Sharpe after momentum and reversal | 0.54 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.60 |
| rank IC x 100 | 0.10 | 0.14 |
| IC t-stat | 2.23 | 2.92 |
| P&L t-stat, gross, unsmoothed | 1.82 | 1.77 |
| Sharpe, gross, best-net half-life | 0.50 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.54** | 0.29 | -0.15 | 0.04 |
| unsmoothed (h0) | 0.54 | 0.54 | 0.29 | -0.15 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.01 | 0.07 | 0.05 | -0.03 | 0.01 | 0.43 | -0.09 | 0.21 | 0.04 | -0.19 | -0.17 | -0.14 | -0.12 | 0.18 | 0.21 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.54 | 0.07% | 3.70% | 29.4% |
| 2 | -0.04 | 0.33 | -0.28% | 2.18% | 17.3% |
| 5 | -0.06 | 0.26 | -0.31% | 1.53% | 12.2% |
| 10 | -0.14 | 0.14 | -0.66% | 1.09% | 8.6% |
| 20 | -0.06 | 0.19 | -0.23% | 0.76% | 6.0% |
| 40 | 0.13 | 0.37 | 0.45% | 0.56% | 4.4% |
| 60 | 0.27 | 0.50 | 0.83% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.08 | 0.08 | 0.12 | 0.10 | 0.10 | 0.04 | -0.00 | -0.02 | 0.01 | 0.05 | 0.03 | 0.03 | 0.04 | 0.02 | 0.00 | -0.00 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.32 | 0.58 | 1.32 | 0.58 | 1.32 | 1.05 |
| 2013 | 0.24 | 1.03 | 0.29 | 1.03 | 0.29 | 0.33 | -0.03 |
| 2014 | -0.01 | -0.38 | -1.16 | -0.38 | -1.16 | 1.61 | 1.26 |
| 2015 | 0.33 | 3.25 | 2.72 | 3.25 | 2.72 | 1.10 | 0.83 |
| 2016 | -0.10 | -0.06 | -0.45 | -0.06 | -0.45 | -0.95 | -1.20 |
| 2017 | 0.29 | -0.26 | -0.57 | -0.26 | -0.57 | 1.11 | 0.89 |
| 2018 | 0.05 | 1.00 | 0.63 | 1.00 | 0.63 | -0.22 | -0.36 |
| 2019 | -0.13 | -0.71 | -1.31 | -0.71 | -1.31 | 0.62 | 0.35 |
| 2020 | 0.14 | -0.07 | -0.54 | -0.07 | -0.54 | -0.01 | -0.21 |
| 2021 | 0.12 | 0.36 | -0.25 | 0.36 | -0.25 | 1.01 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: 52% of the gross P&L (13% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 4.08% against 3.99%).
- Against the market: long side 2.49% a year (Sharpe 0.44), short side 1.49% (Sharpe 0.24; positive = its names lagged the market); long share 63%. Raw: long 8.90%, short -4.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.76% | 0.59 | 0.08 |
| mid | -30% | -1.21% | -0.27 | 0.22 |
| high | 86% | 3.45% | 0.59 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROSE@2006-02-13 | ROSE | -0.588% | -14.7% | 84 |
| VRX@2004-01-02 | BHC | 0.584% | 14.6% | 146 |
| PMCS@2004-01-02 | PMCS | 0.448% | 11.2% | 24 |
| RIMM@2004-01-02 | BBRY | 0.423% | 10.6% | 232 |
| SPR@2006-11-21 | SPR | 0.396% | 9.9% | 128 |
| UAUA@2006-02-02 | UAL | 0.340% | 8.5% | 124 |
| OAS@2010-06-17 | OAS | 0.327% | 8.2% | 202 |
| IPXL@2004-01-02 | IPXL | -0.325% | -8.1% | 34 |
| NUS@2004-01-02 | NUS | -0.325% | -8.1% | 18 |
| MGNX@2013-10-10 | MGNX | -0.324% | -8.1% | 45 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.08492 | -51.5% | 4.3700% | 11.0% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.06766 | 57.4% | -3.8853% | -9.7% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.10978 | 33.2% | 3.6404% | 9.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.03974 | -87.3% | 3.4708% | 8.7% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.02484 | 130.4% | -3.2393% | -8.1% |  |
| 2016-06-02 | AVII@2004-01-02 | SRPT | 0.11537 | -26.6% | -3.0715% | -7.7% |  |
| 2017-03-27 | IPXL@2004-01-02 | IPXL | -0.07585 | 37.3% | -2.8290% | -7.1% |  |
| 2020-11-09 | BIIB@2004-01-02 | BIIB | 0.08823 | -28.2% | -2.4851% | -6.2% |  |
| 2014-12-17 | REXX@2007-07-25 | REXX | 0.16826 | 13.9% | 2.3343% | 5.9% |  |
| 2012-09-24 | QSC@2004-01-02 | QCOR | -0.06174 | -36.7% | 2.2641% | 5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.03 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **89,749**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
