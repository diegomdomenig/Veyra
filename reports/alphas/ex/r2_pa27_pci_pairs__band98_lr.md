# r2_pa27_pci_pairs__band98_lr

__band_lr with R2_MR < 0.98.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.54** |
| Sharpe, gross, unsmoothed | 1.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.48 / 1.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.54 / 1.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 14% / 21% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.54 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.11 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.07 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 8.9% |
| cost-model cost a year | 3.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.24% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.54 | 1.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.54 | 1.43 |
| residual Sharpe after momentum and reversal | 1.48 | 1.37 |
| Sharpe, gross, returns clipped at ±30% | 1.54 | 1.42 |
| rank IC x 100 | 0.20 | 0.18 |
| IC t-stat | 1.54 | 1.27 |
| P&L t-stat, gross, unsmoothed | 4.11 | 4.04 |
| Sharpe, gross, best-net half-life | 0.70 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.21 |
| best-net half-life | 20 | 20 |
| style R² | 0.38 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.54 | **1.48** | -0.11 | 0.25 | 0.25 |
| unsmoothed (h0) | 1.54 | 1.48 | -0.11 | 0.25 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.24 | -0.12 | -0.04 | 0.04 | 0.12 | -0.51 | -0.13 | -0.20 | -0.23 | 0.24 | 0.29 | 0.22 | 0.22 | -0.18 | 0.38 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | 1.54 | -2.31% | 5.37% | 42.6% |
| 2 | -0.17 | 1.23 | -0.36% | 2.68% | 21.3% |
| 5 | -0.03 | 1.03 | -0.06% | 1.98% | 15.7% |
| 10 | -0.16 | 0.74 | -0.33% | 1.60% | 12.7% |
| 20 | 0.05 | 0.70 | 0.11% | 1.12% | 8.9% |
| 40 | -0.01 | 0.46 | -0.02% | 0.80% | 6.3% |
| 60 | -0.12 | 0.27 | -0.28% | 0.66% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.10 | -0.04 | -0.06 | -0.00 | -0.06 | -0.08 | 0.01 | -0.00 | 0.02 | 0.02 | -0.01 | 0.00 | -0.10 | -0.10 | -0.14 | -0.11 | -0.09 | -0.21 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.84 | 4.94 | 1.20 | 4.94 | 1.20 | 2.73 | 2.05 |
| 2013 | 0.55 | 2.63 | -1.85 | 2.63 | -1.85 | 0.94 | -0.16 |
| 2014 | 0.01 | -0.75 | -4.40 | -0.75 | -4.40 | -1.17 | -2.09 |
| 2015 | -0.19 | 0.73 | -2.18 | 0.73 | -2.18 | -1.40 | -2.23 |
| 2016 | -0.08 | 0.84 | -1.81 | 0.84 | -1.81 | 1.45 | 0.78 |
| 2017 | 0.71 | 2.17 | -0.83 | 2.17 | -0.83 | 0.89 | -0.03 |
| 2018 | -0.52 | -0.56 | -3.70 | -0.56 | -3.70 | -0.43 | -1.32 |
| 2019 | 0.05 | 0.28 | -2.83 | 0.28 | -2.83 | 1.27 | 0.57 |
| 2020 | 0.63 | 3.61 | 2.14 | 3.61 | 2.14 | 1.40 | 1.07 |
| 2021 | 0.07 | 1.12 | -1.28 | 1.12 | -1.28 | 0.51 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.54

- Top 1% of name-days: 48% of the gross P&L (14% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 1.54 (return a year 3.26% against 3.31%).
- Against the market: long side 2.01% a year (Sharpe 0.79), short side 1.30% (Sharpe 0.52; positive = its names lagged the market); long share 61%. Raw: long 9.89%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.24% | 0.96 | 0.29 |
| mid | 26% | 0.85% | 0.65 | 0.32 |
| high | 37% | 1.22% | 0.99 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICHR@2016-12-09 | ICHR | 0.171% | 5.2% | 492 |
| MRTN@2004-01-02 | MRTN | 0.126% | 3.8% | 693 |
| INSM@2004-01-02 | INSM | 0.108% | 3.3% | 796 |
| CRC@2014-12-01 | CRC | 0.105% | 3.2% | 244 |
| CLR@2007-05-15 | CLR | -0.097% | -2.9% | 1537 |
| CSFL@2004-01-02 |  | 0.092% | 2.8% | 690 |
| BAS@2005-12-09 | BAS | 0.091% | 2.7% | 560 |
| ATU@2004-01-02 | EPAC | 0.090% | 2.7% | 861 |
| WAL@2005-06-30 | WAL | -0.084% | -2.5% | 2171 |
| CPK@2004-01-02 | CPK | 0.082% | 2.5% | 1631 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-25 | ICHR@2016-12-09 | ICHR | 0.05304 | 17.1% | 0.9051% | 2.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00751 | 119.6% | 0.8987% | 2.7% |  |
| 2020-04-06 | IBP@2014-02-13 | IBP | 0.02751 | 21.2% | 0.5822% | 1.8% |  |
| 2020-04-06 | FIC@2004-01-02 | FICO | -0.03986 | 14.3% | -0.5702% | -1.7% |  |
| 2020-03-27 | SANM@2004-01-02 | SANM | -0.05511 | -9.1% | 0.5006% | 1.5% |  |
| 2020-04-06 | PCTY@2014-03-19 | PCTY | 0.04211 | 11.3% | 0.4750% | 1.4% |  |
| 2020-03-24 | SO@2004-01-02 | SO | -0.03393 | 13.4% | -0.4561% | -1.4% |  |
| 2020-03-26 | BL@2016-10-28 | BL | -0.02788 | 15.9% | -0.4421% | -1.3% |  |
| 2020-04-06 | TTD@2016-09-21 | TTD | 0.02378 | 18.5% | 0.4397% | 1.3% |  |
| 2020-03-25 | AIMC@2006-12-15 | AIMC | -0.03082 | 14.0% | -0.4328% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.05 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **69,848**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
