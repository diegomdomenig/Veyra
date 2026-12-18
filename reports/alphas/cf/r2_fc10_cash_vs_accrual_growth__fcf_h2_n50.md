# r2_fc10_cash_vs_accrual_growth__fcf_h2_n50

__fcf (free cash flow) held 2 sessions from the 10-Q, on sessions with at least 50 live names.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.27** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.25 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.33 / 2.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 17% / 22% |
| rank IC (1 session ahead), mean | 0.0286 |
| IC information ratio, annualised | 5.48 |
| IC t-stat (Newey-West, 10 lags) | 3.94 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0286 / 3.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.90 |
| Sharpe, net, traded one session later | 0.85 |
| Sharpe, net of the cost model ($100M) | 0.35 |
| annual return, net of 5 bps | 1.82% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 1.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 1.40 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 1.03 | 1.26 |
| residual Sharpe after momentum and reversal | 1.25 | 1.37 |
| Sharpe, gross, returns clipped at ±30% | 1.33 | 1.72 |
| rank IC x 100 | 2.86 | 3.00 |
| IC t-stat | 3.94 | 3.83 |
| P&L t-stat, gross, unsmoothed | 1.42 | 1.72 |
| Sharpe, gross, best-net half-life | 1.27 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.90 | 0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.27 | **1.25** | 0.12 | 0.00 | 0.08 |
| unsmoothed (h0) | 1.03 | 1.00 | 0.07 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.02 | 0.17 | 0.12 | 0.01 | -0.01 | 0.28 | 0.05 | 0.01 | -0.07 | -0.16 | -0.24 | -0.01 | -0.12 | 0.16 | 0.20 | 1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 1.03 | -0.48% | 3.55% | 28.2% |
| 2 | -0.19 | 1.04 | -0.36% | 2.28% | 18.1% |
| 5 | -0.09 | 1.22 | -0.16% | 2.21% | 17.5% |
| 10 | -0.16 | 1.09 | -0.30% | 2.24% | 17.8% |
| 20 | -0.32 | 0.85 | -0.65% | 2.14% | 17.0% |
| 40 | 0.87 | 1.24 | 1.83% | 0.53% | 4.2% |
| 60 | 0.90 | 1.27 | 1.82% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 2.86 | 0.91 | 0.26 | 0.45 | 1.02 | 0.52 | 1.73 | 1.73 | 1.25 | -0.44 | 0.32 | 0.84 | -0.28 | 1.60 | 1.78 | 0.66 | -0.00 | 0.98 | 0.14 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 2.42 | 0.56 | 0.19 | 1.96 | 0.03 | 0.56 | 0.19 |
| 2023 | 3.28 | 2.04 | 1.67 | 0.69 | -0.26 | 2.04 | 1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.27

- Top 1% of name-days: -11% of the gross P&L (17% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 2.55% against 2.57%).
- Against the market: long side 1.46% a year (Sharpe 0.89), short side 1.16% (Sharpe 0.77; positive = its names lagged the market); long share 56%. Raw: long 2.30%, short 0.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.74% | 0.58 | 0.36 |
| mid | 55% | 1.42% | 1.19 | 0.32 |
| high | 16% | 0.42% | 0.41 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KRTX@2019-06-28 | KRTX | 0.374% | 14.5% | 357 |
| IMGN@2004-01-02 | IMGN | -0.342% | -13.3% | 206 |
| ELF@2016-09-22 | ELF | 0.305% | 11.9% | 496 |
| ENTA@2013-03-21 | ENTA | 0.240% | 9.3% | 489 |
| SMCI@2007-03-29 | SMCI | 0.231% | 9.0% | 283 |
| AAOI@2013-09-26 | AAOI | -0.225% | -8.8% | 33 |
| CTLT@2014-07-31 | CTLT | -0.217% | -8.4% | 392 |
| ESTA@2018-07-19 | ESTA | 0.213% | 8.3% | 209 |
| HELE@2004-01-02 | HELE | -0.210% | -8.2% | 244 |
| ARQT@2020-01-31 | ARQT | 0.195% | 7.6% | 245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00515 | 97.0% | 0.5001% | 9.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00334 | 135.8% | -0.4532% | -8.9% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00484 | 71.8% | 0.3475% | 6.8% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00102 | 268.1% | -0.2741% | -5.4% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00268 | -74.6% | 0.2002% | 3.9% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00276 | 69.4% | -0.1914% | -3.7% |  |
| 2023-08-09 | PUBM@2020-12-09 | PUBM | -0.00505 | -33.7% | 0.1703% | 3.3% |  |
| 2022-05-27 | SWTX@2019-09-13 | SWTX | -0.00396 | -40.4% | 0.1602% | 3.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00139 | 109.2% | 0.1518% | 3.0% |  |
| 2023-05-09 | ENTA@2013-03-21 | ENTA | -0.00575 | -25.7% | 0.1475% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: -10% of the gross P&L (14% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 2.05 (return a year 3.89% against 3.12%).
- Against the market: long side 2.50% a year (Sharpe 1.20), short side 0.63% (Sharpe 0.22; positive = its names lagged the market); long share 80%. Raw: long 5.64%, short -2.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.38% | 0.51 | 0.07 |
| mid | -1% | -0.03% | -0.02 | 0.07 |
| high | 57% | 1.78% | 1.59 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | -1.600% | -51.2% | 8 |
| RETA@2016-05-26 | RETA | 0.695% | 22.2% | 14 |
| ALB@2004-01-02 | ALB | -0.284% | -9.1% | 16 |
| QTRX@2017-12-07 | QTRX | 0.283% | 9.1% | 14 |
| WDC@2004-01-02 | WDC | -0.222% | -7.1% | 11 |
| UPST@2020-12-16 | UPST | 0.218% | 7.0% | 6 |
| MSTR@2004-01-02 | MSTR | 0.215% | 6.9% | 16 |
| AAOI@2013-09-26 | AAOI | -0.214% | -6.8% | 2 |
| SNAP@2017-03-02 | SNAP | 0.199% | 6.4% | 9 |
| PEN@2015-09-18 | PEN | -0.194% | -6.2% | 10 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.02459 | 135.8% | -3.3383% | -53.8% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00654 | 198.9% | 1.3002% | 20.9% |  |
| 2023-05-15 | UPST@2020-12-16 | UPST | 0.01570 | 23.6% | 0.3708% | 6.0% |  |
| 2023-02-17 | ALB@2004-01-02 | ALB | 0.03349 | -9.7% | -0.3237% | -5.2% |  |
| 2023-02-07 | SYNA@2004-01-02 | SYNA | -0.05153 | 6.1% | -0.3164% | -5.1% |  |
| 2022-05-13 | CLSK@2020-01-24 | CLSK | 0.01352 | 23.0% | 0.3105% | 5.0% |  |
| 2023-02-14 | VSAT@2004-01-02 | VSAT | -0.03609 | 8.3% | -0.3013% | -4.9% |  |
| 2022-11-10 | MKSI@2004-01-02 | MKSI | 0.01618 | 18.3% | 0.2963% | 4.8% |  |
| 2022-02-15 | CCw@2015-06-19 | CC | -0.06743 | 4.2% | -0.2831% | -4.6% |  |
| 2023-05-15 | WDC@2004-01-02 | WDC | -0.02487 | 11.3% | -0.2801% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 5.08 | 2.71 | 3.25 |

## Trials

Trials in this window, every evaluation counted: **3,802**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
