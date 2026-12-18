# r2_lc11_passenger_rev__neg

[D], negative sympathy only (mover and passenger both down).

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.09** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.08 / -0.26 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.18 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1324% / 33% / -186% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.42 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0309 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.84 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -1.17% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.64% / 0.32% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 67% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.09 | -0.08 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.26 | -0.32 |
| residual Sharpe after momentum and reversal | -0.08 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.18 | -0.12 |
| rank IC x 100 | -0.12 | -0.20 |
| IC t-stat | -0.42 | -1.13 |
| P&L t-stat, gross, unsmoothed | -0.84 | -1.00 |
| Sharpe, gross, best-net half-life | -0.17 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.43 |
| best-net half-life | 40 | 40 |
| style R² | 0.13 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.09 | **-0.08** | -0.09 | 0.04 | 0.03 |
| unsmoothed (h0) | -0.26 | -0.26 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.07 | 0.04 | -0.11 | 0.16 | 0.06 | -0.25 | 0.03 | -0.18 | -0.12 | 0.11 | 0.12 | 0.05 | 0.03 | -0.10 | 0.13 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.15 | -0.26 | -16.97% | 14.75% | 117.1% |
| 2 | -1.43 | -0.41 | -6.74% | 4.57% | 36.3% |
| 5 | -0.95 | -0.24 | -3.20% | 2.15% | 17.1% |
| 10 | -0.63 | -0.09 | -1.78% | 1.26% | 10.0% |
| 20 | -0.57 | -0.10 | -1.27% | 0.80% | 6.3% |
| 40 | -0.56 | -0.17 | -1.17% | 0.57% | 4.6% |
| 60 | -0.60 | -0.23 | -1.25% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.21 | -0.46 | -0.13 | 0.18 | -0.34 | -0.19 | 0.05 | 0.17 | -0.23 | -0.41 | -0.15 | -0.35 | -0.57 | -0.37 | 0.06 | -0.03 | -0.75 | 0.14 | -0.87 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.48 | -0.24 | -0.21 | -2.00 | 0.61 | 0.16 |
| 2013 | 0.76 | 0.03 | -0.81 | -1.55 | -4.20 | 0.78 | 0.19 |
| 2014 | -1.44 | 1.72 | 0.79 | 1.61 | -1.13 | 1.68 | 1.05 |
| 2015 | -0.57 | -1.19 | -1.77 | -0.69 | -2.60 | -2.07 | -2.45 |
| 2016 | 1.46 | -0.19 | -0.86 | 0.33 | -1.58 | -0.36 | -0.75 |
| 2017 | -0.33 | 1.35 | 0.52 | 0.18 | -2.36 | 0.89 | 0.30 |
| 2018 | -0.63 | -0.74 | -1.41 | 0.24 | -1.55 | -0.94 | -1.41 |
| 2019 | -0.67 | -1.44 | -2.04 | -0.49 | -2.45 | -0.43 | -0.87 |
| 2020 | 1.38 | 0.38 | 0.14 | -0.45 | -1.45 | 0.32 | 0.03 |
| 2021 | -0.84 | -0.85 | -1.23 | -1.54 | -3.13 | -0.68 | -0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.09

