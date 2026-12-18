# r2_pa27_pci_pairs__band_lr_k3

__band_lr with each stock's 3 best pairs.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.63** |
| Sharpe, gross, unsmoothed | 1.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.55 / 1.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.65 / 1.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 14% / 33% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.07 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.00 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -1.87 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 16.4% |
| cost-model cost a year | 6.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / 0.62% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 20% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.63 | 1.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.63 | 1.53 |
| residual Sharpe after momentum and reversal | 1.55 | 1.45 |
| Sharpe, gross, returns clipped at ±30% | 1.65 | 1.53 |
| rank IC x 100 | 0.27 | 0.23 |
| IC t-stat | 1.96 | 1.58 |
| P&L t-stat, gross, unsmoothed | 4.07 | 4.07 |
| Sharpe, gross, best-net half-life | 1.07 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.09 |
| best-net half-life | 5 | 40 |
| style R² | 0.18 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.63 | **1.55** | -0.10 | 0.27 | 0.25 |
| unsmoothed (h0) | 1.63 | 1.55 | -0.10 | 0.27 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.21 | -0.05 | -0.03 | 0.01 | 0.12 | -0.28 | -0.16 | -0.08 | -0.22 | 0.16 | 0.19 | 0.12 | 0.15 | -0.10 | 0.18 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 1.63 | -2.23% | 5.63% | 44.7% |
| 2 | -0.09 | 1.34 | -0.19% | 2.81% | 22.3% |
| 5 | -0.03 | 1.07 | -0.06% | 2.07% | 16.4% |
| 10 | -0.22 | 0.72 | -0.44% | 1.68% | 13.3% |
| 20 | -0.07 | 0.61 | -0.15% | 1.18% | 9.3% |
| 40 | -0.03 | 0.47 | -0.07% | 0.83% | 6.6% |
| 60 | -0.19 | 0.23 | -0.42% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.14 | -0.01 | -0.03 | 0.03 | -0.05 | -0.09 | 0.00 | -0.01 | 0.01 | 0.06 | 0.04 | 0.06 | -0.10 | -0.07 | -0.09 | -0.05 | -0.03 | -0.22 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.84 | 4.54 | 0.66 | 4.54 | 0.66 | 3.14 | 1.81 |
| 2013 | 0.35 | 2.02 | -2.41 | 2.02 | -2.41 | 1.30 | -0.43 |
| 2014 | 0.25 | -0.25 | -3.72 | -0.25 | -3.72 | -0.69 | -2.16 |
| 2015 | -0.13 | 0.60 | -2.32 | 0.60 | -2.32 | -0.43 | -1.64 |
| 2016 | -0.05 | 1.31 | -1.51 | 1.31 | -1.51 | 1.07 | -0.08 |
| 2017 | 0.85 | 2.08 | -0.81 | 2.08 | -0.81 | 1.97 | 0.66 |
| 2018 | -0.20 | 0.38 | -2.63 | 0.38 | -2.63 | 0.12 | -1.23 |
| 2019 | -0.12 | -0.06 | -3.06 | -0.06 | -3.06 | 0.63 | -0.51 |
| 2020 | 0.69 | 3.86 | 2.37 | 3.86 | 2.37 | 2.31 | 1.70 |
| 2021 | 0.24 | 1.23 | -1.27 | 1.23 | -1.27 | 0.97 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.63

- Top 1% of name-days: 52% of the gross P&L (14% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 1.65 (return a year 3.59% against 3.64%).
- Against the market: long side 2.36% a year (Sharpe 0.91), short side 1.29% (Sharpe 0.49; positive = its names lagged the market); long share 65%. Raw: long 10.24%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.14% | 0.85 | 0.30 |
| mid | 31% | 1.11% | 0.77 | 0.32 |
| high | 38% | 1.39% | 1.07 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICHR@2016-12-09 | ICHR | 0.195% | 5.4% | 471 |
| MRTN@2004-01-02 | MRTN | 0.191% | 5.3% | 630 |
| INSM@2004-01-02 | INSM | 0.128% | 3.5% | 670 |
| CRC@2014-12-01 | CRC | 0.119% | 3.3% | 223 |
| BAS@2005-12-09 | BAS | 0.118% | 3.2% | 518 |
| CSFL@2004-01-02 |  | 0.110% | 3.0% | 676 |
| ATU@2004-01-02 | EPAC | 0.099% | 2.7% | 798 |
| CPK@2004-01-02 | CPK | 0.093% | 2.5% | 1567 |
| DOV@2004-01-02 | DOV | 0.085% | 2.3% | 1429 |
| NBL@2004-01-02 |  | 0.080% | 2.2% | 1029 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-25 | ICHR@2016-12-09 | ICHR | 0.06145 | 17.1% | 1.0487% | 2.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00815 | 119.6% | 0.9745% | 2.7% |  |
| 2020-03-24 | CPK@2004-01-02 | CPK | 0.04366 | 14.2% | 0.6179% | 1.7% |  |
| 2020-03-24 | CEY@2004-01-02 | FIS | 0.03715 | 16.3% | 0.6059% | 1.7% |  |
| 2020-03-27 | SANM@2004-01-02 | SANM | -0.06536 | -9.1% | 0.5937% | 1.6% |  |
| 2020-04-06 | PCTY@2014-03-19 | PCTY | 0.04960 | 11.3% | 0.5595% | 1.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00570 | 92.6% | -0.5280% | -1.5% |  |
| 2020-03-26 | CDN@2004-01-02 | CDNS | -0.05729 | 9.1% | -0.5220% | -1.4% |  |
| 2020-04-06 | WFC@2004-01-02 | WFC | 0.05703 | 9.1% | 0.5218% | 1.4% |  |
| 2020-03-25 | AIMC@2006-12-15 | AIMC | -0.03525 | 14.0% | -0.4951% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.04 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **69,666**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
