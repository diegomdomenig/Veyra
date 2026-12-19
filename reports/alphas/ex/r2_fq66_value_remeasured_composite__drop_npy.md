# r2_fq66_value_remeasured_composite__drop_npy

As the main score without the covered net payout yield.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.16 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 11% / -83% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.20 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.42 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / -0.23% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.18 |
| residual Sharpe after momentum and reversal | 0.48 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.21 |
| rank IC x 100 | -0.04 | 0.05 |
| IC t-stat | -0.20 | 0.20 |
| P&L t-stat, gross, unsmoothed | 0.42 | 0.57 |
| Sharpe, gross, best-net half-life | 0.14 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.02 |
| best-net half-life | 0 | 0 |
| style R² | 0.80 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.48** | -0.61 | 0.06 | 0.46 |
| unsmoothed (h0) | 0.14 | 0.48 | -0.61 | 0.06 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.11 | -0.41 | -0.03 | 0.08 | -0.14 | -0.64 | -0.05 | -0.50 | 0.03 | 0.46 | 0.49 | 0.60 | 0.42 | -0.42 | 0.80 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.14 | -0.27% | 0.60% | 4.8% |
| 2 | -0.08 | 0.07 | -0.31% | 0.37% | 2.9% |
| 5 | -0.11 | 0.03 | -0.45% | 0.32% | 2.5% |
| 10 | -0.14 | -0.00 | -0.56% | 0.30% | 2.3% |
| 20 | -0.16 | -0.03 | -0.66% | 0.28% | 2.2% |
| 40 | -0.19 | -0.06 | -0.75% | 0.28% | 2.2% |
| 60 | -0.20 | -0.07 | -0.79% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.07 | -0.09 | -0.11 | -0.11 | -0.12 | -0.12 | -0.13 | -0.14 | -0.14 | -0.14 | -0.15 | -0.16 | -0.17 | -0.17 | -0.18 | -0.19 | -0.20 | -0.21 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.70 | 0.28 | 0.70 | 0.28 | 0.70 | 0.28 |
| 2013 | 0.70 | 0.97 | 0.55 | 0.97 | 0.55 | 0.97 | 0.55 |
| 2014 | 0.60 | 0.40 | 0.06 | 0.40 | 0.06 | 0.40 | 0.06 |
| 2015 | -0.55 | -0.37 | -0.59 | -0.37 | -0.59 | -0.37 | -0.59 |
| 2016 | 1.26 | 2.29 | 2.05 | 2.29 | 2.05 | 2.29 | 2.05 |
| 2017 | -0.44 | -1.24 | -1.50 | -1.24 | -1.50 | -1.24 | -1.50 |
| 2018 | -0.71 | -0.92 | -1.17 | -0.92 | -1.17 | -0.92 | -1.17 |
| 2019 | -0.83 | 0.03 | -0.17 | 0.03 | -0.17 | 0.03 | -0.17 |
| 2020 | -1.66 | -1.02 | -1.16 | -1.02 | -1.16 | -1.02 | -1.16 |
| 2021 | 1.00 | 1.69 | 1.53 | 1.69 | 1.53 | 1.69 | 1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: 47% of the gross P&L (11% of the absolute contributions); top 10 names: -83%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.66% against 0.58%).
- Against the market: long side 0.82% a year (Sharpe 0.42), short side -0.23% (Sharpe -0.09; positive = its names lagged the market); long share 139%. Raw: long 8.70%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 214% | 1.25% | 0.85 | 0.31 |
| mid | -64% | -0.37% | -0.21 | 0.33 |
| high | -50% | -0.29% | -0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | -0.055% | -9.5% | 2479 |
| STRP@2013-08-01 |  | -0.054% | -9.2% | 565 |
| TSLA@2010-06-29 | TSLA | -0.051% | -8.8% | 2478 |
| MPWR@2004-11-19 | MPWR | -0.051% | -8.7% | 2468 |
| IMMU@2004-01-02 |  | -0.049% | -8.4% | 921 |
| POOL@2004-01-02 | POOL | -0.048% | -8.2% | 2517 |
| WST@2004-01-02 | WST | -0.046% | -7.9% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.044% | -7.6% | 1471 |
| DPZ@2004-07-13 | DPZ | -0.043% | -7.4% | 2477 |
| PODD@2007-05-15 | PODD | -0.043% | -7.4% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 230.9% | -0.2539% | -4.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00143 | 168.1% | -0.2411% | -4.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00133 | 151.2% | -0.2004% | -3.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00099 | 172.2% | -0.1707% | -2.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00136 | 114.4% | -0.1560% | -2.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00163 | 87.7% | 0.1426% | 2.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00095 | 130.0% | -0.1239% | -2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00072 | 170.8% | -0.1223% | -2.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00145 | -81.2% | 0.1176% | 2.0% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00120 | 98.0% | -0.1176% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | -0.15 | -0.39 |

## Trials

Trials in this window, every evaluation counted: **77,702**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
