# r2_fs90_fourteen_week_quarter__amb

As the main score, anticipation also where the two calendar rules fit the history and disagree (ambiguous).

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.52 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.51 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 122% / 55% / 41% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.92 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0028 / 0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 2.26% |
| daily turnover | 8.6% |
| cost-model cost a year | 4.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.15% / 0.44% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.49 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.43 | 0.41 |
| residual Sharpe after momentum and reversal | 0.52 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.52 |
| rank IC x 100 | -0.24 | 0.03 |
| IC t-stat | -0.92 | 0.24 |
| P&L t-stat, gross, unsmoothed | 1.37 | 1.31 |
| Sharpe, gross, best-net half-life | 0.47 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.36 |
| best-net half-life | 10 | 10 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.47 | **0.52** | -0.13 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.43 | 0.43 | -0.12 | 0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | -0.05 | 0.01 | 0.02 | -0.01 | -0.07 | 0.03 | -0.02 | -0.01 | 0.06 | 0.01 | 0.04 | 0.03 | -0.04 | 0.01 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.43 | 2.46% | 2.83% | 22.4% |
| 2 | 0.22 | 0.40 | 2.61% | 2.08% | 16.5% |
| 5 | 0.26 | 0.43 | 2.63% | 1.55% | 12.3% |
| 10 | 0.30 | 0.47 | 2.26% | 1.09% | 8.6% |
| 20 | 0.17 | 0.36 | 0.87% | 0.73% | 5.8% |
| 40 | 0.02 | 0.22 | 0.08% | 0.52% | 4.1% |
| 60 | -0.07 | 0.13 | -0.25% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.20 | -0.12 | -0.17 | -0.17 | -0.16 | -0.28 | -0.36 | -0.36 | -0.28 | -0.46 | -0.44 | -0.34 | -0.23 | -0.42 | -0.43 | -0.28 | -0.33 | -0.38 | -0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.21 | 1.00 | 2.12 | 1.83 | 1.21 | 1.00 |
| 2013 | -0.56 | 1.37 | 1.17 | 0.08 | -0.28 | 1.37 | 1.17 |
| 2014 | -0.96 | -0.97 | -1.08 | -0.81 | -0.95 | -0.97 | -1.08 |
| 2015 | -0.09 | 1.41 | 1.21 | 0.53 | 0.19 | 1.41 | 1.21 |
| 2016 | 0.76 | 0.34 | 0.12 | 1.04 | 0.73 | 0.34 | 0.12 |
| 2017 | -0.64 | 0.94 | 0.71 | 0.06 | -0.20 | 0.94 | 0.71 |
| 2018 | -0.17 | 0.74 | 0.60 | 0.87 | 0.66 | 0.74 | 0.60 |
| 2019 | -1.51 | -1.50 | -1.69 | -1.28 | -1.51 | -1.50 | -1.69 |
| 2020 | 1.25 | 1.22 | 1.07 | 1.57 | 1.39 | 1.22 | 1.07 |
| 2021 | -0.91 | 0.92 | 0.70 | 0.67 | 0.35 | 0.92 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.47

