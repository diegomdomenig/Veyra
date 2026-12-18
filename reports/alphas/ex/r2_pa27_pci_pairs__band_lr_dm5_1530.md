# r2_pa27_pci_pairs__band_lr_dm5_1530

__dm5_1530 (the change of M^ to 15:30) on the __band_lr pairs.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.41** |
| Sharpe, gross, unsmoothed | 1.30 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.19 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.40 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 16% / 6% |
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 4.27 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 4.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.82 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -2.74 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 20.9% |
| cost-model cost a year | 8.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.76% / 1.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 20% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.41 | 1.35 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 1.30 | 1.21 |
| residual Sharpe after momentum and reversal | 1.19 | 1.18 |
| Sharpe, gross, returns clipped at ±30% | 1.40 | 1.34 |
| rank IC x 100 | 0.50 | 0.51 |
| IC t-stat | 4.27 | 4.13 |
| P&L t-stat, gross, unsmoothed | 3.82 | 3.70 |
| Sharpe, gross, best-net half-life | 1.41 | 1.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.15 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.41 | **1.19** | 0.00 | 0.21 | 0.16 |
| unsmoothed (h0) | 1.30 | 1.01 | 0.03 | 0.34 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.11 | 0.02 | -0.03 | 0.01 | 0.12 | 0.04 | -0.36 | 0.05 | -0.13 | 0.03 | 0.05 | 0.03 | 0.04 | 0.05 | 0.15 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.40 | 1.30 | -5.76% | 8.62% | 68.4% |
| 2 | -1.23 | 1.20 | -2.79% | 5.27% | 41.8% |
| 5 | -0.81 | 1.25 | -1.76% | 4.21% | 33.4% |
| 10 | -0.43 | 1.35 | -0.90% | 3.46% | 27.5% |
| 20 | -0.06 | 1.41 | -0.12% | 2.63% | 20.9% |
| 40 | -0.29 | 0.87 | -0.55% | 1.93% | 15.3% |
| 60 | -0.40 | 0.60 | -0.73% | 1.59% | 12.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.31 | 0.15 | 0.06 | -0.01 | -0.03 | -0.12 | -0.15 | -0.06 | 0.04 | 0.09 | 0.06 | 0.12 | -0.00 | 0.16 | 0.18 | 0.19 | 0.14 | 0.10 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.98 | 2.59 | 0.51 | 3.48 | -2.55 | 2.59 | 0.51 |
| 2013 | 0.20 | 2.37 | -0.05 | 1.52 | -4.32 | 2.37 | -0.05 |
| 2014 | 1.02 | -0.35 | -2.10 | 1.58 | -3.38 | -0.35 | -2.10 |
| 2015 | 0.39 | 1.11 | -0.45 | 1.73 | -3.11 | 1.11 | -0.45 |
| 2016 | 0.01 | 1.65 | 0.09 | 0.15 | -4.26 | 1.65 | 0.09 |
| 2017 | 0.90 | 1.34 | -0.13 | 2.15 | -2.00 | 1.34 | -0.13 |
| 2018 | 0.77 | 1.53 | -0.20 | 1.76 | -3.32 | 1.53 | -0.20 |
| 2019 | -0.21 | -0.78 | -2.27 | -1.43 | -6.13 | -0.78 | -2.27 |
| 2020 | 1.13 | 3.60 | 2.63 | 2.55 | 0.73 | 3.60 | 2.63 |
| 2021 | -0.17 | 0.82 | -0.37 | -0.14 | -3.52 | 0.82 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.41

- Top 1% of name-days: 43% of the gross P&L (16% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 2.67% against 2.77%).
- Against the market: long side 1.76% a year (Sharpe 0.86), short side 1.01% (Sharpe 0.50; positive = its names lagged the market); long share 64%. Raw: long 9.64%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.67% | 0.57 | 0.28 |
| mid | 30% | 0.82% | 0.62 | 0.33 |
| high | 46% | 1.28% | 1.07 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | 0.214% | 7.7% | 368 |
| INSM@2004-01-02 | INSM | 0.123% | 4.4% | 996 |
| HA@2004-01-02 | HA | -0.093% | -3.4% | 124 |
| WPXw@2011-12-12 |  | 0.089% | 3.2% | 1217 |
| WCC@2004-01-02 | WCC | -0.088% | -3.2% | 1160 |
| PE@2014-05-23 |  | -0.082% | -3.0% | 679 |
| UAUA@2006-02-02 | UAL | 0.082% | 3.0% | 370 |
| SWN@2004-01-02 | SWN | -0.077% | -2.8% | 592 |
| RDUS@2014-06-06 | RDUS | -0.076% | -2.8% | 656 |
| PETD@2004-01-02 | PDCE | 0.069% | 2.5% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00817 | 72.9% | 0.5951% | 2.2% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00785 | 69.6% | -0.5463% | -2.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00449 | 119.6% | 0.5373% | 1.9% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00871 | 50.1% | 0.4365% | 1.6% |  |
| 2017-07-11 | FOLD@2007-05-31 | FOLD | -0.01677 | 25.9% | -0.4347% | -1.6% |  |
| 2020-02-03 | INSM@2004-01-02 | INSM | 0.01046 | 40.6% | 0.4247% | 1.5% |  |
| 2014-02-10 | MGEE@2004-01-02 | MGEE | 0.01224 | -33.6% | -0.4116% | -1.5% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | -0.00817 | -48.2% | 0.3942% | 1.4% |  |
| 2020-03-09 | PE@2014-05-23 | PE | 0.00986 | -39.0% | -0.3844% | -1.4% |  |
| 2021-10-18 | RVNC@2014-02-06 | RVNC | 0.00930 | -39.2% | -0.3644% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.30

- Top 1% of name-days: 46% of the gross P&L (13% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 2.95% against 3.11%).
- Against the market: long side 2.54% a year (Sharpe 0.98), short side 0.56% (Sharpe 0.20; positive = its names lagged the market); long share 82%. Raw: long 10.43%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.21% | 0.86 | 0.28 |
| mid | 23% | 0.72% | 0.47 | 0.32 |
| high | 38% | 1.17% | 0.91 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | 0.117% | 3.8% | 210 |
| CLR@2007-05-15 | CLR | 0.117% | 3.8% | 1365 |
| WERN@2004-01-02 | WERN | 0.101% | 3.2% | 1152 |
| KEY@2004-01-02 | KEY | 0.085% | 2.7% | 1786 |
| OAS@2010-06-17 | OAS | 0.085% | 2.7% | 903 |
| INSM@2004-01-02 | INSM | 0.081% | 2.6% | 672 |
| GCO@2004-01-02 | GCO | 0.080% | 2.6% | 672 |
| PXD@2004-01-02 | PXD | -0.079% | -2.5% | 1386 |
| DVN@2004-01-02 | DVN | -0.078% | -2.5% | 1404 |
| NBR@2004-01-02 | NBR | 0.073% | 2.4% | 1071 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00797 | 119.6% | 0.9530% | 3.1% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00726 | 69.1% | 0.5019% | 1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00444 | 108.0% | 0.4799% | 1.5% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00593 | 72.9% | 0.4317% | 1.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00438 | 92.6% | 0.4055% | 1.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00546 | 73.9% | 0.4031% | 1.3% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00467 | 83.9% | -0.3919% | -1.3% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.00877 | -44.6% | -0.3916% | -1.3% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00702 | -52.5% | 0.3688% | 1.2% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | -0.00522 | -69.3% | 0.3618% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.36 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **69,904**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
