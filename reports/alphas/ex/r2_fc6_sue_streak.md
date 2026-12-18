# r2_fc6_sue_streak

sign(eps_sue) x min(L, 6)/6 x min(|eps_sue|, 3)/3, L = run of same-sign seasonal EPS surprises ending now (cap 8, a missing quarter breaks it); held 60 sessions from the release (FC6 a).

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -193% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 2.35 |
| IC t-stat (Newey-West, 10 lags) | 7.22 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0067 / 7.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.29 |
| residual Sharpe after momentum and reversal | 0.20 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.33 |
| rank IC x 100 | 0.67 | 0.81 |
| IC t-stat | 7.22 | 6.92 |
| P&L t-stat, gross, unsmoothed | 1.35 | 0.90 |
| Sharpe, gross, best-net half-life | 0.18 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.20** | 0.28 | 0.00 | 0.50 |
| unsmoothed (h0) | 0.41 | 0.20 | 0.28 | 0.00 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.19 | -0.01 | 0.03 | -0.01 | -0.04 | 0.59 | -0.02 | 0.25 | 0.19 | -0.23 | -0.27 | 0.04 | -0.15 | 0.34 | 0.50 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.41 | -0.42% | 0.90% | 7.2% |
| 2 | -0.30 | 0.17 | -0.53% | 0.59% | 4.7% |
| 5 | -0.31 | 0.09 | -0.56% | 0.47% | 3.7% |
| 10 | -0.23 | 0.11 | -0.42% | 0.38% | 3.0% |
| 20 | -0.21 | 0.11 | -0.39% | 0.34% | 2.7% |
| 40 | -0.18 | 0.13 | -0.33% | 0.32% | 2.5% |
| 60 | -0.13 | 0.18 | -0.23% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.59 | 0.55 | 0.54 | 0.51 | 0.52 | 0.51 | 0.50 | 0.49 | 0.47 | 0.48 | 0.47 | 0.47 | 0.45 | 0.45 | 0.43 | 0.43 | 0.42 | 0.42 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.99 | 1.36 | 0.48 | 1.36 | 0.48 | 0.43 | 0.05 |
| 2013 | 0.58 | 0.03 | -1.03 | 0.03 | -1.03 | -0.76 | -1.21 |
| 2014 | 0.65 | 0.92 | -0.25 | 0.92 | -0.25 | 1.40 | 0.91 |
| 2015 | 1.40 | 1.88 | 1.20 | 1.88 | 1.20 | 1.50 | 1.20 |
| 2016 | 0.57 | -0.33 | -1.06 | -0.33 | -1.06 | -1.05 | -1.33 |
| 2017 | 1.37 | 2.36 | 1.53 | 2.36 | 1.53 | 0.39 | 0.04 |
| 2018 | 0.28 | -0.14 | -1.11 | -0.14 | -1.11 | -0.13 | -0.50 |
| 2019 | -0.23 | -1.50 | -2.29 | -1.50 | -2.29 | -1.27 | -1.62 |
| 2020 | 0.05 | -0.96 | -1.31 | -0.96 | -1.31 | -0.46 | -0.68 |
| 2021 | 1.02 | 2.34 | 1.76 | 2.34 | 1.76 | 1.99 | 1.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: -193% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.75% against 0.73%).
- Against the market: long side 0.99% a year (Sharpe 0.86), short side -0.27% (Sharpe -0.26; positive = its names lagged the market); long share 137%. Raw: long 8.86%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.35% | 0.43 | 0.31 |
| mid | 23% | 0.17% | 0.19 | 0.33 |
| high | 29% | 0.22% | 0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.068% | -9.2% | 882 |
| W@2014-10-02 | W | -0.044% | -6.0% | 1413 |
| AA@2016-11-01 | AA | 0.041% | 5.5% | 890 |
| WTW@2004-01-02 | WW | 0.035% | 4.7% | 2189 |
| OSTK@2004-01-02 | OSTK | 0.033% | 4.4% | 1839 |
| PAYC@2014-04-15 | PAYC | 0.030% | 4.1% | 1585 |
| IDXX@2004-01-02 | IDXX | 0.029% | 4.0% | 2384 |
| GPRO@2014-06-26 | GPRO | -0.027% | -3.7% | 1157 |
| UNFI@2004-01-02 | UNFI | 0.027% | 3.7% | 1057 |
| MSTR@2004-01-02 | MSTR | -0.027% | -3.7% | 2321 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00104 | 199.7% | 0.2073% | 2.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00061 | 281.1% | 0.1706% | 2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00058 | 295.4% | -0.1700% | -2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00093 | 151.2% | -0.1401% | -1.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00118 | 112.2% | -0.1327% | -1.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00143 | 92.5% | 0.1323% | 1.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00162 | -81.2% | -0.1319% | -1.8% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00067 | 193.5% | 0.1305% | 1.8% |  |
| 2012-02-02 | GMCR@2004-01-02 | GMCR | 0.00539 | 23.8% | 0.1286% | 1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00095 | 130.0% | 0.1234% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.55 | 0.85 |

## Trials

Trials in this window, every evaluation counted: **46,636**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
