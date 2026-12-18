# r2_fc10_cash_vs_accrual_growth__h1_n50

The main score on the first session after the 10-Q only, on sessions with at least 50 such names.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.18** |
| Sharpe, gross, unsmoothed | 2.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.22 / 2.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.27 / 2.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0392 |
| IC information ratio, annualised | 7.30 |
| IC t-stat (Newey-West, 10 lags) | 9.75 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0392 / 9.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 1% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.18 | 1.96 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.18 | 1.96 |
| residual Sharpe after momentum and reversal | 2.22 | 1.98 |
| Sharpe, gross, returns clipped at ±30% | 2.27 | 2.05 |
| rank IC x 100 | 3.92 | 3.76 |
| IC t-stat | 9.75 | 8.59 |
| P&L t-stat, gross, unsmoothed | 5.61 | 5.38 |
| Sharpe, gross, best-net half-life | 0.64 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.18 | **2.22** | 0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 2.18 | 2.22 | 0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.00 | -0.04 | 0.06 | -0.03 | -0.05 | 0.06 | 0.09 | -0.02 | 0.00 | 0.00 | -0.03 | -0.04 | -0.04 | 0.03 | 0.03 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 2.18 | -0.39% | 3.85% | 30.5% |
| 2 | -0.09 | 1.48 | -0.12% | 2.05% | 16.2% |
| 5 | -0.09 | 1.42 | -0.12% | 2.01% | 16.0% |
| 10 | -1.03 | 0.46 | -1.50% | 2.05% | 16.3% |
| 20 | -0.59 | 0.77 | -0.96% | 2.02% | 16.0% |
| 40 | 0.19 | 0.65 | 0.31% | 0.54% | 4.3% |
| 60 | 0.20 | 0.64 | 0.34% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 3.92 | 1.24 | 0.85 | 0.71 | 0.71 | 0.65 | 0.11 | 0.76 | 0.28 | 0.52 | 1.21 | 0.05 | -0.18 | -0.40 | 0.13 | -0.08 | 0.98 | 0.01 | -0.40 | -0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.30 | 1.88 | -0.39 | 1.88 | -0.39 | 1.08 | 0.75 |
| 2013 | 2.55 | 1.35 | -1.09 | 1.35 | -1.09 | 0.31 | -0.32 |
| 2014 | 3.14 | 2.44 | -0.36 | 2.44 | -0.36 | 0.08 | -0.45 |
| 2015 | 3.94 | 1.32 | -1.00 | 1.32 | -1.00 | 2.84 | 2.28 |
| 2016 | 5.60 | 2.21 | -0.16 | 2.21 | -0.16 | 0.41 | -0.13 |
| 2017 | 5.49 | 3.30 | 0.37 | 3.30 | 0.37 | 1.65 | 1.18 |
| 2018 | 6.19 | 3.56 | 1.04 | 3.56 | 1.04 | 0.62 | 0.16 |
| 2019 | 2.04 | 1.23 | -1.77 | 1.23 | -1.77 | 1.20 | 0.76 |
| 2020 | 3.03 | 2.21 | 0.37 | 2.21 | 0.37 | -2.38 | -2.75 |
| 2021 | 3.83 | 2.56 | 0.31 | 2.56 | 0.31 | 2.05 | 1.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.18

- Top 1% of name-days: 15% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 2.27 (return a year 3.57% against 3.49%).
- Against the market: long side 2.08% a year (Sharpe 1.66), short side 1.42% (Sharpe 1.04; positive = its names lagged the market); long share 60%. Raw: long 2.98%, short 0.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.50% | 1.34 | 0.05 |
| mid | 28% | 0.97% | 1.02 | 0.05 |
| high | 29% | 1.02% | 1.16 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VNDA@2006-04-12 | VNDA | -0.100% | -2.9% | 29 |
| ORB@2004-01-02 | ORB | 0.088% | 2.5% | 9 |
| DAN@2008-02-01 | DAN | -0.074% | -2.1% | 23 |
| CLR@2007-05-15 | CLR | -0.073% | -2.1% | 34 |
| EPZM@2013-05-31 | EPZM | 0.068% | 1.9% | 22 |
| MGNX@2013-10-10 | MGNX | 0.065% | 1.9% | 25 |
| VECO@2004-01-02 | VECO | 0.058% | 1.7% | 32 |
| DXCM@2005-04-14 | DXCM | 0.056% | 1.6% | 30 |
| AVII@2004-01-02 | SRPT | -0.053% | -1.5% | 34 |
| GOGO@2013-06-21 | GOGO | 0.053% | 1.5% | 17 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00910 | 95.9% | -0.8734% | -2.5% |  |
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.05083 | 16.5% | 0.8398% | 2.4% |  |
| 2018-05-08 | GOGO@2013-06-21 | GOGO | -0.01410 | -35.7% | 0.5028% | 1.4% |  |
| 2015-08-12 | ENV@2010-07-29 | ENV | -0.02014 | 21.8% | -0.4394% | -1.3% |  |
| 2020-05-07 | CAP@2007-05-16 | CAI | 0.02094 | 20.7% | 0.4335% | 1.2% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00541 | -69.3% | -0.3749% | -1.1% |  |
| 2013-08-07 | ADVS@2004-01-02 | ADVS | 0.04516 | -8.2% | -0.3714% | -1.1% |  |
| 2020-05-06 | AWR@2004-01-02 | AWR | -0.07572 | -4.8% | 0.3672% | 1.1% |  |
| 2016-08-04 | RYAM@2014-06-30 | RYAM | 0.01982 | -18.4% | -0.3655% | -1.0% |  |
| 2018-10-30 | FSLR@2006-11-17 | FSLR | -0.04643 | 7.8% | -0.3604% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 5.11 | 4.29 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **50,080**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
