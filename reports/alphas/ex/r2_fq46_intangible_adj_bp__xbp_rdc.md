# r2_fq46_intangible_adj_bp__xbp_rdc

R&D-only variant (__rdc) at equal plain book-to-price within industry (rank residual).

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.63 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.59 |
| residual Sharpe after momentum and reversal | 0.92 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.49 |
| rank IC x 100 | 0.05 | -0.21 |
| IC t-stat | 0.63 | -1.78 |
| P&L t-stat, gross, unsmoothed | 2.78 | 1.88 |
| Sharpe, gross, best-net half-life | 0.89 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.34 |
| best-net half-life | 60 | 2 |
| style R² | 0.44 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.92** | 0.11 | -0.05 | 0.09 |
| unsmoothed (h0) | 0.92 | 0.92 | 0.11 | -0.05 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.05 | 0.29 | 0.04 | 0.03 | 0.06 | 0.23 | 0.12 | 0.26 | -0.05 | -0.28 | -0.25 | -0.42 | -0.50 | 0.23 | 0.44 | 1.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.50 | 0.92 | 0.92% | 0.52% | 4.1% |
| 2 | 0.58 | 0.88 | 1.07% | 0.31% | 2.4% |
| 5 | 0.59 | 0.87 | 1.08% | 0.27% | 2.1% |
| 10 | 0.58 | 0.86 | 1.06% | 0.25% | 2.0% |
| 20 | 0.58 | 0.85 | 1.06% | 0.24% | 1.9% |
| 40 | 0.60 | 0.87 | 1.08% | 0.24% | 1.9% |
| 60 | 0.61 | 0.89 | 1.09% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.03 | 0.03 | 0.02 | 0.03 | 0.03 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.11 | -0.80 | -0.11 | -0.80 | -0.09 | -0.51 |
| 2013 | -0.50 | 0.16 | -0.55 | 0.16 | -0.55 | 0.65 | 0.21 |
| 2014 | 0.24 | 1.51 | 0.94 | 1.51 | 0.94 | 1.39 | 1.04 |
| 2015 | -0.06 | 1.23 | 0.70 | 1.23 | 0.70 | 1.09 | 0.75 |
| 2016 | -0.07 | -0.38 | -0.79 | -0.38 | -0.79 | -0.49 | -0.77 |
| 2017 | 0.13 | 1.42 | 1.01 | 1.42 | 1.01 | 1.37 | 1.10 |
| 2018 | 0.68 | 2.72 | 2.28 | 2.72 | 2.28 | 2.63 | 2.34 |
| 2019 | -0.43 | -0.59 | -1.04 | -0.59 | -1.04 | -0.58 | -0.90 |
| 2020 | 0.47 | 1.85 | 1.58 | 1.85 | 1.58 | 1.63 | 1.44 |
| 2021 | 0.22 | 0.73 | 0.36 | 0.73 | 0.36 | 0.85 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 54% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.57% against 1.69%).
- Against the market: long side 1.40% a year (Sharpe 1.40), short side 0.29% (Sharpe 0.24; positive = its names lagged the market); long share 83%. Raw: long 9.28%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.90% | 0.84 | 0.34 |
| mid | 10% | 0.17% | 0.16 | 0.33 |
| high | 37% | 0.62% | 0.90 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.059% | 3.5% | 2517 |
| AVII@2004-01-02 | SRPT | 0.055% | 3.3% | 2327 |
| ALNY@2004-05-28 | ALNY | 0.040% | 2.4% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.040% | 2.3% | 2516 |
| LRCX@2004-01-02 | LRCX | 0.037% | 2.2% | 2517 |
| RCAP@2013-06-05 | RCAP | 0.037% | 2.2% | 252 |
| URI@2004-01-02 | URI | -0.036% | -2.1% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.036% | -2.1% | 1471 |
| BYD@2004-01-02 | BYD | -0.035% | -2.1% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.035% | -2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 230.9% | 0.2085% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00108 | 171.6% | 0.1850% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00094 | 193.5% | 0.1822% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00106 | 170.8% | 0.1816% | 1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00083 | 199.7% | 0.1668% | 1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00130 | 114.4% | -0.1482% | -0.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00162 | -87.3% | 0.1418% | 0.8% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00082 | 172.2% | 0.1406% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00080 | 168.1% | 0.1345% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00103 | 130.0% | 0.1333% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.12 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **49,646**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
