# r2_pm59_seasonality_resid__y2

enow over year 2 only (lag profile).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -55% / 14% / -11% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 4.29 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 4.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.94 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / -0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.35 |
| residual Sharpe after momentum and reversal | 0.37 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.40 |
| rank IC x 100 | 0.33 | 0.37 |
| IC t-stat | 4.29 | 4.20 |
| P&L t-stat, gross, unsmoothed | 1.40 | 1.15 |
| Sharpe, gross, best-net half-life | -0.14 | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.37** | 0.05 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.45 | 0.37 | 0.05 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | 0.13 | 0.04 | -0.04 | 0.02 | 0.31 | -0.05 | 0.59 | 0.03 | -0.28 | -0.28 | -0.24 | -0.23 | 0.22 | 0.41 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.94 | 0.45 | -3.27% | 3.77% | 29.9% |
| 2 | -0.83 | 0.34 | -1.43% | 1.76% | 14.0% |
| 5 | -0.74 | 0.13 | -1.30% | 1.28% | 10.2% |
| 10 | -0.80 | -0.11 | -1.45% | 1.01% | 8.0% |
| 20 | -0.83 | -0.28 | -1.55% | 0.78% | 6.2% |
| 40 | -0.69 | -0.24 | -1.33% | 0.62% | 4.9% |
| 60 | -0.54 | -0.14 | -1.08% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.28 | 0.28 | 0.22 | 0.19 | 0.20 | 0.14 | 0.14 | 0.12 | 0.07 | 0.05 | 0.02 | 0.03 | -0.00 | -0.03 | -0.06 | -0.07 | -0.09 | -0.12 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.50 | -1.22 | 2.50 | -1.22 | 1.91 | 1.36 |
| 2013 | 0.76 | 1.88 | -1.74 | 1.88 | -1.74 | -1.61 | -2.25 |
| 2014 | 0.11 | 0.59 | -2.67 | 0.59 | -2.67 | 0.32 | -0.21 |
| 2015 | 0.75 | 3.35 | 0.45 | 3.35 | 0.45 | 1.79 | 1.32 |
| 2016 | 0.57 | 0.78 | -1.21 | 0.78 | -1.21 | -1.99 | -2.32 |
| 2017 | 0.91 | 3.07 | 0.45 | 3.07 | 0.45 | 0.11 | -0.30 |
| 2018 | -0.29 | -1.48 | -3.97 | -1.48 | -3.97 | -2.10 | -2.60 |
| 2019 | 0.15 | -0.32 | -2.87 | -0.32 | -2.87 | 0.62 | 0.18 |
| 2020 | 0.11 | -0.50 | -2.12 | -0.50 | -2.12 | 0.81 | 0.49 |
| 2021 | -0.28 | -2.19 | -4.00 | -2.19 | -4.00 | -0.77 | -1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: -55% of the gross P&L (14% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.84% against 0.75%).
- Against the market: long side 0.40% a year (Sharpe 0.38), short side 0.34% (Sharpe 0.35; positive = its names lagged the market); long share 54%. Raw: long 8.27%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.17% | 0.19 | 0.34 |
| mid | 22% | 0.17% | 0.19 | 0.33 |
| high | 55% | 0.41% | 0.52 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.050% | -6.6% | 2285 |
| CRC@2014-12-01 | CRC | -0.036% | -4.8% | 842 |
| ANAB@2017-01-26 | ANAB | -0.033% | -4.5% | 742 |
| VRX@2004-01-02 | BHC | 0.033% | 4.4% | 2517 |
| PTLA@2013-05-22 |  | 0.033% | 4.4% | 1312 |
| PBYI@2012-10-19 | PBYI | -0.032% | -4.2% | 1751 |
| DXCM@2005-04-14 | DXCM | 0.032% | 4.2% | 2517 |
| LL@2007-11-09 | LL | -0.030% | -4.0% | 2075 |
| WATT@2014-03-28 | WATT | -0.030% | -3.9% | 669 |
| PANL@2004-01-02 | OLED | 0.029% | 3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00193 | 124.5% | 0.2401% | 3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00128 | 168.1% | -0.2159% | -2.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00187 | 114.4% | 0.2141% | 2.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00130 | 134.8% | -0.1747% | -2.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00180 | 92.4% | 0.1665% | 2.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00184 | -89.9% | 0.1657% | 2.2% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00143 | 112.4% | -0.1604% | -2.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00230 | 64.9% | -0.1489% | -2.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00188 | -75.9% | -0.1424% | -1.9% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00221 | -62.3% | 0.1380% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.30 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **45,096**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
