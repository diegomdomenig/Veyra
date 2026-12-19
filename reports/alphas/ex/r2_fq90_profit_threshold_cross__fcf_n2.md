# r2_fq90_profit_threshold_cross__fcf_n2

Free-cash-flow crossing, streak 2 (both observed).

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 33% / -3% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.48 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0082 / 4.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.17 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 1.60% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.65% / 0.82% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.70 |
| residual Sharpe after momentum and reversal | 0.83 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.69 |
| rank IC x 100 | 0.19 | 0.18 |
| IC t-stat | 1.48 | 1.53 |
| P&L t-stat, gross, unsmoothed | 3.17 | 2.32 |
| Sharpe, gross, best-net half-life | 0.94 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.43 |
| best-net half-life | 0 | 0 |
| style R² | 0.20 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.83** | 0.22 | 0.02 | 0.15 |
| unsmoothed (h0) | 0.94 | 0.83 | 0.22 | 0.02 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.18 | 0.06 | -0.02 | -0.01 | -0.02 | 0.33 | -0.06 | 0.02 | 0.14 | -0.14 | -0.15 | -0.02 | -0.13 | 0.22 | 0.20 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.61 | 0.94 | 1.60% | 0.62% | 5.0% |
| 2 | 0.44 | 0.73 | 1.14% | 0.50% | 4.0% |
| 5 | 0.31 | 0.59 | 0.81% | 0.46% | 3.6% |
| 10 | 0.18 | 0.45 | 0.45% | 0.42% | 3.4% |
| 20 | 0.03 | 0.30 | 0.08% | 0.39% | 3.1% |
| 40 | -0.13 | 0.14 | -0.30% | 0.36% | 2.9% |
| 60 | -0.22 | 0.05 | -0.49% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.17 | 0.17 | 0.17 | 0.18 | 0.16 | 0.15 | 0.12 | 0.11 | 0.08 | 0.07 | 0.08 | 0.05 | 0.04 | 0.04 | 0.01 | 0.01 | -0.01 | -0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | 2.22 | 1.77 | 2.22 | 1.77 | 2.22 | 1.77 |
| 2013 | 0.22 | 2.61 | 2.20 | 2.61 | 2.20 | 2.61 | 2.20 |
| 2014 | -0.32 | 1.96 | 1.52 | 1.96 | 1.52 | 1.96 | 1.52 |
| 2015 | 0.50 | 0.84 | 0.46 | 0.84 | 0.46 | 0.84 | 0.46 |
| 2016 | 0.48 | 0.66 | 0.29 | 0.66 | 0.29 | 0.66 | 0.29 |
| 2017 | -0.03 | 1.79 | 1.41 | 1.79 | 1.41 | 1.79 | 1.41 |
| 2018 | 0.03 | 1.48 | 1.09 | 1.48 | 1.09 | 1.48 | 1.09 |
| 2019 | 0.14 | 0.01 | -0.32 | 0.01 | -0.32 | 0.01 | -0.32 |
| 2020 | 0.09 | -0.51 | -0.72 | -0.51 | -0.72 | -0.51 | -0.72 |
| 2021 | 1.09 | 1.32 | 0.98 | 1.32 | 0.98 | 1.32 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: -21% of the gross P&L (33% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.34% against 2.47%).
- Against the market: long side 1.65% a year (Sharpe 0.88), short side 0.82% (Sharpe 0.35; positive = its names lagged the market); long share 67%. Raw: long 9.52%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.25% | 0.72 | 0.38 |
| mid | 29% | 0.73% | 0.47 | 0.33 |
| high | 20% | 0.50% | 0.36 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.151% | -6.1% | 943 |
| RUBI@2014-04-02 | MGNI | -0.129% | -5.2% | 944 |
| RH@2012-11-02 | RH | 0.096% | 3.9% | 2055 |
| CDE@2004-01-02 | CDE | 0.094% | 3.8% | 1968 |
| DXCM@2005-04-14 | DXCM | 0.092% | 3.7% | 2517 |
| X@2004-01-02 | X | 0.090% | 3.6% | 2517 |
| MTW@2004-01-02 | MTW | -0.090% | -3.6% | 2412 |
| AR@2013-10-10 | AR | 0.085% | 3.5% | 1467 |
| LCC@2005-09-27 | AAL | -0.083% | -3.4% | 2516 |
| FLGT@2016-09-29 | FLGT | -0.079% | -3.2% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00660 | -67.2% | 0.4435% | 1.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00505 | 81.1% | -0.4092% | -1.7% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | 0.00738 | 54.5% | 0.4017% | 1.6% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.00600 | 65.2% | -0.3909% | -1.6% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00568 | -68.0% | 0.3863% | 1.6% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00692 | 55.4% | 0.3832% | 1.6% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.00621 | 59.8% | -0.3714% | -1.5% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00612 | -59.5% | 0.3640% | 1.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00578 | 62.9% | 0.3638% | 1.5% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00543 | 65.2% | 0.3538% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.22 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **91,527**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
