# r2_pa27_pci_pairs__band_lr_raw

Control for __band_lr: the same pairs, the plain spread W(t-1) / sd(W).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.73 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 13% / 19% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.20 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 6.5% |
| cost-model cost a year | 2.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / -0.56% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 20% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.79 |
| residual Sharpe after momentum and reversal | 0.83 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.77 |
| rank IC x 100 | -0.16 | -0.19 |
| IC t-stat | -1.20 | -1.26 |
| P&L t-stat, gross, unsmoothed | 2.12 | 2.37 |
| Sharpe, gross, best-net half-life | 0.20 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.00 |
| best-net half-life | 20 | 20 |
| style R² | 0.51 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.83** | -0.28 | 0.22 | 0.36 |
| unsmoothed (h0) | 0.73 | 0.83 | -0.28 | 0.22 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.23 | -0.14 | -0.03 | 0.05 | 0.08 | -0.64 | -0.09 | -0.26 | -0.22 | 0.29 | 0.33 | 0.24 | 0.25 | -0.24 | 0.51 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.73 | -1.45% | 3.02% | 24.0% |
| 2 | -0.28 | 0.54 | -0.67% | 1.71% | 13.6% |
| 5 | -0.35 | 0.33 | -0.83% | 1.36% | 10.8% |
| 10 | -0.46 | 0.13 | -1.10% | 1.16% | 9.2% |
| 20 | -0.24 | 0.20 | -0.57% | 0.81% | 6.5% |
| 40 | -0.25 | 0.08 | -0.64% | 0.59% | 4.6% |
| 60 | -0.35 | -0.05 | -0.87% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.19 | -0.22 | -0.28 | -0.25 | -0.26 | -0.29 | -0.22 | -0.23 | -0.23 | -0.16 | -0.16 | -0.16 | -0.21 | -0.22 | -0.23 | -0.21 | -0.20 | -0.26 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 2.19 | 0.56 | 2.19 | 0.56 | 1.60 | 1.13 |
| 2013 | -0.20 | 0.70 | -1.69 | 0.70 | -1.69 | -0.30 | -1.22 |
| 2014 | -0.15 | -1.07 | -2.88 | -1.07 | -2.88 | -1.57 | -2.29 |
| 2015 | -0.71 | -0.51 | -1.90 | -0.51 | -1.90 | -1.85 | -2.39 |
| 2016 | -0.20 | 0.92 | -0.48 | 0.92 | -0.48 | 0.83 | 0.30 |
| 2017 | 0.19 | 1.25 | -0.59 | 1.25 | -0.59 | 0.57 | -0.12 |
| 2018 | -0.46 | 0.33 | -1.44 | 0.33 | -1.44 | -0.10 | -0.75 |
| 2019 | -0.17 | 0.44 | -1.01 | 0.44 | -1.01 | 1.12 | 0.65 |
| 2020 | -0.01 | 1.72 | 1.03 | 1.72 | 1.03 | 0.60 | 0.38 |
| 2021 | -0.07 | 0.95 | -0.58 | 0.95 | -0.58 | 0.20 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: 77% of the gross P&L (13% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.75% against 1.83%).
- Against the market: long side 1.85% a year (Sharpe 0.69), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 9.73%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.72% | 0.58 | 0.29 |
| mid | 16% | 0.28% | 0.20 | 0.32 |
| high | 45% | 0.82% | 0.57 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.143% | -7.8% | 1289 |
| GIII@2004-01-02 | GIII | 0.140% | 7.7% | 344 |
| INSM@2004-01-02 | INSM | 0.103% | 5.7% | 672 |
| PTEN@2004-01-02 | PTEN | 0.088% | 4.8% | 958 |
| ICHR@2016-12-09 | ICHR | 0.085% | 4.6% | 480 |
| FFBC@2004-01-02 | FFBC | 0.083% | 4.5% | 1981 |
| CMA@2004-01-02 | CMA | -0.081% | -4.4% | 2006 |
| PRU@2004-01-02 | PRU | -0.080% | -4.4% | 1177 |
| FMBI@2004-01-02 | FMBI | 0.076% | 4.2% | 1921 |
| FB@2012-05-18 | FB | 0.075% | 4.1% | 641 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.01024 | 69.1% | 0.7076% | 3.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00514 | 119.6% | 0.6142% | 3.4% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00705 | 72.9% | -0.5136% | -2.8% |  |
| 2020-03-09 | PTEN@2004-01-02 | PTEN | -0.01067 | -44.7% | 0.4766% | 2.6% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00868 | -52.5% | -0.4561% | -2.5% |  |
| 2015-08-26 | CAM@2004-01-02 | CAM | -0.01093 | 41.1% | -0.4493% | -2.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00493 | -81.4% | -0.4008% | -2.2% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00468 | -84.5% | 0.3952% | 2.2% | yes |
| 2016-06-07 | LDRH@2013-10-09 | LDRH | -0.00603 | 63.8% | -0.3849% | -2.1% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.00605 | -61.6% | 0.3727% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.36 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **69,610**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
