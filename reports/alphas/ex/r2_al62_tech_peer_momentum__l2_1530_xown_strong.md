# r2_al62_tech_peer_momentum__l2_1530_xown_strong

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 2 sessions ending at 15:30 of t (row t-1 plus the partial day), peers with TECHSIM at least 0.4 only (at least 3), residual on own.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 12% / 21% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.49 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -1.62 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 14.0% |
| cost-model cost a year | 6.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.70% / -1.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.89 |
| residual Sharpe after momentum and reversal | 0.76 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.84 |
| rank IC x 100 | 0.19 | 0.22 |
| IC t-stat | 1.66 | 1.82 |
| P&L t-stat, gross, unsmoothed | 2.44 | 2.93 |
| Sharpe, gross, best-net half-life | 0.48 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.76** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.73 | 0.76 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | 0.07 | -0.00 | 0.03 | 0.00 | 0.15 | 0.05 | 0.10 | -0.00 | -0.10 | -0.09 | -0.11 | -0.11 | 0.11 | 0.04 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.49 | 0.73 | -10.58% | 12.06% | 95.7% |
| 2 | -2.48 | 0.57 | -6.06% | 7.21% | 57.2% |
| 5 | -1.57 | 0.52 | -3.92% | 4.97% | 39.5% |
| 10 | -0.96 | 0.54 | -2.50% | 3.66% | 29.1% |
| 20 | -0.54 | 0.52 | -1.50% | 2.70% | 21.5% |
| 40 | -0.24 | 0.50 | -0.73% | 2.04% | 16.2% |
| 60 | -0.13 | 0.48 | -0.44% | 1.76% | 14.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | -0.10 | -0.04 | 0.10 | 0.03 | -0.13 | 0.00 | 0.05 | 0.08 | 0.08 | -0.07 | 0.01 | -0.08 | -0.07 | -0.01 | 0.07 | 0.15 | 0.06 | 0.08 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.06 | 1.86 | -4.24 | 1.86 | -4.24 | -0.81 | -1.32 |
| 2013 | 0.26 | 2.01 | -4.45 | 2.01 | -4.45 | 2.17 | 1.28 |
| 2014 | 0.34 | 1.50 | -3.87 | 1.50 | -3.87 | 1.35 | 0.90 |
| 2015 | -0.74 | -1.52 | -6.93 | -1.52 | -6.93 | 0.39 | -0.20 |
| 2016 | -0.03 | 0.75 | -4.40 | 0.75 | -4.40 | -0.37 | -1.16 |
| 2017 | 0.73 | 1.67 | -3.59 | 1.67 | -3.59 | -0.04 | -0.85 |
| 2018 | -0.25 | -0.14 | -5.59 | -0.14 | -5.59 | 0.60 | -0.18 |
| 2019 | 0.36 | 1.92 | -3.34 | 1.92 | -3.34 | 0.67 | -0.06 |
| 2020 | 0.26 | 0.25 | -3.81 | 0.25 | -3.81 | -0.11 | -0.68 |
| 2021 | -0.12 | -0.31 | -5.11 | -0.31 | -5.11 | 1.58 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: 25% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.59% against 1.72%).
- Against the market: long side 2.36% a year (Sharpe 0.80), short side -0.64% (Sharpe -0.21; positive = its names lagged the market); long share 137%. Raw: long 10.24%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.10% | 0.87 | 0.24 |
| mid | 15% | 0.26% | 0.20 | 0.30 |
| high | 21% | 0.37% | 0.29 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WDC@2004-01-02 | WDC | 0.118% | 6.8% | 2433 |
| OSTK@2004-01-02 | OSTK | -0.104% | -6.1% | 1804 |
| SGMO@2004-01-02 | SGMO | 0.098% | 5.7% | 1890 |
| FARO@2004-01-02 | FARO | 0.096% | 5.6% | 2436 |
| PLT@2004-01-02 | POLY | -0.093% | -5.4% | 2517 |
| SPPI@2004-01-02 | SPPI | 0.088% | 5.1% | 1592 |
| ILMN@2004-01-02 | ILMN | 0.087% | 5.1% | 2517 |
| ALNY@2004-05-28 | ALNY | 0.081% | 4.7% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.075% | -4.4% | 695 |
| PAMT@2012-03-22 | HEAR | 0.073% | 4.2% | 567 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00207 | 281.1% | 0.5812% | 3.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00273 | 168.1% | -0.4593% | -2.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00417 | 91.1% | 0.3797% | 2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00215 | 170.8% | 0.3664% | 2.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00297 | 121.7% | 0.3619% | 2.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00322 | 103.9% | 0.3345% | 1.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00307 | 101.1% | -0.3099% | -1.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00387 | 73.9% | -0.2857% | -1.7% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00340 | -82.8% | 0.2815% | 1.6% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00250 | 112.2% | -0.2800% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.21 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **57,402**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
