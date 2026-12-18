# r2_al62_tech_peer_momentum__xind_l2_1530_xown_z

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 2 sessions ending at 15:30 of t (row t-1 plus the partial day), peers outside own 2-digit SIC, residual on own, winsorised z (the main's outside-industry version).

Family AL, catalogue idea AL62; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -44% / 15% / 8% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -0.85 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0021 / -0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -1.97 |
| annual return, net of 5 bps | -1.07% |
| daily turnover | 13.3% |
| cost-model cost a year | 6.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.30% / 1.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | -0.58 |
| residual Sharpe after momentum and reversal | 0.28 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.11 |
| rank IC x 100 | -0.21 | -0.39 |
| IC t-stat | -0.85 | -1.40 |
| P&L t-stat, gross, unsmoothed | -0.04 | -0.79 |
| Sharpe, gross, best-net half-life | 0.31 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.28** | 0.07 | 0.01 | 0.02 |
| unsmoothed (h0) | -0.03 | -0.01 | -0.01 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | 0.01 | 0.04 | -0.00 | -0.01 | 0.12 | -0.04 | -0.03 | 0.04 | -0.04 | 0.01 | 0.04 | -0.03 | 0.05 | 0.04 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.15 | -0.03 | -13.04% | 12.71% | 100.8% |
| 2 | -3.42 | -0.53 | -8.69% | 7.09% | 56.3% |
| 5 | -1.99 | -0.02 | -5.09% | 4.78% | 37.9% |
| 10 | -1.23 | 0.23 | -3.15% | 3.48% | 27.6% |
| 20 | -0.99 | 0.09 | -2.59% | 2.57% | 20.4% |
| 40 | -0.65 | 0.18 | -1.71% | 1.94% | 15.4% |
| 60 | -0.39 | 0.31 | -1.07% | 1.67% | 13.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.25 | -0.25 | -0.48 | -0.03 | 0.11 | 0.27 | 0.16 | 0.17 | 0.54 | 0.31 | -0.26 | -0.11 | 0.11 | 0.20 | -0.14 | -0.38 | -0.27 | -0.15 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.25 | 0.12 | -0.46 | -0.77 | -5.82 | 0.12 | -0.46 |
| 2023 | -0.18 | 0.57 | -0.30 | 0.73 | -4.47 | 0.57 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -44% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.93% against 0.85%).
- Against the market: long side -0.30% a year (Sharpe -0.09), short side 1.12% (Sharpe 0.34; positive = its names lagged the market); long share -36%. Raw: long 0.62%, short 0.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 309% | 2.64% | 1.63 | 0.26 |
| mid | -197% | -1.68% | -0.83 | 0.31 |
| high | -12% | -0.10% | -0.07 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGFY@2021-02-11 |  | 0.391% | 45.8% | 231 |
| FLNC@2021-10-28 | FLNC | -0.384% | -45.0% | 40 |
| RXDX@2021-03-12 |  | 0.322% | 37.7% | 187 |
| SVFC@2021-03-09 | SYM | -0.318% | -37.2% | 146 |
| ARRY@2020-10-15 | ARRY | -0.306% | -35.9% | 376 |
| MLAB@2004-01-02 | MLAB | 0.304% | 35.6% | 434 |
| TMDX@2019-05-02 | TMDX | 0.299% | 35.0% | 411 |
| GRPN@2011-11-04 | GRPN | 0.296% | 34.7% | 376 |
| TDOC@2015-07-01 | TDOC | -0.275% | -32.2% | 501 |
| RSVA@2021-01-05 | ENVX | -0.257% | -30.1% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00727 | 165.7% | 1.2041% | 71.0% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | -0.01001 | 51.2% | -0.5125% | -30.2% |  |
| 2023-11-03 | FLNC@2021-10-28 | FLNC | -0.04105 | 10.1% | -0.4162% | -24.5% |  |
| 2023-10-03 | GRPN@2011-11-04 | GRPN | -0.04094 | -9.9% | 0.4055% | 23.9% |  |
| 2023-05-05 | CYRX@2015-07-24 | CYRX | 0.02259 | 13.7% | 0.3097% | 18.3% |  |
| 2022-05-05 | SGFY@2021-02-11 | SGFY | -0.01974 | -14.4% | 0.2842% | 16.8% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | 0.00629 | -44.3% | -0.2786% | -16.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00132 | 198.9% | -0.2632% | -15.5% |  |
| 2022-05-04 | TMDX@2019-05-02 | TMDX | 0.00652 | 40.3% | 0.2628% | 15.5% |  |
| 2022-04-28 | TDOC@2015-07-01 | TDOC | 0.00651 | -40.2% | -0.2613% | -15.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: -1203% of the gross P&L (12% of the absolute contributions); top 10 names: -115%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.06% against -0.08%).
- Against the market: long side -1.40% a year (Sharpe -0.48), short side 1.33% (Sharpe 0.47; positive = its names lagged the market); long share 1920%. Raw: long -0.48%, short 0.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -952% | 0.79% | 0.55 | 0.24 |
| mid | 1700% | -1.41% | -0.96 | 0.31 |
| high | -648% | 0.54% | 0.35 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTIE@2004-01-02 | SAVA | -0.303% | 364.9% | 439 |
| RUN@2015-08-05 | RUN | 0.298% | -358.2% | 501 |
| TCMD@2016-07-28 | TCMD | 0.274% | -330.1% | 189 |
| RETA@2016-05-26 |  | 0.259% | -312.0% | 437 |
| TSP@2021-04-15 | TSP | -0.240% | 289.3% | 147 |
| KCAC@2020-08-17 | QS | 0.235% | -282.6% | 461 |
| AXNX@2018-10-31 | AXNX | -0.214% | 257.8% | 208 |
| ALB@2004-01-02 | ALB | -0.211% | 253.8% | 501 |
| MRTX@2013-07-15 | MRTX | -0.205% | 246.7% | 460 |
| QTRX@2017-12-07 | QTRX | 0.203% | -244.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-10-13 | SGH@2017-05-24 | SGH | -0.00989 | -44.4% | 0.4395% | -266.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00205 | 198.9% | 0.4073% | -246.5% |  |
| 2022-10-31 | TSP@2021-04-15 | TSP | 0.00707 | -45.6% | -0.3229% | 195.4% |  |
| 2023-11-21 | SVFC@2021-03-09 | SYM | -0.00746 | 40.2% | -0.2995% | 181.2% |  |
| 2023-01-04 | RSVA@2021-01-05 | ENVX | -0.00608 | -41.0% | 0.2492% | -150.8% |  |
| 2022-08-22 | SGFY@2021-02-11 | SGFY | 0.00689 | 32.1% | 0.2209% | -133.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00082 | 268.1% | -0.2193% | 132.7% |  |
| 2023-10-13 | HRMY@2020-08-19 | HRMY | -0.00674 | -30.2% | 0.2039% | -123.4% |  |
| 2022-10-07 | AEHR@2004-01-02 | AEHR | 0.00842 | 23.9% | 0.2014% | -121.9% |  |
| 2022-06-07 | MRTX@2013-07-15 | MRTX | -0.00524 | 36.4% | -0.1910% | 115.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.39 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **4,194**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
