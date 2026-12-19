# r2_sh77_short_constraint_index__c3_small

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; component 3 alone (rebuilt threshold flag), the less liquid half only (gated; rank: two groups).

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.71 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.65 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 39% / 10% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.39 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 3.68% |
| daily turnover | 4.8% |
| cost-model cost a year | 3.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 4.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.89 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.67 | 0.42 |
| residual Sharpe after momentum and reversal | 0.71 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.84 |
| rank IC x 100 | -0.16 | -0.11 |
| IC t-stat | -1.39 | -0.84 |
| P&L t-stat, gross, unsmoothed | 2.15 | 1.36 |
| Sharpe, gross, best-net half-life | 0.72 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.79 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.72 | **0.71** | 0.06 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.67 | 0.67 | 0.08 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | -0.05 | -0.07 | 0.09 | -0.13 | 0.02 | -0.02 | -0.01 | 0.04 | 0.00 | 0.02 | 0.06 | 0.00 | 0.02 | 0.04 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.67 | 0.96% | 5.37% | 42.6% |
| 2 | 0.28 | 0.68 | 2.36% | 3.09% | 24.5% |
| 5 | 0.36 | 0.65 | 2.78% | 1.99% | 15.8% |
| 10 | 0.44 | 0.66 | 3.24% | 1.33% | 10.6% |
| 20 | 0.52 | 0.69 | 3.56% | 0.91% | 7.2% |
| 40 | 0.57 | 0.72 | 3.69% | 0.68% | 5.4% |
| 60 | 0.59 | 0.72 | 3.68% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.25 | -0.15 | -0.23 | -0.23 | -0.11 | -0.05 | -0.13 | -0.19 | -0.23 | -0.19 | -0.24 | -0.29 | -0.33 | -0.28 | -0.14 | -0.18 | -0.17 | -0.18 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.57 | 2.23 | 2.12 | 2.46 | 1.93 | 2.23 | 2.12 |
| 2013 | -0.39 | 1.65 | 1.55 | -0.02 | -0.49 | 1.65 | 1.55 |
| 2014 | -0.31 | 1.64 | 1.49 | 1.62 | 0.97 | 1.64 | 1.49 |
| 2015 | -0.03 | 0.20 | 0.03 | -0.13 | -0.90 | 0.20 | 0.03 |
| 2016 | -0.14 | 0.67 | 0.53 | -0.13 | -0.74 | 0.67 | 0.53 |
| 2017 | 0.42 | 0.02 | -0.16 | 0.36 | -0.41 | 0.02 | -0.16 |
| 2018 | -0.16 | -0.37 | -0.51 | 0.91 | 0.42 | -0.37 | -0.51 |
| 2019 | -0.16 | 0.61 | 0.49 | 1.19 | 0.65 | 0.61 | 0.49 |
| 2020 | -0.06 | -0.41 | -0.55 | 0.55 | 0.03 | -0.41 | -0.55 |
| 2021 | -0.16 | 0.39 | 0.23 | 0.12 | -0.43 | 0.39 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.72

