# r2_fl73_surprisal_warning_score__only_b502

FL73 single component b502: minus the sum over the firm's 5.02 burst (two FL1 events in 42 sessions) events (known by 15:30, member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel cut at 952 sessions; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.02 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.06 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -238% / 11% / -43% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 2.02 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 44% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / 0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | -0.07 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | -0.07 |
| residual Sharpe after momentum and reversal | 0.02 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.17 |
| rank IC x 100 | 0.11 | -0.02 |
| IC t-stat | 2.02 | -0.40 |
| P&L t-stat, gross, unsmoothed | 0.33 | -0.21 |
| Sharpe, gross, best-net half-life | 0.12 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.49 |
| best-net half-life | 10 | 0 |
| style R² | 0.32 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.12 | **0.02** | 0.11 | -0.02 | 0.18 |
| unsmoothed (h0) | 0.11 | 0.02 | 0.11 | -0.03 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.05 | 0.29 | 0.08 | -0.10 | 0.05 | 0.41 | 0.08 | 0.32 | -0.00 | -0.20 | -0.27 | -0.26 | -0.33 | 0.22 | 0.32 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.11 | -0.40% | 0.29% | 2.3% |
| 2 | -0.33 | 0.12 | -0.38% | 0.26% | 2.1% |
| 5 | -0.32 | 0.12 | -0.37% | 0.26% | 2.0% |
| 10 | -0.31 | 0.12 | -0.36% | 0.25% | 2.0% |
| 20 | -0.33 | 0.10 | -0.38% | 0.25% | 2.0% |
| 40 | -0.36 | 0.06 | -0.42% | 0.24% | 1.9% |
| 60 | -0.38 | 0.03 | -0.45% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.11 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.20 | -0.27 | 0.13 | -0.36 | 0.13 | -0.34 |
| 2013 | -0.01 | -0.19 | -0.72 | -0.23 | -0.80 | -0.14 | -0.67 |
| 2014 | -0.12 | -1.55 | -2.08 | -1.58 | -2.15 | -1.52 | -2.05 |
| 2015 | 0.27 | 1.24 | 0.76 | 1.36 | 0.85 | 1.19 | 0.71 |
| 2016 | -0.38 | -1.50 | -1.97 | -1.54 | -2.04 | -1.51 | -1.97 |
| 2017 | 0.32 | 2.32 | 1.81 | 2.45 | 1.90 | 2.35 | 1.84 |
| 2018 | 0.23 | -0.01 | -0.48 | 0.02 | -0.48 | -0.02 | -0.49 |
| 2019 | 0.16 | 0.33 | -0.09 | 0.39 | -0.06 | 0.34 | -0.08 |
| 2020 | 0.25 | 0.37 | 0.01 | 0.15 | -0.23 | 0.39 | 0.03 |
| 2021 | 0.31 | -0.05 | -0.42 | 0.03 | -0.36 | -0.06 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.12

- Top 1% of name-days: -238% of the gross P&L (11% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.06% against 0.14%).
- Against the market: long side 0.12% a year (Sharpe 0.19), short side 0.03% (Sharpe 0.04; positive = its names lagged the market); long share 80%. Raw: long 7.98%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 288% | 0.40% | 0.61 | 0.34 |
| mid | -21% | -0.03% | -0.04 | 0.34 |
| high | -167% | -0.24% | -0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.031% | -21.7% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.030% | -21.4% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.029% | -20.9% | 2331 |
| BLUE@2013-06-19 | BLUE | 0.029% | 20.4% | 1868 |
| MGNX@2013-10-10 | MGNX | -0.029% | -20.3% | 1742 |
| DDS@2004-01-02 | DDS | 0.028% | 19.6% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.027% | 19.4% | 903 |
| AMD@2004-01-02 | AMD | -0.026% | -18.4% | 1532 |
| BYD@2004-01-02 | BYD | 0.025% | 18.0% | 2517 |
| MAXR@2017-10-10 | MAXR | -0.025% | -17.7% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2181% | -15.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00054 | 281.1% | 0.1510% | 10.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1444% | 10.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00060 | 199.7% | 0.1199% | 8.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00103 | 112.4% | -0.1163% | -8.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00120 | 95.2% | -0.1145% | -8.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00071 | 146.0% | -0.1039% | -7.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00051 | 193.5% | 0.0988% | 7.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00066 | 145.0% | 0.0963% | 6.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00055 | 172.2% | 0.0954% | 6.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -284% of the gross P&L (11% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.05% against 0.13%).
- Against the market: long side 0.12% a year (Sharpe 0.18), short side 0.02% (Sharpe 0.03; positive = its names lagged the market); long share 83%. Raw: long 7.98%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 332% | 0.43% | 0.66 | 0.34 |
| mid | -42% | -0.05% | -0.08 | 0.34 |
| high | -191% | -0.25% | -0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.031% | -23.8% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.030% | 22.9% | 1868 |
| UNFI@2004-01-02 | UNFI | -0.030% | -22.8% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.029% | -21.9% | 2331 |
| DDS@2004-01-02 | DDS | 0.027% | 21.1% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.027% | 20.8% | 903 |
| BYD@2004-01-02 | BYD | 0.025% | 19.3% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.025% | -19.1% | 1742 |
| AMD@2004-01-02 | AMD | -0.025% | -19.0% | 1532 |
| RUN@2015-08-05 | RUN | -0.025% | -18.9% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00092 | 230.9% | -0.2135% | -16.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00055 | 281.1% | 0.1535% | 11.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00048 | 295.4% | 0.1423% | 10.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00062 | 199.7% | 0.1244% | 9.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00102 | 112.4% | -0.1148% | -8.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00118 | 95.2% | -0.1122% | -8.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00057 | 172.2% | 0.0987% | 7.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00067 | 146.0% | -0.0979% | -7.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00050 | 193.5% | 0.0963% | 7.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00066 | 145.0% | 0.0957% | 7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.06 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **63,170**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
