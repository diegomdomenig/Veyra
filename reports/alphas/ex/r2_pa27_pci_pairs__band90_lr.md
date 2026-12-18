# r2_pa27_pci_pairs__band90_lr

__band_lr with R2_MR < 0.9.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.44** |
| Sharpe, gross, unsmoothed | 1.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.31 / 1.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.41 / 1.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 14% / 31% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.58 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.58 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.23 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 7.0% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / -0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 17% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.44 | 1.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.44 | 1.42 |
| residual Sharpe after momentum and reversal | 1.31 | 1.31 |
| Sharpe, gross, returns clipped at ±30% | 1.41 | 1.38 |
| rank IC x 100 | 0.22 | 0.23 |
| IC t-stat | 1.58 | 1.51 |
| P&L t-stat, gross, unsmoothed | 3.58 | 3.79 |
| Sharpe, gross, best-net half-life | 0.44 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.37 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.44 | **1.31** | -0.08 | 0.28 | 0.22 |
| unsmoothed (h0) | 1.44 | 1.31 | -0.08 | 0.28 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.19 | -0.12 | 0.01 | 0.01 | 0.06 | -0.52 | -0.03 | -0.21 | -0.22 | 0.24 | 0.27 | 0.21 | 0.22 | -0.21 | 0.37 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | 1.44 | -2.90% | 6.06% | 48.1% |
| 2 | -0.25 | 1.21 | -0.56% | 3.04% | 24.1% |
| 5 | -0.12 | 1.03 | -0.26% | 2.24% | 17.8% |
| 10 | -0.29 | 0.71 | -0.59% | 1.82% | 14.4% |
| 20 | -0.20 | 0.53 | -0.41% | 1.27% | 10.1% |
| 40 | -0.09 | 0.44 | -0.19% | 0.89% | 7.0% |
| 60 | -0.30 | 0.15 | -0.65% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.11 | -0.02 | -0.03 | 0.04 | 0.01 | -0.04 | 0.07 | 0.08 | 0.04 | 0.04 | 0.04 | 0.02 | -0.11 | -0.08 | -0.09 | -0.13 | -0.05 | -0.20 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.91 | 4.32 | 0.11 | 4.32 | 0.11 | 3.19 | 2.60 |
| 2013 | 0.14 | 0.82 | -3.68 | 0.82 | -3.68 | 0.29 | -0.52 |
| 2014 | 0.08 | -0.70 | -4.20 | -0.70 | -4.20 | -1.75 | -2.48 |
| 2015 | 0.15 | 0.49 | -2.50 | 0.49 | -2.50 | -1.42 | -2.03 |
| 2016 | -0.07 | 1.22 | -1.51 | 1.22 | -1.51 | 1.62 | 1.00 |
| 2017 | 0.96 | 2.52 | -0.57 | 2.52 | -0.57 | 0.23 | -0.52 |
| 2018 | -0.53 | -0.33 | -3.22 | -0.33 | -3.22 | -0.77 | -1.50 |
| 2019 | -0.19 | -0.61 | -3.66 | -0.61 | -3.66 | 0.09 | -0.43 |
| 2020 | 0.50 | 3.89 | 2.38 | 3.89 | 2.38 | 1.60 | 1.29 |
| 2021 | 0.29 | 1.65 | -0.95 | 1.65 | -0.95 | 0.19 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.44

- Top 1% of name-days: 50% of the gross P&L (14% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 1.41 (return a year 3.26% against 3.42%).
- Against the market: long side 2.48% a year (Sharpe 0.90), short side 0.94% (Sharpe 0.35; positive = its names lagged the market); long share 72%. Raw: long 10.36%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.77% | 0.53 | 0.30 |
| mid | 40% | 1.35% | 0.86 | 0.32 |
| high | 38% | 1.30% | 0.93 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRTN@2004-01-02 | MRTN | 0.274% | 8.0% | 567 |
| ICHR@2016-12-09 | ICHR | 0.226% | 6.6% | 411 |
| CRC@2014-12-01 | CRC | 0.161% | 4.7% | 160 |
| INSM@2004-01-02 | INSM | 0.132% | 3.9% | 588 |
| TKR@2004-01-02 | TKR | 0.129% | 3.8% | 782 |
| BAS@2005-12-09 | BAS | 0.121% | 3.6% | 439 |
| RF@2004-01-02 | RF | 0.110% | 3.2% | 1557 |
| WAL@2005-06-30 | WAL | -0.108% | -3.2% | 1838 |
| CSFL@2004-01-02 |  | 0.107% | 3.1% | 557 |
| CRUS@2004-01-02 | CRUS | -0.106% | -3.1% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-25 | ICHR@2016-12-09 | ICHR | 0.07684 | 17.1% | 1.3112% | 3.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00969 | 119.6% | 1.1588% | 3.4% |  |
| 2020-04-06 | PCTY@2014-03-19 | PCTY | 0.07558 | 11.3% | 0.8526% | 2.5% |  |
| 2020-04-06 | QRVO@2015-01-02 | QRVO | 0.06422 | 12.5% | 0.8019% | 2.3% |  |
| 2020-03-24 | SO@2004-01-02 | SO | -0.05528 | 13.4% | -0.7429% | -2.2% |  |
| 2020-04-06 | OKTA@2017-04-07 | OKTA | 0.09280 | 7.7% | 0.7163% | 2.1% |  |
| 2020-03-24 | RHI@2004-01-02 | RHI | 0.04558 | 14.7% | 0.6683% | 2.0% |  |
| 2020-03-26 | CDN@2004-01-02 | CDNS | -0.07271 | 9.1% | -0.6625% | -1.9% |  |
| 2020-03-27 | SANM@2004-01-02 | SANM | -0.07277 | -9.1% | 0.6611% | 1.9% |  |
| 2020-03-25 | AIMC@2006-12-15 | AIMC | -0.04703 | 14.0% | -0.6605% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.21 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **69,778**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
