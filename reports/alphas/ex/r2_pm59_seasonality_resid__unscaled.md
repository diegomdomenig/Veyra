# r2_pm59_seasonality_resid__unscaled

y1to4 without the volatility scaling.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.15 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.01 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1531% / 16% / 19% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.33 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.82 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -1.26% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / -0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | -0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.04 | -0.06 |
| residual Sharpe after momentum and reversal | -0.15 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | -0.02 |
| rank IC x 100 | 0.29 | 0.32 |
| IC t-stat | 3.33 | 3.02 |
| P&L t-stat, gross, unsmoothed | -0.12 | -0.20 |
| Sharpe, gross, best-net half-life | -0.14 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.04 | **-0.15** | 0.15 | 0.00 | 0.08 |
| unsmoothed (h0) | -0.04 | -0.15 | 0.15 | 0.00 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.12 | 0.07 | -0.04 | 0.00 | 0.41 | -0.04 | 0.66 | -0.04 | -0.36 | -0.40 | -0.24 | -0.34 | 0.31 | 0.57 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.82 | -0.04 | -4.21% | 3.88% | 30.8% |
| 2 | -1.00 | -0.13 | -2.36% | 1.80% | 14.3% |
| 5 | -0.81 | -0.17 | -1.96% | 1.31% | 10.4% |
| 10 | -0.73 | -0.22 | -1.84% | 1.04% | 8.2% |
| 20 | -0.64 | -0.24 | -1.73% | 0.83% | 6.5% |
| 40 | -0.51 | -0.20 | -1.49% | 0.67% | 5.3% |
| 60 | -0.42 | -0.14 | -1.26% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.21 | 0.20 | 0.13 | 0.08 | 0.10 | 0.08 | 0.06 | 0.04 | 0.01 | 0.02 | 0.03 | 0.03 | 0.00 | -0.03 | -0.06 | -0.04 | -0.09 | -0.09 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 2.48 | -0.31 | 2.48 | -0.31 | 0.07 | -0.40 |
| 2013 | 0.29 | 0.65 | -2.30 | 0.65 | -2.30 | -0.98 | -1.46 |
| 2014 | 0.44 | 1.59 | -0.72 | 1.59 | -0.72 | 0.32 | -0.10 |
| 2015 | 1.04 | 2.39 | 0.48 | 2.39 | 0.48 | 2.15 | 1.85 |
| 2016 | 0.33 | -0.71 | -2.07 | -0.71 | -2.07 | -2.17 | -2.38 |
| 2017 | 1.24 | 2.08 | -0.01 | 2.08 | -0.01 | -0.99 | -1.36 |
| 2018 | 0.01 | 0.16 | -1.86 | 0.16 | -1.86 | -1.05 | -1.38 |
| 2019 | -0.59 | -2.62 | -4.62 | -2.62 | -4.62 | -0.60 | -0.88 |
| 2020 | -0.10 | -1.43 | -2.74 | -1.43 | -2.74 | 2.15 | 1.92 |
| 2021 | -0.29 | -1.72 | -3.06 | -1.72 | -3.06 | -0.66 | -0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.04

- Top 1% of name-days: 1531% of the gross P&L (16% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.02% against -0.09%).
- Against the market: long side 0.06% a year (Sharpe 0.03), short side -0.16% (Sharpe -0.09; positive = its names lagged the market); long share -61%. Raw: long 7.93%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | 0.03% | 0.02 | 0.37 |
| mid | 117% | -0.10% | -0.08 | 0.34 |
| high | 19% | -0.02% | -0.02 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.069% | 78.9% | 2285 |
| W@2014-10-02 | W | 0.056% | -64.9% | 1325 |
| STRP@2013-08-01 |  | 0.055% | -63.0% | 565 |
| TGTX@2013-05-30 | TGTX | -0.053% | 60.5% | 1501 |
| WATT@2014-03-28 | WATT | -0.052% | 60.0% | 669 |
| DXCM@2005-04-14 | DXCM | 0.051% | -58.5% | 2517 |
| GEB@2004-01-02 | INO | -0.050% | 57.9% | 1305 |
| SHOP@2015-05-21 | SHOP | 0.046% | -53.2% | 1166 |
| ITEK@2015-02-18 | RCKT | -0.045% | 52.1% | 483 |
| PTCT@2013-06-20 | PTCT | 0.044% | -51.0% | 1649 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00199 | 170.8% | 0.3393% | -39.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00200 | 168.1% | -0.3360% | 38.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00214 | 112.4% | -0.2407% | 27.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00164 | 145.0% | -0.2377% | 27.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00155 | 151.2% | 0.2341% | -27.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00191 | 114.4% | 0.2182% | -25.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00240 | -89.9% | 0.2158% | -24.9% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00236 | 87.3% | 0.2058% | -23.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00221 | 92.4% | 0.2043% | -23.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00199 | 101.1% | -0.2011% | 23.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.20 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **44,676**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
