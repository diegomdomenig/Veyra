# r2_in10_buy_dip__rev63_ctrl

IN10 control: minus the 63-session log return through t - 1 (plain 3-month reversal).

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 120% / 13% / -2% |
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.49 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.50% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.37 |
| residual Sharpe after momentum and reversal | 0.30 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.38 |
| rank IC x 100 | -0.28 | -0.27 |
| IC t-stat | -1.49 | -1.18 |
| P&L t-stat, gross, unsmoothed | 1.12 | 1.19 |
| Sharpe, gross, best-net half-life | 0.29 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.09 |
| best-net half-life | 2 | 2 |
| style R² | 0.60 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.30** | -0.51 | 0.57 | 0.58 |
| unsmoothed (h0) | 0.39 | 0.30 | -0.51 | 0.57 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.33 | -0.01 | -0.12 | 0.07 | 0.21 | -0.55 | -0.36 | -0.15 | -0.36 | 0.24 | 0.31 | 0.26 | 0.23 | -0.11 | 0.60 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.39 | -0.71% | 2.04% | 16.2% |
| 2 | -0.02 | 0.29 | -0.07% | 0.96% | 7.6% |
| 5 | -0.06 | 0.18 | -0.24% | 0.70% | 5.5% |
| 10 | -0.14 | 0.07 | -0.55% | 0.58% | 4.6% |
| 20 | -0.24 | -0.07 | -1.04% | 0.50% | 3.9% |
| 40 | -0.35 | -0.20 | -1.62% | 0.44% | 3.5% |
| 60 | -0.41 | -0.27 | -1.99% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.30 | -0.29 | -0.34 | -0.33 | -0.34 | -0.36 | -0.37 | -0.40 | -0.42 | -0.44 | -0.46 | -0.50 | -0.53 | -0.50 | -0.46 | -0.45 | -0.48 | -0.52 | -0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 1.32 | 0.50 | 1.32 | 0.50 | 1.24 | 0.81 |
| 2013 | -0.39 | -0.96 | -1.96 | -0.96 | -1.96 | -0.94 | -1.45 |
| 2014 | -0.26 | -0.60 | -1.38 | -0.60 | -1.38 | -0.47 | -0.88 |
| 2015 | -1.30 | -0.86 | -1.47 | -0.86 | -1.47 | -0.92 | -1.24 |
| 2016 | 0.35 | 1.07 | 0.30 | 1.07 | 0.30 | 1.39 | 0.99 |
| 2017 | -0.31 | 0.05 | -0.78 | 0.05 | -0.78 | 0.13 | -0.31 |
| 2018 | -0.67 | -0.52 | -1.32 | -0.52 | -1.32 | -0.72 | -1.13 |
| 2019 | 0.26 | 0.97 | 0.24 | 0.97 | 0.24 | 1.13 | 0.76 |
| 2020 | -0.22 | 1.17 | 0.88 | 1.17 | 0.88 | 0.70 | 0.54 |
| 2021 | -0.45 | 0.77 | 0.18 | 0.77 | 0.18 | 0.62 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: 120% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.65% against 1.59%).
- Against the market: long side 0.84% a year (Sharpe 0.38), short side 0.75% (Sharpe 0.33; positive = its names lagged the market); long share 53%. Raw: long 8.72%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.53% | 0.38 | 0.35 |
| mid | 39% | 0.62% | 0.39 | 0.34 |
| high | 27% | 0.43% | 0.24 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.063% | -4.0% | 2285 |
| AMC@2013-12-18 | AMC | -0.047% | -3.0% | 1491 |
| SGMS@2004-01-02 | SGMS | -0.039% | -2.5% | 2517 |
| DXPE@2004-01-02 | DXPE | 0.038% | 2.4% | 2161 |
| ASPS@2009-08-10 | ASPS | 0.037% | 2.3% | 2223 |
| ZGNX@2010-11-23 | ZGNX | 0.036% | 2.3% | 1574 |
| OMER@2009-10-08 | OMER | 0.031% | 2.0% | 1742 |
| MRTX@2013-07-15 | MRTX | -0.030% | -1.9% | 1112 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.9% | 1742 |
| PCYC@2004-01-02 |  | -0.029% | -1.9% | 854 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00083 | 295.4% | 0.2442% | 1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00121 | 199.7% | -0.2423% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00110 | 193.5% | -0.2122% | -1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00144 | 140.1% | -0.2024% | -1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00155 | 130.0% | 0.2010% | 1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00205 | 95.2% | -0.1949% | -1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00264 | 68.6% | -0.1813% | -1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00122 | 119.6% | 0.1463% | 0.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00173 | -81.2% | 0.1402% | 0.9% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00133 | 96.0% | -0.1276% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.28 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **40,714**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
