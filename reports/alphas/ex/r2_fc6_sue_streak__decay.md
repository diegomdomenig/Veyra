# r2_fc6_sue_streak__decay

The main score decayed linearly to 0 over 60 sessions from the release (fresh surprises weigh most).

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -131% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 2.38 |
| IC t-stat (Newey-West, 10 lags) | 7.33 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0067 / 7.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.40 |
| residual Sharpe after momentum and reversal | 0.40 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.44 |
| rank IC x 100 | 0.67 | 0.80 |
| IC t-stat | 7.33 | 6.98 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.25 |
| Sharpe, gross, best-net half-life | 0.19 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.12 |
| best-net half-life | 60 | 0 |
| style R² | 0.51 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.40** | 0.27 | -0.00 | 0.49 |
| unsmoothed (h0) | 0.54 | 0.40 | 0.27 | -0.00 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.19 | -0.01 | 0.03 | -0.01 | -0.04 | 0.59 | -0.01 | 0.25 | 0.19 | -0.23 | -0.27 | 0.04 | -0.14 | 0.34 | 0.51 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.54 | -0.25% | 0.96% | 7.6% |
| 2 | -0.21 | 0.31 | -0.37% | 0.67% | 5.3% |
| 5 | -0.26 | 0.18 | -0.45% | 0.52% | 4.1% |
| 10 | -0.21 | 0.16 | -0.37% | 0.41% | 3.2% |
| 20 | -0.21 | 0.13 | -0.37% | 0.36% | 2.8% |
| 40 | -0.17 | 0.14 | -0.31% | 0.33% | 2.6% |
| 60 | -0.12 | 0.19 | -0.21% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.58 | 0.56 | 0.55 | 0.52 | 0.53 | 0.53 | 0.52 | 0.51 | 0.49 | 0.49 | 0.47 | 0.48 | 0.45 | 0.45 | 0.44 | 0.44 | 0.42 | 0.41 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.94 | 1.43 | 0.49 | 1.43 | 0.49 | 0.44 | 0.04 |
| 2013 | 0.63 | 0.40 | -0.73 | 0.40 | -0.73 | -0.73 | -1.19 |
| 2014 | 0.59 | 0.88 | -0.36 | 0.88 | -0.36 | 1.44 | 0.95 |
| 2015 | 1.41 | 1.85 | 1.15 | 1.85 | 1.15 | 1.55 | 1.24 |
| 2016 | 0.57 | -0.11 | -0.88 | -0.11 | -0.88 | -1.00 | -1.29 |
| 2017 | 1.31 | 2.45 | 1.57 | 2.45 | 1.57 | 0.46 | 0.12 |
| 2018 | 0.34 | 0.39 | -0.63 | 0.39 | -0.63 | -0.14 | -0.51 |
| 2019 | -0.21 | -1.45 | -2.28 | -1.45 | -2.28 | -1.31 | -1.67 |
| 2020 | 0.15 | -0.74 | -1.10 | -0.74 | -1.10 | -0.44 | -0.66 |
| 2021 | 0.91 | 2.29 | 1.63 | 2.29 | 1.63 | 1.96 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: -131% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.95% against 0.95%).
- Against the market: long side 1.04% a year (Sharpe 0.90), short side -0.10% (Sharpe -0.09; positive = its names lagged the market); long share 110%. Raw: long 8.91%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.42% | 0.51 | 0.31 |
| mid | 19% | 0.19% | 0.22 | 0.33 |
| high | 37% | 0.35% | 0.37 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.060% | -6.3% | 882 |
| WTW@2004-01-02 | WW | 0.039% | 4.1% | 2189 |
| AA@2016-11-01 | AA | 0.039% | 4.1% | 890 |
| W@2014-10-02 | W | -0.037% | -3.8% | 1413 |
| OSTK@2004-01-02 | OSTK | 0.034% | 3.6% | 1839 |
| PAYC@2014-04-15 | PAYC | 0.029% | 3.1% | 1585 |
| IDXX@2004-01-02 | IDXX | 0.026% | 2.8% | 2384 |
| GPRO@2014-06-26 | GPRO | -0.026% | -2.8% | 1157 |
| PTCT@2013-06-20 | PTCT | 0.026% | 2.7% | 1631 |
| ATW@2004-01-02 |  | -0.026% | -2.7% | 1376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00079 | 281.1% | 0.2225% | 2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00111 | 199.7% | 0.2221% | 2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00070 | 295.4% | -0.2078% | -2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00096 | 151.2% | -0.1453% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00072 | 193.5% | 0.1396% | 1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00122 | 112.2% | -0.1363% | -1.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00146 | 92.5% | 0.1351% | 1.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00142 | -81.2% | -0.1152% | -1.2% | yes |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00183 | 58.7% | 0.1071% | 1.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00097 | 108.0% | -0.1049% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.53 | 0.85 |

## Trials

Trials in this window, every evaluation counted: **29,724**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
