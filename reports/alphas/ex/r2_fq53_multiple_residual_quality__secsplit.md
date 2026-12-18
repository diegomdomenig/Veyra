# r2_fq53_multiple_residual_quality__secsplit

As the main score fitted separately per 1-digit SIC sector and size half (1,000 largest by previous-close market cap and the rest).

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 12% / -98% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -0.97 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.67 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 5.6% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / -0.60% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 63% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.27 |
| residual Sharpe after momentum and reversal | 0.48 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.22 |
| rank IC x 100 | -0.13 | -0.27 |
| IC t-stat | -0.97 | -1.69 |
| P&L t-stat, gross, unsmoothed | 0.67 | 0.80 |
| Sharpe, gross, best-net half-life | 0.24 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.57 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.24 | **0.48** | -0.30 | 0.05 | 0.35 |
| unsmoothed (h0) | 0.24 | 0.48 | -0.30 | 0.05 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.33 | -0.00 | -0.04 | 0.01 | -0.58 | -0.07 | -0.44 | -0.02 | 0.34 | 0.37 | 0.45 | 0.43 | -0.21 | 0.57 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.24 | -0.39% | 0.70% | 5.6% |
| 2 | -0.17 | 0.11 | -0.41% | 0.43% | 3.4% |
| 5 | -0.21 | 0.05 | -0.50% | 0.36% | 2.9% |
| 10 | -0.25 | -0.01 | -0.60% | 0.32% | 2.5% |
| 20 | -0.29 | -0.07 | -0.70% | 0.29% | 2.3% |
| 40 | -0.31 | -0.09 | -0.76% | 0.28% | 2.2% |
| 60 | -0.31 | -0.09 | -0.75% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.16 | -0.18 | -0.19 | -0.20 | -0.19 | -0.20 | -0.19 | -0.20 | -0.21 | -0.21 | -0.23 | -0.23 | -0.25 | -0.25 | -0.26 | -0.26 | -0.26 | -0.26 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.73 | 0.18 | 0.73 | 0.18 | 0.73 | 0.18 |
| 2013 | 0.35 | 0.64 | -0.00 | 0.64 | -0.00 | 0.64 | -0.00 |
| 2014 | 0.39 | 1.32 | 0.82 | 1.32 | 0.82 | 1.32 | 0.82 |
| 2015 | -0.55 | 0.01 | -0.41 | 0.01 | -0.41 | 0.01 | -0.41 |
| 2016 | 0.58 | 2.00 | 1.51 | 2.00 | 1.51 | 2.00 | 1.51 |
| 2017 | -0.17 | -0.12 | -0.61 | -0.12 | -0.61 | -0.12 | -0.61 |
| 2018 | -0.47 | -0.84 | -1.27 | -0.84 | -1.27 | -0.84 | -1.27 |
| 2019 | -0.50 | -0.10 | -0.46 | -0.10 | -0.46 | -0.10 | -0.46 |
| 2020 | -0.97 | -1.01 | -1.33 | -1.01 | -1.33 | -1.01 | -1.33 |
| 2021 | 0.13 | 0.94 | 0.64 | 0.94 | 0.64 | 0.94 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.24

- Top 1% of name-days: 79% of the gross P&L (12% of the absolute contributions); top 10 names: -98%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.45% against 0.56%).
- Against the market: long side 1.16% a year (Sharpe 0.86), short side -0.60% (Sharpe -0.28; positive = its names lagged the market); long share 207%. Raw: long 9.04%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.03% | -0.03 | 0.32 |
| mid | 45% | 0.25% | 0.20 | 0.34 |
| high | 60% | 0.34% | 0.23 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | -0.068% | -12.2% | 1868 |
| TSLA@2010-06-29 | TSLA | -0.065% | -11.7% | 2478 |
| IMMU@2004-01-02 |  | -0.062% | -11.0% | 781 |
| MPWR@2004-11-19 | MPWR | -0.056% | -9.9% | 2468 |
| TWP@2004-01-02 | TREX | -0.052% | -9.4% | 2455 |
| RUN@2015-08-05 | RUN | -0.051% | -9.1% | 1300 |
| CREE@2004-01-02 | WOLF | -0.050% | -9.0% | 2517 |
| RGEN@2004-01-02 | RGEN | -0.049% | -8.7% | 1911 |
| ENPH@2012-03-30 | ENPH | -0.048% | -8.6% | 989 |
| LULU@2007-07-30 | LULU | -0.048% | -8.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00123 | 230.9% | 0.2850% | 5.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00168 | 168.1% | -0.2819% | -5.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00187 | 114.4% | -0.2139% | -3.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00178 | 112.2% | 0.1996% | 3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00139 | 130.4% | 0.1819% | 3.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00176 | 101.1% | -0.1780% | -3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00102 | 172.2% | 0.1749% | 3.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00174 | 96.0% | -0.1672% | -3.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00217 | 76.3% | -0.1655% | -3.0% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00419 | 38.4% | -0.1611% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | 0.01 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **68,434**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
