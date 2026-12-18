# r2_fl49_shelf_runup_hazard__shelf126

FL49 shelf filer: -1 for a firm with a non-automatic shelf (S-3, F-3, known by 15:30) known in the last 126 sessions, whether or not it has sold from it since; others 0, sessions with none NaN.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.74 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -145% / 36% / -54% |
| rank IC (1 session ahead), mean | -0.0077 |
| IC information ratio, annualised | -0.94 |
| IC t-stat (Newey-West, 10 lags) | -3.07 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0227 / -4.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 1.25% |
| daily turnover | 3.3% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 1.68% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.34 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.34 |
| residual Sharpe after momentum and reversal | 0.51 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.64 |
| rank IC x 100 | -0.77 | -0.06 |
| IC t-stat | -3.07 | -0.41 |
| P&L t-stat, gross, unsmoothed | 1.40 | 1.10 |
| Sharpe, gross, best-net half-life | 0.46 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.46 | **0.51** | -0.14 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.40 | 0.39 | -0.08 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | -0.24 | 0.08 | 0.04 | -0.17 | -0.18 | -0.02 | -0.03 | 0.06 | 0.03 | 0.11 | 0.29 | 0.13 | -0.07 | 0.15 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.40 | 1.08% | 0.68% | 5.4% |
| 2 | 0.23 | 0.39 | 1.12% | 0.54% | 4.3% |
| 5 | 0.20 | 0.36 | 1.00% | 0.50% | 4.0% |
| 10 | 0.20 | 0.35 | 0.97% | 0.47% | 3.7% |
| 20 | 0.23 | 0.38 | 1.06% | 0.45% | 3.5% |
| 40 | 0.27 | 0.43 | 1.19% | 0.42% | 3.4% |
| 60 | 0.30 | 0.46 | 1.25% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.77 | -0.75 | -0.76 | -0.78 | -0.78 | -0.78 | -0.77 | -0.76 | -0.76 | -0.76 | -0.78 | -0.78 | -0.79 | -0.80 | -0.78 | -0.79 | -0.79 | -0.82 | -0.84 | -0.83 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.11 | 0.86 | 0.63 | 1.37 | 1.08 | 0.86 | 0.63 |
| 2013 | -0.01 | 0.01 | -0.19 | -0.15 | -0.41 | 0.01 | -0.19 |
| 2014 | -1.13 | -1.12 | -1.23 | -0.60 | -0.74 | -1.12 | -1.23 |
| 2015 | -1.57 | 1.80 | 1.63 | 0.79 | 0.58 | 1.80 | 1.63 |
| 2016 | 0.11 | 1.44 | 1.24 | 0.96 | 0.74 | 1.44 | 1.24 |
| 2017 | -0.85 | 0.11 | -0.08 | 0.56 | 0.35 | 0.11 | -0.08 |
| 2018 | -0.43 | 2.07 | 1.90 | 1.43 | 1.24 | 2.07 | 1.90 |
| 2019 | -0.76 | -0.00 | -0.14 | 0.15 | -0.02 | -0.00 | -0.14 |
| 2020 | -0.16 | -0.47 | -0.62 | -0.40 | -0.56 | -0.47 | -0.62 |
| 2021 | -1.80 | 1.14 | 0.98 | 0.82 | 0.65 | 1.14 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.46

- Top 1% of name-days: -145% of the gross P&L (36% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.62% against 1.91%).
- Against the market: long side 0.24% a year (Sharpe 0.10), short side 1.68% (Sharpe 0.33; positive = its names lagged the market); long share 13%. Raw: long 8.10%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 1.93% | 0.57 | 0.48 |
| mid | 24% | 0.45% | 0.16 | 0.30 |
| high | -25% | -0.47% | -0.31 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.358% | -18.7% | 1909 |
| NVAX@2004-01-02 | NVAX | -0.301% | -15.7% | 985 |
| RCAP@2013-06-05 | RCAP | 0.227% | 11.9% | 210 |
| MGNX@2013-10-10 | MGNX | -0.218% | -11.4% | 1700 |
| RCPT@2013-05-09 |  | -0.202% | -10.6% | 295 |
| ENPH@2012-03-30 | ENPH | -0.176% | -9.2% | 947 |
| AMC@2013-12-18 | AMC | -0.176% | -9.2% | 1449 |
| GERN@2004-01-02 | GERN | 0.173% | 9.0% | 81 |
| ITMN@2004-01-02 |  | -0.164% | -8.6% | 691 |
| NTN@2004-01-02 | BTX | 0.164% | 8.6% | 85 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01463 | 295.4% | -4.3234% | -22.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00849 | 230.9% | -1.9596% | -10.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00848 | 193.5% | -1.6401% | -8.6% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01772 | -62.9% | 1.1152% | 5.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00638 | 170.8% | -1.0892% | -5.7% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.01432 | -74.4% | 1.0652% | 5.6% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.01507 | 65.2% | -0.9819% | -5.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00868 | 95.2% | -0.8263% | -4.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00544 | 151.2% | -0.8230% | -4.3% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.01016 | -75.9% | 0.7713% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -145% of the gross P&L (43% of the absolute contributions); top 10 names: -81%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 3.02% against 2.00%).
- Against the market: long side 0.10% a year (Sharpe 0.04), short side 1.92% (Sharpe 0.33; positive = its names lagged the market); long share 5%. Raw: long 7.96%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | 1.93% | 0.47 | 0.50 |
| mid | 20% | 0.41% | 0.13 | 0.28 |
| high | -17% | -0.33% | -0.19 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.338% | -16.9% | 1700 |
| PBYI@2012-10-19 | PBYI | -0.320% | -16.0% | 1909 |
| NVAX@2004-01-02 | NVAX | -0.266% | -13.3% | 985 |
| AMC@2013-12-18 | AMC | -0.262% | -13.1% | 1449 |
| STRP@2013-08-01 |  | -0.255% | -12.7% | 523 |
| RCAP@2013-06-05 | RCAP | 0.235% | 11.7% | 210 |
| TMSTw@2014-06-19 | TMST | -0.223% | -11.1% | 1132 |
| NTN@2004-01-02 | BTX | 0.197% | 9.8% | 85 |
| RCPT@2013-05-09 |  | -0.197% | -9.8% | 295 |
| ITCI@2014-01-31 | ITCI | -0.195% | -9.8% | 1553 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01539 | 295.4% | -4.5476% | -22.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.01495 | 230.9% | -3.4516% | -17.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.01280 | 193.5% | -2.4772% | -12.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.01133 | 151.2% | -1.7134% | -8.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.01659 | 84.4% | -1.3996% | -7.0% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.01637 | 75.0% | -1.2268% | -6.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01908 | -62.9% | 1.2003% | 6.0% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.01769 | 65.2% | -1.1529% | -5.8% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.01949 | 56.9% | -1.1089% | -5.5% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | -0.01586 | -69.3% | 1.0995% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | -0.62 | -0.81 |

## Trials

Trials in this window, every evaluation counted: **50,542**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
