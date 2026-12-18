# r2_nw19_news_day_momentum__ctrl_signmom

Control (frog in the pan, no news input): z of the number of up days minus down days of ar in rows t-252 .. t-22, main's names.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -79% / 13% / 20% |
| rank IC (1 session ahead), mean | 0.0117 |
| IC information ratio, annualised | 2.15 |
| IC t-stat (Newey-West, 10 lags) | 7.27 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0117 / 7.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.57% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.98% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.43 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.61 | 0.42 |
| residual Sharpe after momentum and reversal | 0.64 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.46 |
| rank IC x 100 | 1.17 | 1.20 |
| IC t-stat | 7.27 | 6.31 |
| P&L t-stat, gross, unsmoothed | 2.03 | 1.42 |
| Sharpe, gross, best-net half-life | 0.58 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.24 |
| best-net half-life | 5 | 5 |
| style R² | 0.80 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.64** | 0.81 | 0.01 | 0.83 |
| unsmoothed (h0) | 0.61 | 0.64 | 0.81 | 0.01 | 0.83 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.11 | 0.03 | -0.02 | -0.08 | 0.85 | -0.02 | 0.42 | 0.17 | -0.35 | -0.36 | -0.25 | -0.27 | 0.31 | 0.80 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.61 | 0.92% | 1.29% | 10.3% |
| 2 | 0.38 | 0.61 | 1.53% | 0.66% | 5.3% |
| 5 | 0.39 | 0.58 | 1.57% | 0.51% | 4.0% |
| 10 | 0.34 | 0.52 | 1.36% | 0.43% | 3.4% |
| 20 | 0.36 | 0.52 | 1.38% | 0.37% | 3.0% |
| 40 | 0.28 | 0.44 | 1.06% | 0.34% | 2.7% |
| 60 | 0.26 | 0.41 | 0.95% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.17 | 1.16 | 1.16 | 1.16 | 1.15 | 1.15 | 1.15 | 1.15 | 1.13 | 1.11 | 1.11 | 1.10 | 1.09 | 1.09 | 1.08 | 1.08 | 1.08 | 1.09 | 1.08 | 1.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.85 | 0.62 | 0.04 | 0.62 | 0.04 | 0.64 | 0.37 |
| 2013 | 0.75 | 0.65 | -0.04 | 0.65 | -0.04 | 0.62 | 0.30 |
| 2014 | 1.05 | 1.07 | 0.32 | 1.07 | 0.32 | 0.69 | 0.34 |
| 2015 | 1.98 | 1.54 | 1.20 | 1.54 | 1.20 | 1.53 | 1.36 |
| 2016 | 0.23 | -0.76 | -1.20 | -0.76 | -1.20 | -0.74 | -0.96 |
| 2017 | 1.55 | 1.47 | 0.96 | 1.47 | 0.96 | 1.31 | 1.06 |
| 2018 | 1.65 | 1.45 | 1.05 | 1.45 | 1.05 | 1.44 | 1.23 |
| 2019 | 0.64 | 0.06 | -0.31 | 0.06 | -0.31 | -0.04 | -0.22 |
| 2020 | 1.59 | 0.58 | 0.35 | 0.58 | 0.35 | 0.54 | 0.42 |
| 2021 | 1.40 | 0.28 | -0.04 | 0.28 | -0.04 | 0.47 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: -79% of the gross P&L (13% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.59% against 2.46%).
- Against the market: long side 1.49% a year (Sharpe 0.55), short side 0.94% (Sharpe 0.42; positive = its names lagged the market); long share 61%. Raw: long 9.36%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.54% | 0.58 | 0.14 |
| mid | 41% | 1.00% | 0.58 | 0.33 |
| high | 37% | 0.92% | 0.38 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.084% | 3.4% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.070% | 2.8% | 1896 |
| SHOP@2015-05-21 | SHOP | 0.064% | 2.6% | 1407 |
| ENPH@2012-03-30 | ENPH | 0.064% | 2.6% | 989 |
| ARIA@2004-01-02 |  | 0.058% | 2.3% | 1257 |
| AMC@2013-12-18 | AMC | -0.057% | -2.3% | 1491 |
| PCYC@2004-01-02 |  | 0.055% | 2.2% | 856 |
| NVDA@2004-01-02 | NVDA | 0.050% | 2.0% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.048% | 1.9% | 695 |
| COUP@2016-10-06 | COUP | 0.047% | 1.9% | 1058 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00114 | 295.4% | -0.3367% | -1.4% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00374 | 69.6% | 0.2603% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00200 | 130.0% | -0.2598% | -1.1% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00313 | 81.1% | -0.2541% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00260 | 95.2% | -0.2477% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00140 | 168.1% | -0.2356% | -1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00116 | 199.7% | 0.2321% | 0.9% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00308 | 72.9% | 0.2243% | 0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00304 | 70.5% | 0.2146% | 0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00211 | 97.6% | -0.2060% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.28 | 1.09 | 1.23 |

## Trials

Trials in this window, every evaluation counted: **71,437**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
