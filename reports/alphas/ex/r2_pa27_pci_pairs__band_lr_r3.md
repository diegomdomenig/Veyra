# r2_pa27_pci_pairs__band_lr_r3

__band_lr with the R2_MR floor at 0.3.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.61** |
| Sharpe, gross, unsmoothed | 1.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.53 / 1.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.63 / 1.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 14% / 33% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.83 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.01 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.05 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / -0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 20% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.61 | 1.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.61 | 1.50 |
| residual Sharpe after momentum and reversal | 1.53 | 1.42 |
| Sharpe, gross, returns clipped at ±30% | 1.63 | 1.50 |
| rank IC x 100 | 0.25 | 0.22 |
| IC t-stat | 1.83 | 1.46 |
| P&L t-stat, gross, unsmoothed | 4.01 | 3.99 |
| Sharpe, gross, best-net half-life | 0.47 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.09 |
| best-net half-life | 40 | 40 |
| style R² | 0.41 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.61 | **1.53** | -0.09 | 0.27 | 0.25 |
| unsmoothed (h0) | 1.61 | 1.53 | -0.09 | 0.27 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.19 | -0.14 | -0.01 | 0.01 | 0.08 | -0.57 | -0.03 | -0.24 | -0.22 | 0.25 | 0.28 | 0.21 | 0.24 | -0.21 | 0.41 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | 1.61 | -2.33% | 5.66% | 44.9% |
| 2 | -0.10 | 1.34 | -0.21% | 2.83% | 22.4% |
| 5 | -0.05 | 1.05 | -0.11% | 2.08% | 16.5% |
| 10 | -0.24 | 0.70 | -0.49% | 1.69% | 13.4% |
| 20 | -0.07 | 0.61 | -0.15% | 1.18% | 9.4% |
| 40 | -0.03 | 0.47 | -0.07% | 0.83% | 6.6% |
| 60 | -0.19 | 0.23 | -0.42% | 0.69% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.13 | -0.01 | -0.05 | 0.02 | -0.08 | -0.11 | -0.01 | -0.02 | 0.01 | 0.05 | 0.04 | 0.03 | -0.13 | -0.09 | -0.11 | -0.08 | -0.04 | -0.21 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.82 | 4.46 | 0.55 | 4.46 | 0.55 | 2.35 | 1.83 |
| 2013 | 0.34 | 2.01 | -2.41 | 2.01 | -2.41 | 0.19 | -0.67 |
| 2014 | 0.21 | -0.34 | -3.79 | -0.34 | -3.79 | -1.22 | -1.97 |
| 2015 | -0.15 | 0.62 | -2.32 | 0.62 | -2.32 | -1.67 | -2.31 |
| 2016 | -0.04 | 1.28 | -1.55 | 1.28 | -1.55 | 1.52 | 0.91 |
| 2017 | 0.81 | 2.05 | -0.86 | 2.05 | -0.86 | 0.47 | -0.23 |
| 2018 | -0.26 | 0.29 | -2.77 | 0.29 | -2.77 | 0.09 | -0.66 |
| 2019 | -0.13 | -0.20 | -3.22 | -0.20 | -3.22 | 0.49 | -0.01 |
| 2020 | 0.69 | 4.00 | 2.46 | 4.00 | 2.46 | 0.98 | 0.70 |
| 2021 | 0.25 | 1.22 | -1.26 | 1.22 | -1.26 | 0.60 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.61

- Top 1% of name-days: 50% of the gross P&L (14% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 1.63 (return a year 3.53% against 3.58%).
- Against the market: long side 2.20% a year (Sharpe 0.85), short side 1.38% (Sharpe 0.52; positive = its names lagged the market); long share 62%. Raw: long 10.08%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.22% | 0.92 | 0.30 |
| mid | 27% | 0.96% | 0.67 | 0.32 |
| high | 39% | 1.39% | 1.06 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICHR@2016-12-09 | ICHR | 0.190% | 5.3% | 471 |
| MRTN@2004-01-02 | MRTN | 0.186% | 5.2% | 630 |
| INSM@2004-01-02 | INSM | 0.127% | 3.6% | 670 |
| CRC@2014-12-01 | CRC | 0.121% | 3.4% | 223 |
| BAS@2005-12-09 | BAS | 0.120% | 3.4% | 518 |
| CSFL@2004-01-02 |  | 0.108% | 3.0% | 676 |
| ATU@2004-01-02 | EPAC | 0.099% | 2.8% | 798 |
| CPK@2004-01-02 | CPK | 0.083% | 2.3% | 1567 |
| RF@2004-01-02 | RF | 0.081% | 2.3% | 1789 |
| NBL@2004-01-02 |  | 0.080% | 2.3% | 1029 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-25 | ICHR@2016-12-09 | ICHR | 0.06038 | 17.1% | 1.0304% | 2.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00814 | 119.6% | 0.9738% | 2.7% |  |
| 2020-03-27 | SANM@2004-01-02 | SANM | -0.06473 | -9.1% | 0.5880% | 1.6% |  |
| 2020-04-06 | PCTY@2014-03-19 | PCTY | 0.04891 | 11.3% | 0.5518% | 1.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00560 | 92.6% | -0.5189% | -1.5% |  |
| 2020-03-24 | SO@2004-01-02 | SO | -0.03860 | 13.4% | -0.5188% | -1.5% |  |
| 2020-03-26 | CDN@2004-01-02 | CDNS | -0.05479 | 9.1% | -0.4992% | -1.4% |  |
| 2020-03-25 | AIMC@2006-12-15 | AIMC | -0.03505 | 14.0% | -0.4922% | -1.4% |  |
| 2020-03-27 | SLAB@2004-01-02 | SLAB | 0.06376 | -7.7% | -0.4880% | -1.4% |  |
| 2020-04-06 | QRVO@2015-01-02 | QRVO | 0.03661 | 12.5% | 0.4571% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.05 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **69,862**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