- Top 1% of name-days: 65% of the gross P&L (39% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 3.85% against 4.54%).
- Against the market: long side 0.52% a year (Sharpe 0.19), short side 4.02% (Sharpe 0.64; positive = its names lagged the market); long share 11%. Raw: long 8.37%, short -3.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.93% | 0.37 | 0.46 |
| mid | 55% | 2.50% | 0.55 | 0.51 |
| high | 2% | 0.11% | 0.19 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGY@2004-01-02 | SGY | 0.712% | 15.7% | 814 |
| BVSN@2004-01-02 | BVSN | 0.591% | 13.0% | 230 |
| CLN@2004-01-02 | CLSN | 0.579% | 12.8% | 20 |
| EB@2018-09-20 | EB | -0.497% | -11.0% | 567 |
| SKUL@2011-07-20 | SKUL | 0.454% | 10.0% | 817 |
| STRP@2013-08-01 |  | -0.450% | -9.9% | 564 |
| USNA@2004-01-02 | USNA | -0.448% | -9.9% | 2517 |
| KNDI@2008-03-18 | KNDI | -0.436% | -9.6% | 954 |
| NVTL@2004-01-02 | INSG | -0.398% | -8.8% | 482 |
| XONE@2013-02-07 |  | 0.339% | 7.5% | 1121 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.06363 | -81.2% | 5.1650% | 11.4% | yes |
| 2016-10-21 | SGY@2004-01-02 | SGY | -0.07707 | -35.0% | 2.6962% | 5.9% |  |
| 2020-11-09 | EB@2018-09-20 | EB | -0.07895 | 32.2% | -2.5432% | -5.6% |  |
| 2020-03-17 | NVTL@2004-01-02 | INSG | -0.11346 | 20.3% | -2.3086% | -5.1% |  |
| 2020-07-13 | HIIQ@2013-02-08 | BFYT | -0.05453 | 37.7% | -2.0550% | -4.5% |  |
| 2020-03-12 | NVTL@2004-01-02 | INSG | -0.12449 | -16.4% | 2.0454% | 4.5% |  |
| 2020-03-13 | NVTL@2004-01-02 | INSG | -0.11967 | 17.0% | -2.0332% | -4.5% |  |
| 2016-10-24 | SGY@2004-01-02 | SGY | -0.07752 | -22.7% | 1.7596% | 3.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.01486 | 114.4% | 1.6998% | 3.7% |  |
| 2014-04-17 | LIVE@2008-02-01 | LIVE | -0.07018 | 23.6% | -1.6541% | -3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 82% of the gross P&L (49% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 5.68% against 6.57%).
- Against the market: long side -0.13% a year (Sharpe -0.03), short side 6.76% (Sharpe 0.72; positive = its names lagged the market); long share -2%. Raw: long 6.85%, short -0.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 3.05% | 0.41 | 0.50 |
| mid | 54% | 3.58% | 0.47 | 0.45 |
| high | -1% | -0.06% | -0.11 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGY@2004-01-02 | SGY | 1.125% | 17.1% | 574 |
| REGI@2012-01-19 | REGI | 0.993% | 15.1% | 1730 |
| RBCN@2007-11-16 | RBCN | -0.954% | -14.5% | 676 |
| NVTL@2004-01-02 | INSG | 0.806% | 12.3% | 251 |
| GSHD@2018-04-27 | GSHD | -0.717% | -10.9% | 554 |
| ASPS@2009-08-10 | ASPS | -0.664% | -10.1% | 1854 |
| WLT@2004-01-02 | WLT | 0.638% | 9.7% | 42 |
| DRNA@2014-01-30 | DRNA | 0.572% | 8.7% | 667 |
| HIIQ@2013-02-08 |  | 0.553% | 8.4% | 603 |
| KNDI@2008-03-18 | KNDI | -0.552% | -8.4% | 737 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-13 | FUV@2017-09-21 | FUV | -0.24264 | -20.6% | 4.9867% | 7.6% |  |
| 2018-10-18 | MJES@2005-01-26 | PTE | -0.27606 | -17.1% | 4.7082% | 7.2% |  |
| 2021-02-24 | ACMR@2017-11-03 | ACMR | -0.23975 | 19.2% | -4.6134% | -7.0% |  |
| 2016-10-21 | SGY@2004-01-02 | SGY | -0.12960 | -35.0% | 4.5341% | 6.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.05576 | -81.2% | 4.5263% | 6.9% | yes |
| 2017-07-25 | ASPS@2009-08-10 | ASPS | -0.28288 | 14.9% | -4.2060% | -6.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.05939 | 70.5% | 4.1897% | 6.4% |  |
| 2020-11-09 | EB@2018-09-20 | EB | -0.12791 | 32.2% | -4.1204% | -6.3% |  |
| 2013-10-25 | REGI@2012-01-19 | REGI | -0.29164 | -13.6% | 3.9759% | 6.1% |  |
| 2021-02-25 | ACMR@2017-11-03 | ACMR | -0.24037 | -14.8% | 3.5546% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.26 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **77,282**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
