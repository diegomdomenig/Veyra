# r2_fc6_sue_streak__h120

The main score held 120 sessions from the release (into the next quarter).

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.04 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -241% / 12% / -10% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 2.23 |
| IC t-stat (Newey-West, 10 lags) | 6.80 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0062 / 6.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.21 |
| residual Sharpe after momentum and reversal | 0.04 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.23 |
| rank IC x 100 | 0.61 | 0.75 |
| IC t-stat | 6.80 | 6.59 |
| P&L t-stat, gross, unsmoothed | 0.95 | 0.63 |
| Sharpe, gross, best-net half-life | 0.18 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.11 |
| best-net half-life | 60 | 0 |
| style R² | 0.50 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.04** | 0.28 | 0.00 | 0.50 |
| unsmoothed (h0) | 0.30 | 0.04 | 0.28 | 0.00 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.19 | -0.02 | 0.02 | -0.01 | -0.05 | 0.59 | -0.02 | 0.25 | 0.19 | -0.23 | -0.27 | 0.04 | -0.15 | 0.34 | 0.50 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.30 | -0.23% | 0.51% | 4.1% |
| 2 | -0.24 | 0.13 | -0.44% | 0.42% | 3.4% |
| 5 | -0.28 | 0.08 | -0.51% | 0.39% | 3.1% |
| 10 | -0.27 | 0.07 | -0.49% | 0.37% | 2.9% |
| 20 | -0.24 | 0.09 | -0.43% | 0.34% | 2.7% |
| 40 | -0.17 | 0.15 | -0.30% | 0.32% | 2.5% |
| 60 | -0.12 | 0.18 | -0.22% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.55 | 0.53 | 0.52 | 0.50 | 0.50 | 0.49 | 0.49 | 0.48 | 0.45 | 0.46 | 0.46 | 0.46 | 0.44 | 0.44 | 0.44 | 0.44 | 0.43 | 0.43 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.89 | 1.05 | 0.50 | 1.05 | 0.50 | 0.38 | -0.00 |
| 2013 | 0.59 | 0.26 | -0.41 | 0.26 | -0.41 | -0.60 | -1.05 |
| 2014 | 0.65 | 1.11 | 0.35 | 1.11 | 0.35 | 1.55 | 1.05 |
| 2015 | 1.39 | 1.83 | 1.40 | 1.83 | 1.40 | 1.50 | 1.19 |
| 2016 | 0.49 | -0.40 | -0.87 | -0.40 | -0.87 | -1.01 | -1.29 |
| 2017 | 1.23 | 1.73 | 1.19 | 1.73 | 1.19 | 0.31 | -0.05 |
| 2018 | 0.19 | -0.56 | -1.17 | -0.56 | -1.17 | -0.13 | -0.50 |
| 2019 | -0.33 | -1.83 | -2.37 | -1.83 | -2.37 | -1.29 | -1.65 |
| 2020 | 0.04 | -0.93 | -1.19 | -0.93 | -1.19 | -0.48 | -0.70 |
| 2021 | 0.97 | 2.21 | 1.82 | 2.21 | 1.82 | 2.01 | 1.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: -241% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.50% against 0.53%).
- Against the market: long side 0.76% a year (Sharpe 0.68), short side -0.24% (Sharpe -0.24; positive = its names lagged the market); long share 145%. Raw: long 8.63%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.19% | 0.22 | 0.31 |
| mid | 39% | 0.21% | 0.24 | 0.34 |
| high | 25% | 0.13% | 0.14 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.050% | -9.4% | 985 |
| WTW@2004-01-02 | WW | 0.037% | 7.0% | 2411 |
| AA@2016-11-01 | AA | 0.036% | 6.9% | 933 |
| TWLO@2016-06-23 | TWLO | -0.031% | -5.9% | 1108 |
| PAYC@2014-04-15 | PAYC | 0.029% | 5.5% | 1676 |
| NFLX@2004-01-02 | NFLX | 0.028% | 5.4% | 2517 |
| W@2014-10-02 | W | -0.028% | -5.3% | 1546 |
| STRP@2013-08-01 |  | -0.027% | -5.0% | 565 |
| PANW@2012-07-20 | PANW | -0.026% | -4.8% | 2038 |
| CENX@2004-01-02 | CENX | -0.025% | -4.7% | 1893 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00098 | 199.7% | 0.1958% | 3.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00061 | 281.1% | 0.1710% | 3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00090 | 151.2% | -0.1366% | -2.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00118 | 110.5% | 0.1308% | 2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00067 | 193.5% | 0.1305% | 2.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00139 | 92.5% | 0.1288% | 2.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00110 | 112.2% | -0.1236% | -2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00040 | 295.4% | -0.1188% | -2.2% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00190 | 58.7% | 0.1113% | 2.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00089 | 124.5% | 0.1102% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.55 | 0.78 |

## Trials

Trials in this window, every evaluation counted: **47,574**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
