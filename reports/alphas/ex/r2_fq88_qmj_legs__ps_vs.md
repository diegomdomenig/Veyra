# r2_fq88_qmj_legs__ps_vs

PROF + SAFE sized by inverse volatility.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 11% / 19% |
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 2.48 |
| IC t-stat (Newey-West, 10 lags) | 6.89 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 6.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.17 |
| residual Sharpe after momentum and reversal | 0.98 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.26 |
| rank IC x 100 | 0.76 | 1.01 |
| IC t-stat | 6.89 | 5.35 |
| P&L t-stat, gross, unsmoothed | 2.29 | 0.47 |
| Sharpe, gross, best-net half-life | 0.90 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | -0.00 |
| best-net half-life | 0 | 0 |
| style R² | 0.41 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.98** | 0.07 | -0.07 | 0.06 |
| unsmoothed (h0) | 0.90 | 0.98 | 0.07 | -0.07 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.19 | -0.24 | 0.03 | 0.10 | -0.33 | 0.14 | 0.17 | 0.11 | 0.16 | -0.05 | -0.18 | 0.26 | -0.33 | -0.05 | 0.41 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.52 | 0.90 | 0.93% | 0.41% | 3.2% |
| 2 | 0.47 | 0.81 | 0.83% | 0.36% | 2.8% |
| 5 | 0.43 | 0.76 | 0.76% | 0.34% | 2.7% |
| 10 | 0.41 | 0.73 | 0.73% | 0.33% | 2.6% |
| 20 | 0.40 | 0.73 | 0.72% | 0.32% | 2.6% |
| 40 | 0.42 | 0.74 | 0.75% | 0.32% | 2.5% |
| 60 | 0.43 | 0.75 | 0.76% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.73 | 0.70 | 0.69 | 0.68 | 0.68 | 0.68 | 0.67 | 0.66 | 0.65 | 0.64 | 0.63 | 0.63 | 0.63 | 0.63 | 0.63 | 0.63 | 0.63 | 0.62 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | -1.54 | -1.99 | -1.54 | -1.99 | -1.54 | -1.99 |
| 2013 | 0.03 | -1.51 | -2.02 | -1.51 | -2.02 | -1.51 | -2.02 |
| 2014 | 0.95 | 0.83 | 0.36 | 0.83 | 0.36 | 0.83 | 0.36 |
| 2015 | 0.97 | 1.31 | 0.90 | 1.31 | 0.90 | 1.31 | 0.90 |
| 2016 | 0.69 | 2.22 | 1.83 | 2.22 | 1.83 | 2.22 | 1.83 |
| 2017 | 0.88 | 0.97 | 0.49 | 0.97 | 0.49 | 0.97 | 0.49 |
| 2018 | 1.56 | 3.03 | 2.67 | 3.03 | 2.67 | 3.03 | 2.67 |
| 2019 | -0.02 | -1.51 | -1.95 | -1.51 | -1.95 | -1.51 | -1.95 |
| 2020 | 0.33 | 0.42 | 0.13 | 0.42 | 0.13 | 0.42 | 0.13 |
| 2021 | 1.80 | 3.20 | 2.90 | 3.20 | 2.90 | 3.20 | 2.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: -54% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.74% against 1.58%).
- Against the market: long side 1.18% a year (Sharpe 0.68), short side 0.38% (Sharpe 0.28; positive = its names lagged the market); long share 76%. Raw: long 9.05%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 1.47% | 1.48 | 0.30 |
| mid | 9% | 0.14% | 0.15 | 0.34 |
| high | -1% | -0.02% | -0.03 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | 0.065% | 4.1% | 2465 |
| EXPO@2004-01-02 | EXPO | 0.051% | 3.2% | 2357 |
| IDXX@2004-01-02 | IDXX | 0.049% | 3.1% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.047% | 3.0% | 2468 |
| SAM@2004-01-02 | SAM | 0.045% | 2.9% | 2481 |
| USNA@2004-01-02 | USNA | 0.045% | 2.9% | 2466 |
| ALGN@2004-01-02 | ALGN | 0.044% | 2.8% | 2517 |
| CEY@2004-01-02 | FIS | -0.043% | -2.7% | 2517 |
| TWP@2004-01-02 | TREX | 0.042% | 2.7% | 2471 |
| MOT@2004-01-02 | MSI | -0.042% | -2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00097 | 171.6% | -0.1671% | -1.1% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00166 | 58.5% | 0.0972% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00057 | 168.1% | -0.0965% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00042 | 230.9% | -0.0963% | -0.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00083 | 114.4% | -0.0944% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00029 | 295.4% | -0.0842% | -0.5% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00173 | -48.4% | 0.0839% | 0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00029 | 281.1% | -0.0815% | -0.5% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00140 | 57.4% | 0.0803% | 0.5% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00098 | 80.4% | -0.0790% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.03 | 0.70 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **86,907**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