- Top 1% of name-days: 122% of the gross P&L (55% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 3.58% against 3.59%).
- Against the market: long side 3.15% a year (Sharpe 0.54), short side 0.44% (Sharpe 0.07; positive = its names lagged the market); long share 88%. Raw: long 10.38%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 1.03% | 0.18 | 0.30 |
| mid | 20% | 0.72% | 0.18 | 0.29 |
| high | 51% | 1.83% | 0.49 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.048% | -29.2% | 748 |
| GMCR@2004-01-02 |  | 0.579% | 16.2% | 1041 |
| WGO@2004-01-02 | WGO | 0.532% | 14.8% | 1946 |
| MTSC@2004-01-02 |  | 0.506% | 14.1% | 2259 |
| SYNA@2004-01-02 | SYNA | 0.476% | 13.3% | 2428 |
| RI@2004-01-02 | RT | 0.468% | 13.0% | 1062 |
| UNFI@2004-01-02 | UNFI | -0.410% | -11.4% | 2428 |
| LULU@2007-07-30 | LULU | -0.408% | -11.4% | 2428 |
| FSLR@2006-11-17 | FSLR | 0.407% | 11.4% | 2428 |
| DRI@2004-01-02 | DRI | 0.368% | 10.3% | 2428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.20487 | 47.2% | -9.6725% | -27.0% |  |
| 2020-12-09 | MTSC@2004-01-02 | MTSC | 0.10981 | 51.8% | 5.6930% | 15.9% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.21050 | 25.7% | 5.4078% | 15.1% |  |
| 2021-10-13 | SGH@2017-05-24 | SGH | 0.17758 | 18.1% | 3.2062% | 9.0% |  |
| 2019-10-02 | UNFI@2004-01-02 | UNFI | 0.11876 | -26.2% | -3.1111% | -8.7% |  |
| 2013-07-25 | RI@2004-01-02 | RT | -0.21300 | -13.7% | 2.9088% | 8.1% |  |
| 2015-08-25 | DAKT@2004-01-02 | DAKT | -0.14042 | -20.3% | 2.8466% | 7.9% |  |
| 2012-11-28 | GMCR@2004-01-02 | GMCR | 0.10162 | 27.3% | 2.7767% | 7.8% |  |
| 2018-06-21 | DRI@2004-01-02 | DRI | 0.18417 | 14.8% | 2.7229% | 7.6% |  |
| 2012-12-12 | CENTA@2007-02-06 | CENTA | 0.16462 | -15.6% | -2.5700% | -7.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: 91% of the gross P&L (62% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 5.37% against 5.47%).
- Against the market: long side 4.54% a year (Sharpe 0.46), short side 0.90% (Sharpe 0.09; positive = its names lagged the market); long share 83%. Raw: long 10.27%, short -4.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 2.50% | 0.24 | 0.24 |
| mid | 31% | 1.67% | 0.26 | 0.22 |
| high | 24% | 1.30% | 0.25 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.847% | -33.7% | 558 |
| MTSC@2004-01-02 |  | 1.426% | 26.0% | 1725 |
| WGO@2004-01-02 | WGO | 1.185% | 21.6% | 1504 |
| SGH@2017-05-24 | SGH | 0.823% | 15.0% | 652 |
| HAE@2004-01-02 | HAE | -0.723% | -13.2% | 1869 |
| DBRN@2004-01-02 | ASNA | -0.614% | -11.2% | 934 |
| FSLR@2006-11-17 | FSLR | 0.609% | 11.1% | 1869 |
| LZB@2004-01-02 | LZB | -0.580% | -10.6% | 1869 |
| SKY@2004-01-02 | SKY | 0.497% | 9.1% | 611 |
| RECN@2004-01-02 | RGP | 0.480% | 8.8% | 1704 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.37692 | 47.2% | -17.7957% | -32.5% |  |
| 2020-12-09 | MTSC@2004-01-02 | MTSC | 0.27648 | 51.8% | 14.3336% | 26.2% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | -0.41235 | 22.1% | -9.1284% | -16.7% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26553 | 25.7% | 6.8214% | 12.5% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.20650 | -29.9% | -6.1799% | -11.3% |  |
| 2021-10-13 | SGH@2017-05-24 | SGH | 0.33056 | 18.1% | 5.9684% | 10.9% |  |
| 2014-05-28 | DAKT@2004-01-02 | DAKT | 0.30189 | -18.5% | -5.5704% | -10.2% |  |
| 2016-10-03 | WGO@2004-01-02 | WGO | 0.22104 | 23.7% | 5.2330% | 9.6% |  |
| 2016-03-14 | TFM@2010-11-05 | TFM | 0.19137 | 23.5% | 4.5053% | 8.2% |  |
| 2012-12-12 | CENTA@2007-02-06 | CENTA | 0.28487 | -15.6% | -4.4474% | -8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.17 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **61,546**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
