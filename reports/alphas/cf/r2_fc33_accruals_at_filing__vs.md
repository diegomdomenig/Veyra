# r2_fc33_accruals_at_filing__vs

The main sized by inverse volatility.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.25** |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.26 / -0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.05 / -0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 10% / 23% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 1.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.70 |
| Sharpe, net, traded one session later | 0.71 |
| Sharpe, net of the cost model ($100M) | 0.30 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.77% / -0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 1.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.50 | -0.61 |
| residual Sharpe after momentum and reversal | 1.26 | 1.18 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.86 |
| rank IC x 100 | 0.13 | 0.13 |
| IC t-stat | 1.11 | 1.10 |
| P&L t-stat, gross, unsmoothed | -0.77 | -0.91 |
| Sharpe, gross, best-net half-life | 1.25 | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 | 0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.25 | **1.26** | 0.00 | -0.03 | 0.01 |
| unsmoothed (h0) | -0.50 | -0.49 | -0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | 0.04 | 0.22 | 0.10 | 0.09 | -0.04 | 0.01 | 0.09 | -0.04 | -0.02 | -0.22 | -0.28 | -0.34 | -0.29 | -0.01 | 0.24 | 1.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.85 | -0.50 | -5.37% | 3.69% | 29.3% |
| 2 | -1.47 | -0.37 | -3.20% | 2.15% | 17.0% |
| 5 | -0.69 | 0.31 | -1.07% | 1.30% | 10.3% |
| 10 | 0.02 | 0.89 | 0.03% | 0.82% | 6.5% |
| 20 | 0.49 | 1.21 | 0.59% | 0.61% | 4.9% |
| 40 | 0.53 | 1.13 | 0.69% | 0.52% | 4.1% |
| 60 | 0.70 | 1.25 | 0.95% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.06 | 0.00 | 0.01 | 0.01 | 0.02 | 0.06 | 0.09 | 0.06 | 0.09 | 0.13 | 0.15 | 0.12 | 0.13 | 0.21 | 0.15 | 0.16 | 0.17 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.23 | 1.25 | 0.79 | -1.93 | -3.11 | 1.25 | 0.79 |
| 2023 | 0.49 | 1.30 | 0.60 | 1.35 | -0.24 | 1.30 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.25

- Top 1% of name-days: 61% of the gross P&L (10% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.38% against 1.68%).
- Against the market: long side 1.77% a year (Sharpe 1.05), short side -0.12% (Sharpe -0.07; positive = its names lagged the market); long share 107%. Raw: long 2.67%, short -1.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.05% | -0.06 | 0.33 |
| mid | 29% | 0.49% | 0.58 | 0.32 |
| high | 74% | 1.23% | 1.92 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.134% | 8.0% | 501 |
| RETA@2016-05-26 |  | 0.094% | 5.6% | 439 |
| UBNT@2011-10-14 | UI | 0.085% | 5.1% | 501 |
| PRSC@2004-01-02 | MODV | 0.074% | 4.4% | 501 |
| MAXR@2017-10-10 |  | 0.073% | 4.4% | 355 |
| LESL@2020-10-29 | LESL | 0.068% | 4.0% | 373 |
| IPAR@2004-01-02 | IPAR | -0.066% | -3.9% | 501 |
| WFRD@2021-06-02 | WFRD | -0.066% | -3.9% | 357 |
| EGHT@2004-01-02 | EGHT | -0.065% | -3.9% | 145 |
| HAIN@2004-01-02 | HAIN | 0.061% | 3.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00097 | 268.1% | 0.2609% | 7.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00102 | 135.8% | 0.1387% | 4.2% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00103 | 124.8% | 0.1281% | 3.8% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00107 | 109.2% | 0.1164% | 3.5% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00129 | 79.2% | -0.1019% | -3.1% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00140 | 68.4% | -0.0956% | -2.9% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00110 | 82.8% | -0.0908% | -2.7% |  |
| 2023-06-30 | CBAY@2014-06-20 | CBAY | 0.00211 | 39.7% | 0.0837% | 2.5% |  |
| 2022-06-09 | AMPH@2014-06-25 | AMPH | 0.00394 | -21.2% | -0.0833% | -2.5% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | 0.00139 | -56.9% | -0.0788% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.50

- Top 1% of name-days: 103% of the gross P&L (23% of the absolute contributions); top 10 names: 130%.
- Returns clipped at ±30%: gross Sharpe -0.45 (return a year -1.31% against -1.44%).
- Against the market: long side -0.38% a year (Sharpe -0.12), short side -1.10% (Sharpe -0.31; positive = its names lagged the market); long share 26%. Raw: long 1.85%, short -3.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 124% | -1.78% | -0.97 | 0.29 |
| mid | 54% | -0.78% | -0.39 | 0.29 |
| high | -78% | 1.12% | 0.74 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GBX@2004-01-02 | GBX | -0.673% | 46.7% | 150 |
| RH@2012-11-02 | RH | -0.495% | 34.4% | 159 |
| SWBI@2020-06-01 | SWBI | 0.411% | -28.5% | 135 |
| DOCU@2018-04-27 | DOCU | 0.404% | -28.0% | 156 |
| SGH@2017-05-24 | SGH | -0.402% | 27.9% | 151 |
| SCHN@2004-01-02 | RDUS | -0.373% | 25.9% | 149 |
| NTNX@2016-09-30 | NTNX | -0.367% | 25.5% | 136 |
| JWN@2004-01-02 | JWN | -0.364% | 25.3% | 159 |
| DDS@2004-01-02 | DDS | -0.346% | 24.0% | 156 |
| ACCD@2020-07-02 | ACCD | 0.333% | -23.1% | 112 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-10-14 | NTNX@2016-09-30 | NTNX | -0.05215 | 24.6% | -1.2822% | 44.8% |  |
| 2023-10-12 | ACCD@2020-07-02 | ACCD | -0.04224 | -13.4% | 0.5675% | -19.8% |  |
| 2022-01-18 | WDFC@2004-01-02 | WDFC | -0.04874 | -9.1% | 0.4412% | -15.4% |  |
| 2023-01-20 | AEHR@2004-01-02 | AEHR | -0.02937 | 14.8% | -0.4356% | 15.2% |  |
| 2022-01-31 | AEHR@2004-01-02 | AEHR | 0.03449 | 12.0% | 0.4153% | -14.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00302 | 135.8% | -0.4100% | 14.3% |  |
| 2022-07-19 | GBX@2004-01-02 | GBX | -0.05982 | 6.2% | -0.3680% | 12.9% |  |
| 2023-10-12 | STZ@2004-01-02 | STZ | -0.07801 | -4.4% | 0.3463% | -12.1% |  |
| 2022-01-18 | CVM@2004-01-02 | CVM | 0.02988 | -10.4% | -0.3119% | 10.9% |  |
| 2022-10-19 | ACCD@2020-07-02 | ACCD | 0.03172 | -9.7% | -0.3066% | 10.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.22 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **6,014**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
