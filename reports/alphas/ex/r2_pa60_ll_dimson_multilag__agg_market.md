# r2_pa60_ll_dimson_multilag__agg_market

PA60 with the market aggregate alone (Dimson's form: lags 2-4 of the leave-one-out equal-weighted market).

Family PX-A, catalogue idea PA60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / 46% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.83 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.31 |
| Sharpe, net, traded one session later | -1.91 |
| Sharpe, net of the cost model ($100M) | -4.49 |
| annual return, net of 5 bps | -3.35% |
| daily turnover | 17.4% |
| cost-model cost a year | 7.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.42% / -0.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.30 |
| residual Sharpe after momentum and reversal | 0.45 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.26 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 0.66 | 0.50 |
| P&L t-stat, gross, unsmoothed | 1.45 | 0.96 |
| Sharpe, gross, best-net half-life | -0.50 | -0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.83 | -1.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.45** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.44 | 0.45 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | 0.02 | -0.04 | 0.05 | -0.02 | 0.04 | -0.06 | -0.04 | 0.02 | 0.04 | 0.03 | 0.04 | 0.02 | 0.05 | 0.02 | -1.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.31 | 0.44 | -16.39% | 16.91% | 134.2% |
| 2 | -6.37 | 0.10 | -11.55% | 11.47% | 91.1% |
| 5 | -4.75 | 0.04 | -8.57% | 8.38% | 66.5% |
| 10 | -3.64 | -0.11 | -6.53% | 6.08% | 48.3% |
| 20 | -2.65 | -0.23 | -4.69% | 4.04% | 32.0% |
| 40 | -2.08 | -0.45 | -3.76% | 2.69% | 21.4% |
| 60 | -1.83 | -0.50 | -3.35% | 2.19% | 17.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.00 | 0.06 | 0.02 | 0.04 | -0.01 | 0.14 | 0.02 | -0.04 | -0.05 | -0.11 | -0.18 | 0.08 | 0.10 | 0.04 | 0.07 | 0.08 | -0.07 | -0.11 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 1.25 | -12.95 | 1.25 | -12.95 | 0.55 | -1.48 |
| 2013 | 0.47 | 1.78 | -14.27 | 1.78 | -14.27 | 0.74 | -0.58 |
| 2014 | 0.13 | 0.52 | -13.07 | 0.52 | -13.07 | -1.42 | -2.99 |
| 2015 | -0.19 | -0.60 | -11.41 | -0.60 | -11.41 | -0.38 | -2.06 |
| 2016 | -0.32 | -0.55 | -11.76 | -0.55 | -11.76 | 1.60 | 0.20 |
| 2017 | -0.03 | 0.77 | -12.85 | 0.77 | -12.85 | -1.05 | -2.85 |
| 2018 | 0.35 | 1.16 | -10.25 | 1.16 | -10.25 | 0.25 | -1.14 |
| 2019 | -0.13 | 0.91 | -11.43 | 0.91 | -11.43 | -0.85 | -2.00 |
| 2020 | 0.09 | 0.02 | -5.99 | 0.02 | -5.99 | -2.07 | -3.00 |
| 2021 | -0.01 | 0.64 | -5.84 | 0.64 | -5.84 | -1.12 | -2.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.65% against 0.77%).
- Against the market: long side 0.59% a year (Sharpe 0.58), short side 0.18% (Sharpe 0.18; positive = its names lagged the market); long share 77%. Raw: long 8.47%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.25% | 0.23 | 0.35 |
| mid | 47% | 0.36% | 0.38 | 0.34 |
| high | 21% | 0.16% | 0.16 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.062% | 8.0% | 1951 |
| NKTR@2004-01-02 | NKTR | 0.039% | 5.1% | 2511 |
| WTW@2004-01-02 | WW | 0.039% | 5.1% | 2411 |
| STMP@2004-01-02 | STMP | 0.034% | 4.5% | 2408 |
| DERM@2014-10-03 | DERM | 0.032% | 4.1% | 732 |
| CSTM@2013-05-23 | CSTM | 0.031% | 4.1% | 1702 |
| BOOT@2014-10-30 | BOOT | 0.031% | 4.0% | 1471 |
| SABR@2014-04-17 | SABR | 0.030% | 3.9% | 1701 |
| EBIX@2004-01-02 | EBIX | 0.029% | 3.8% | 2517 |
| THO@2004-01-02 | THO | 0.029% | 3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00081 | 295.4% | 0.2391% | 3.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00148 | 101.1% | 0.1501% | 2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00087 | 172.2% | -0.1499% | -2.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00160 | 92.5% | 0.1480% | 1.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00152 | 95.2% | -0.1444% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00083 | 171.6% | -0.1424% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00090 | 151.2% | 0.1366% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00070 | 193.5% | 0.1351% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00063 | 199.7% | 0.1268% | 1.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00179 | 68.1% | -0.1215% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.15 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **90,575**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