- Top 1% of name-days: -1324% of the gross P&L (33% of the absolute contributions); top 10 names: -186%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.47% against -0.26%).
- Against the market: long side -0.64% a year (Sharpe -0.20), short side 0.41% (Sharpe 0.25; positive = its names lagged the market); long share 280%. Raw: long 7.19%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -178% | 0.47% | 0.30 | 0.18 |
| mid | 199% | -0.53% | -0.26 | 0.24 |
| high | 78% | -0.21% | -0.09 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPRO@2014-06-26 | GPRO | -0.215% | 81.2% | 1241 |
| SAVE@2011-05-26 | SAVE | 0.176% | -66.4% | 2412 |
| DNJR@2018-03-20 | BTBT | 0.153% | -57.7% | 184 |
| TLRY@2018-07-19 | TLRY | 0.152% | -57.3% | 586 |
| CGC@2018-05-24 | CGC | 0.135% | -51.0% | 652 |
| AMBA@2012-10-10 | AMBA | -0.134% | 50.4% | 2077 |
| RCL@2004-01-02 | RCL | 0.117% | -44.3% | 2517 |
| MSFT@2004-01-02 | MSFT | 0.108% | -40.7% | 2517 |
| TGT@2004-01-02 | TGT | 0.100% | -37.9% | 2517 |
| FDX@2004-01-02 | FDX | -0.098% | 37.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-06 | TLRY@2018-07-19 | TLRY | 0.10701 | 23.1% | 2.4769% | -93.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.01724 | 109.7% | 1.8909% | -71.5% |  |
| 2020-11-10 | TLRY@2018-07-19 | TLRY | 0.10296 | -17.5% | -1.8044% | 68.2% |  |
| 2021-02-05 | RIMM@2004-01-02 | BB | 0.14754 | 8.9% | 1.3115% | -49.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.01253 | 83.0% | 1.0397% | -39.3% |  |
| 2015-09-02 | SCMP@2007-08-02 | SCMP | 0.12430 | 7.0% | 0.8700% | -32.9% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.02248 | 35.8% | 0.8048% | -30.4% |  |
| 2015-09-03 | SCMP@2007-08-02 | SCMP | 0.06827 | -11.3% | -0.7695% | 29.1% |  |
| 2020-05-07 | LYFT@2019-03-29 | LYFT | 0.02995 | 21.7% | 0.6489% | -24.5% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.01166 | 53.0% | 0.6177% | -23.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: -7% of the gross P&L (53% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -1.75% against -2.05%).
- Against the market: long side -1.09% a year (Sharpe -0.13), short side -0.90% (Sharpe -0.28; positive = its names lagged the market); long share 55%. Raw: long 4.63%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | -0.94% | -0.25 | 0.17 |
| mid | 77% | -1.57% | -0.32 | 0.18 |
| high | -22% | 0.46% | 0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPRO@2014-06-26 | GPRO | -0.620% | 30.2% | 839 |
| TFM@2010-11-05 |  | -0.572% | 27.9% | 835 |
| IHP@2004-01-02 | DIN | -0.569% | 27.8% | 1695 |
| FEYE@2013-09-20 | MNDT | 0.504% | -24.6% | 1186 |
| CAS@2004-01-02 | CAS | -0.479% | 23.4% | 597 |
| JWN@2004-01-02 | JWN | 0.445% | -21.7% | 1695 |
| FCEL@2004-01-02 | FCEL | 0.408% | -19.9% | 149 |
| XRX@2004-01-02 | XRX | -0.408% | 19.9% | 1695 |
| TLRY@2018-07-19 | TLRY | 0.401% | -19.6% | 303 |
| AMBA@2012-10-10 | AMBA | -0.396% | 19.3% | 1386 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-28 | TFM@2010-11-05 | TFM | 0.46357 | -12.4% | -5.7407% | 28.0% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.12320 | -44.2% | -5.4465% | 26.6% |  |
| 2015-02-27 | CAS@2004-01-02 | CAS | 0.13149 | -36.0% | -4.7317% | 23.1% |  |
| 2018-08-17 | JWN@2004-01-02 | JWN | 0.35508 | 13.2% | 4.6864% | -22.9% |  |
| 2020-11-06 | TLRY@2018-07-19 | TLRY | 0.19137 | 23.1% | 4.4293% | -21.6% |  |
| 2016-11-04 | FEYE@2013-09-20 | FEYE | 0.32547 | 12.1% | 3.9317% | -19.2% |  |
| 2020-04-03 | XRX@2004-01-02 | XRX | 0.45032 | -8.5% | -3.8501% | 18.8% |  |
| 2020-03-24 | CNI@2004-01-02 | CNI | 0.32566 | 11.0% | 3.5955% | -17.5% |  |
| 2016-06-30 | MBLY@2014-08-01 | MBLY | 0.32713 | 10.0% | 3.2589% | -15.9% |  |
| 2016-01-21 | CY@2004-01-02 | CY | 0.39758 | 7.6% | 3.0183% | -14.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.23 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **14,058**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
