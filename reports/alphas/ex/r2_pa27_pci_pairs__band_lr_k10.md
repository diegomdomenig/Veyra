# r2_pa27_pci_pairs__band_lr_k10

__band_lr with each stock's 10 best pairs.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.59** |
| Sharpe, gross, unsmoothed | 1.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.50 / 1.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.61 / 1.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 14% / 29% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.98 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.08 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / -0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 20% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.59 | 1.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.59 | 1.49 |
| residual Sharpe after momentum and reversal | 1.50 | 1.40 |
| Sharpe, gross, returns clipped at ±30% | 1.61 | 1.49 |
| rank IC x 100 | 0.25 | 0.21 |
| IC t-stat | 1.82 | 1.44 |
| P&L t-stat, gross, unsmoothed | 3.98 | 3.97 |
| Sharpe, gross, best-net half-life | 0.47 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.10 |
| best-net half-life | 40 | 40 |
| style R² | 0.42 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.59 | **1.50** | -0.09 | 0.27 | 0.25 |
| unsmoothed (h0) | 1.59 | 1.50 | -0.09 | 0.27 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.19 | -0.14 | -0.01 | 0.02 | 0.08 | -0.57 | -0.03 | -0.24 | -0.22 | 0.25 | 0.28 | 0.21 | 0.24 | -0.21 | 0.42 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 1.59 | -2.39% | 5.68% | 45.1% |
| 2 | -0.10 | 1.33 | -0.22% | 2.83% | 22.5% |
| 5 | -0.06 | 1.05 | -0.12% | 2.09% | 16.6% |
| 10 | -0.23 | 0.71 | -0.47% | 1.69% | 13.4% |
| 20 | -0.06 | 0.62 | -0.13% | 1.18% | 9.4% |
| 40 | -0.03 | 0.47 | -0.06% | 0.83% | 6.6% |
| 60 | -0.18 | 0.24 | -0.40% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.13 | -0.01 | -0.05 | 0.02 | -0.07 | -0.10 | 0.00 | -0.01 | 0.02 | 0.06 | 0.05 | 0.04 | -0.13 | -0.09 | -0.11 | -0.08 | -0.04 | -0.22 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.81 | 4.42 | 0.46 | 4.42 | 0.46 | 2.36 | 1.83 |
| 2013 | 0.36 | 2.02 | -2.40 | 2.02 | -2.40 | 0.20 | -0.66 |
| 2014 | 0.22 | -0.33 | -3.78 | -0.33 | -3.78 | -1.22 | -1.97 |
| 2015 | -0.16 | 0.61 | -2.33 | 0.61 | -2.33 | -1.68 | -2.33 |
| 2016 | -0.04 | 1.30 | -1.53 | 1.30 | -1.53 | 1.52 | 0.91 |
| 2017 | 0.81 | 2.04 | -0.88 | 2.04 | -0.88 | 0.47 | -0.23 |
| 2018 | -0.26 | 0.26 | -2.81 | 0.26 | -2.81 | 0.09 | -0.66 |
| 2019 | -0.12 | -0.29 | -3.30 | -0.29 | -3.30 | 0.47 | -0.04 |
| 2020 | 0.67 | 3.98 | 2.43 | 3.98 | 2.43 | 1.00 | 0.72 |
| 2021 | 0.23 | 1.19 | -1.28 | 1.19 | -1.28 | 0.65 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.59

- Top 1% of name-days: 50% of the gross P&L (14% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 1.61 (return a year 3.49% against 3.53%).
- Against the market: long side 2.17% a year (Sharpe 0.84), short side 1.37% (Sharpe 0.52; positive = its names lagged the market); long share 61%. Raw: long 10.05%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.23% | 0.93 | 0.30 |
| mid | 27% | 0.95% | 0.66 | 0.32 |
| high | 38% | 1.35% | 1.03 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICHR@2016-12-09 | ICHR | 0.187% | 5.3% | 471 |
| MRTN@2004-01-02 | MRTN | 0.186% | 5.3% | 630 |
| INSM@2004-01-02 | INSM | 0.127% | 3.6% | 670 |
| CRC@2014-12-01 | CRC | 0.120% | 3.4% | 223 |
| BAS@2005-12-09 | BAS | 0.118% | 3.3% | 518 |
| CSFL@2004-01-02 |  | 0.112% | 3.2% | 676 |
| ATU@2004-01-02 | EPAC | 0.098% | 2.8% | 798 |
| CPK@2004-01-02 | CPK | 0.085% | 2.4% | 1567 |
| WAL@2005-06-30 | WAL | -0.083% | -2.3% | 2090 |
| NBL@2004-01-02 |  | 0.082% | 2.3% | 1029 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-25 | ICHR@2016-12-09 | ICHR | 0.06038 | 17.1% | 1.0304% | 2.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00814 | 119.6% | 0.9739% | 2.8% |  |
| 2020-03-27 | SANM@2004-01-02 | SANM | -0.06473 | -9.1% | 0.5880% | 1.7% |  |
| 2020-04-06 | PCTY@2014-03-19 | PCTY | 0.04891 | 11.3% | 0.5518% | 1.6% |  |
| 2020-03-24 | SO@2004-01-02 | SO | -0.03860 | 13.4% | -0.5188% | -1.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00552 | 92.6% | -0.5116% | -1.4% |  |
| 2020-03-26 | CDN@2004-01-02 | CDNS | -0.05479 | 9.1% | -0.4992% | -1.4% |  |
| 2020-03-25 | AIMC@2006-12-15 | AIMC | -0.03505 | 14.0% | -0.4922% | -1.4% |  |
| 2020-03-27 | SLAB@2004-01-02 | SLAB | 0.06376 | -7.7% | -0.4880% | -1.4% |  |
| 2020-04-06 | QRVO@2015-01-02 | QRVO | 0.03661 | 12.5% | 0.4571% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.05 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **69,722**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
