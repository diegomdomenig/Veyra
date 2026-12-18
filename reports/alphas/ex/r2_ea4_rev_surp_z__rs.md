# r2_ea4_rev_surp_z__rs

EA4 control (variant b): the raw revenue surprise, actual over consensus revenue - 1, clipped at +-0.5, unscaled; linear decay over 42 sessions.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.20** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.13 / -0.42 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -308% / 14% / -48% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 3.55 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.14 | -0.05 |
| residual Sharpe after momentum and reversal | -0.13 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.27 |
| rank IC x 100 | 0.30 | 0.32 |
| IC t-stat | 3.55 | 3.76 |
| P&L t-stat, gross, unsmoothed | -0.43 | -0.16 |
| Sharpe, gross, best-net half-life | 0.20 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.20 | **-0.13** | 0.36 | 0.02 | 0.51 |
| unsmoothed (h0) | -0.14 | -0.42 | 0.26 | -0.02 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.17 | 0.04 | -0.05 | 0.08 | 0.65 | -0.04 | 0.41 | 0.11 | -0.36 | -0.33 | -0.26 | -0.26 | 0.42 | 0.56 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.17 | -0.14 | -2.35% | 1.83% | 14.5% |
| 2 | -0.92 | -0.17 | -1.78% | 1.21% | 9.6% |
| 5 | -0.61 | -0.04 | -1.15% | 0.84% | 6.6% |
| 10 | -0.38 | 0.05 | -0.74% | 0.60% | 4.7% |
| 20 | -0.24 | 0.11 | -0.48% | 0.46% | 3.7% |
| 40 | -0.12 | 0.17 | -0.26% | 0.39% | 3.1% |
| 60 | -0.07 | 0.20 | -0.15% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.31 | 0.30 | 0.29 | 0.28 | 0.30 | 0.33 | 0.33 | 0.35 | 0.35 | 0.37 | 0.35 | 0.32 | 0.31 | 0.28 | 0.29 | 0.28 | 0.28 | 0.30 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.58 | -1.05 | -1.28 | -1.23 | -1.82 | -1.05 | -1.28 |
| 2013 | 0.22 | 1.12 | 0.61 | 1.78 | 0.25 | 1.12 | 0.61 |
| 2014 | 0.20 | 1.48 | 1.04 | 1.19 | -0.58 | 1.48 | 1.04 |
| 2015 | 0.62 | 1.44 | 1.17 | 0.72 | -0.35 | 1.44 | 1.17 |
| 2016 | 0.04 | -2.88 | -3.16 | -2.77 | -3.97 | -2.88 | -3.16 |
| 2017 | 0.40 | 1.89 | 1.56 | 0.23 | -1.14 | 1.89 | 1.56 |
| 2018 | 0.38 | 1.24 | 0.94 | -0.55 | -1.92 | 1.24 | 0.94 |
| 2019 | 0.37 | -0.53 | -0.80 | -0.20 | -1.25 | -0.53 | -0.80 |
| 2020 | 0.63 | 0.55 | 0.37 | 0.67 | -0.01 | 0.55 | 0.37 |
| 2021 | 0.29 | 0.05 | -0.19 | -0.78 | -1.77 | 0.05 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.20

- Top 1% of name-days: -308% of the gross P&L (14% of the absolute contributions); top 10 names: -48%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.64% against 0.45%).
- Against the market: long side 0.39% a year (Sharpe 0.28), short side 0.05% (Sharpe 0.03; positive = its names lagged the market); long share 90%. Raw: long 8.06%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | -0.15% | -0.14 | 0.33 |
| mid | 121% | 0.54% | 0.49 | 0.32 |
| high | 12% | 0.05% | 0.05 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.079% | -17.6% | 2127 |
| CYBX@2004-01-02 | LIVN | 0.067% | 15.1% | 2409 |
| AVII@2004-01-02 | SRPT | -0.061% | -13.7% | 2328 |
| MOV@2004-01-02 | MOV | -0.049% | -11.0% | 2409 |
| BLNK@2018-02-14 | BLNK | -0.045% | -10.0% | 336 |
| IMMU@2004-01-02 |  | -0.044% | -9.8% | 926 |
| JOYG@2004-01-02 |  | -0.043% | -9.6% | 1232 |
| OCZ@2010-04-23 | OCZ | -0.043% | -9.6% | 57 |
| TASR@2004-01-02 | AXON | 0.041% | 9.3% | 2232 |
| DXCM@2005-04-14 | DXCM | 0.041% | 9.1% | 2366 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00240 | 199.7% | -0.4793% | -10.8% |  |
| 2012-06-07 | TITN@2007-12-06 | TITN | 0.01884 | -21.8% | -0.4100% | -9.2% |  |
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.08479 | 4.6% | 0.3900% | 8.7% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.04765 | 7.3% | 0.3484% | 7.8% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02268 | -15.2% | 0.3442% | 7.7% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03067 | 11.0% | -0.3372% | -7.6% |  |
| 2012-06-11 | JOYG@2004-01-02 | JOY | 0.06420 | -4.9% | -0.3159% | -7.1% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.01338 | 23.0% | -0.3082% | -6.9% |  |
| 2012-06-29 | TITN@2007-12-06 | TITN | 0.04781 | 6.4% | 0.3048% | 6.8% |  |
| 2012-06-11 | MOV@2004-01-02 | MOV | 0.05596 | -5.4% | -0.3020% | -6.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 475% of the gross P&L (15% of the absolute contributions); top 10 names: 135%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.01% against -0.28%).
- Against the market: long side 0.47% a year (Sharpe 0.30), short side -0.76% (Sharpe -0.45; positive = its names lagged the market); long share -158%. Raw: long 8.14%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | -0.10% | -0.09 | 0.32 |
| mid | 27% | -0.08% | -0.07 | 0.32 |
| high | 39% | -0.11% | -0.10 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.146% | 51.6% | 1420 |
| AVII@2004-01-02 | SRPT | -0.123% | 43.4% | 1429 |
| JOYG@2004-01-02 |  | -0.061% | 21.7% | 835 |
| CYBX@2004-01-02 | LIVN | 0.057% | -20.0% | 1510 |
| BBBY@2004-01-02 | BBBY | -0.056% | 19.9% | 1478 |
| KMX@2004-01-02 | KMX | 0.056% | -19.6% | 1602 |
| KBH@2004-01-02 | KBH | -0.055% | 19.2% | 1596 |
| AZZ@2004-01-02 | AZZ | -0.053% | 18.5% | 1434 |
| STRP@2013-08-01 | STRP | -0.051% | 18.1% | 294 |
| ZGNX@2010-11-23 | ZGNX | 0.051% | -17.9% | 755 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00381 | 199.7% | -0.7614% | 26.9% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.06579 | -6.4% | -0.4201% | 14.8% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05625 | 7.3% | 0.4113% | -14.5% |  |
| 2012-06-07 | TITN@2007-12-06 | TITN | 0.01884 | -21.8% | -0.4100% | 14.5% |  |
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.08479 | 4.6% | 0.3900% | -13.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00289 | 134.8% | -0.3892% | 13.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00213 | 172.2% | 0.3665% | -12.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00389 | 92.7% | -0.3611% | 12.7% |  |
| 2012-06-11 | MOV@2004-01-02 | MOV | 0.06424 | -5.4% | -0.3467% | 12.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00353 | 96.0% | -0.3386% | 11.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.37 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **29,906**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
