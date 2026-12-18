# r2_ps18_lowvol_move_rev__int

Interaction alone: + sum of clip(av, -1, 1) * z over the last 3 days / sqrt 3 (the main minus the plain reversal; positive = heavy-volume moves continue, thin ones revert).

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.12 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.05 / -0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 226% / 15% / 55% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.35 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -2.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -1.70 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 10.1% |
| cost-model cost a year | 3.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.36 | -0.28 |
| residual Sharpe after momentum and reversal | 0.12 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | -0.01 |
| rank IC x 100 | -0.14 | -0.17 |
| IC t-stat | -2.35 | -2.68 |
| P&L t-stat, gross, unsmoothed | -1.10 | -0.87 |
| Sharpe, gross, best-net half-life | 0.17 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **0.12** | 0.23 | -0.09 | 0.32 |
| unsmoothed (h0) | -0.36 | 0.05 | 0.00 | -0.18 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | 0.23 | -0.03 | -0.00 | -0.08 | 0.51 | 0.11 | 0.12 | 0.18 | -0.24 | -0.23 | -0.28 | -0.19 | 0.11 | 0.38 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.31 | -0.36 | -9.58% | 8.86% | 70.3% |
| 2 | -4.51 | -0.47 | -6.46% | 5.54% | 44.0% |
| 5 | -3.21 | -0.48 | -4.85% | 3.88% | 30.8% |
| 10 | -2.40 | -0.43 | -3.77% | 2.85% | 22.6% |
| 20 | -1.64 | -0.25 | -2.74% | 2.07% | 16.4% |
| 40 | -0.95 | 0.02 | -1.74% | 1.51% | 12.0% |
| 60 | -0.62 | 0.17 | -1.20% | 1.27% | 10.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.16 | -0.12 | -0.13 | -0.11 | -0.10 | -0.09 | -0.06 | -0.10 | -0.07 | -0.13 | -0.07 | -0.11 | -0.10 | -0.06 | -0.04 | 0.00 | -0.05 | -0.06 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.44 | -1.26 | -2.08 | -2.59 | -12.07 | -1.26 | -2.08 |
| 2013 | -0.20 | 1.40 | 0.30 | -0.10 | -11.15 | 1.40 | 0.30 |
| 2014 | -0.09 | 1.47 | 0.63 | 0.13 | -7.65 | 1.47 | 0.63 |
| 2015 | -0.11 | 0.23 | -0.57 | -0.43 | -8.19 | 0.23 | -0.57 |
| 2016 | 0.13 | 0.22 | -0.85 | 0.51 | -7.06 | 0.22 | -0.85 |
| 2017 | -0.08 | 0.53 | -0.35 | 0.35 | -8.59 | 0.53 | -0.35 |
| 2018 | -0.48 | 1.28 | 0.41 | -2.28 | -11.09 | 1.28 | 0.41 |
| 2019 | -0.06 | -0.72 | -1.65 | 0.17 | -8.61 | -0.72 | -1.65 |
| 2020 | 0.16 | -0.66 | -1.20 | -0.34 | -4.59 | -0.66 | -1.20 |
| 2021 | -0.22 | 0.13 | -0.51 | 0.09 | -4.81 | 0.13 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: 226% of the gross P&L (15% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.10% against 0.32%).
- Against the market: long side 0.31% a year (Sharpe 0.24), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 95%. Raw: long 8.17%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 195% | 0.62% | 0.52 | 0.35 |
| mid | -7% | -0.02% | -0.02 | 0.34 |
| high | -88% | -0.28% | -0.25 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | -0.090% | -28.2% | 40 |
| GME@2004-01-02 | GME | 0.078% | 24.4% | 2285 |
| TSLA@2010-06-29 | TSLA | 0.048% | 14.9% | 2517 |
| EROS@2013-11-13 | EROS | 0.046% | 14.5% | 963 |
| TNDM@2013-11-14 | TNDM | 0.044% | 13.6% | 903 |
| ICPT@2012-10-11 | ICPT | 0.044% | 13.6% | 2014 |
| MARA@2014-07-28 | MARA | 0.037% | 11.4% | 251 |
| WTW@2004-01-02 | WW | 0.036% | 11.4% | 2411 |
| FLGT@2016-09-29 | FLGT | -0.035% | -11.1% | 442 |
| GEB@2004-01-02 | INO | -0.032% | -10.0% | 1305 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00615 | 140.1% | -0.8623% | -26.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00142 | 281.1% | 0.3980% | 12.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00305 | 85.8% | 0.2622% | 8.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00227 | 110.5% | 0.2504% | 7.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00363 | 68.6% | 0.2492% | 7.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00176 | 134.8% | 0.2376% | 7.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00206 | 109.7% | 0.2265% | 7.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00149 | 146.0% | 0.2174% | 6.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00065 | 295.4% | -0.1927% | -6.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00095 | 199.7% | 0.1907% | 6.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: 41% of the gross P&L (11% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe -0.45 (return a year -0.57% against -0.47%).
- Against the market: long side -0.26% a year (Sharpe -0.34), short side -0.21% (Sharpe -0.28; positive = its names lagged the market); long share 56%. Raw: long 7.62%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | -0.37% | -0.47 | 0.34 |
| mid | 34% | -0.16% | -0.21 | 0.34 |
| high | -12% | 0.06% | 0.08 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.031% | -6.6% | 2285 |
| ITCI@2014-01-31 | ITCI | -0.029% | 6.3% | 1595 |
| BLUE@2013-06-19 | BLUE | 0.027% | -5.9% | 1868 |
| BLI@2004-01-02 | BIG | -0.027% | 5.7% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.026% | -5.5% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.025% | -5.4% | 2180 |
| ALLK@2018-07-19 | ALLK | 0.025% | -5.4% | 609 |
| BCEI@2011-12-15 |  | 0.024% | -5.2% | 1572 |
| SCHN@2004-01-02 | SCHN | 0.024% | -5.2% | 2517 |
| DVN@2004-01-02 | DVN | 0.024% | -5.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00091 | 281.1% | 0.2554% | -5.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1959% | 4.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00110 | 140.1% | -0.1540% | 3.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00104 | 146.0% | 0.1512% | -3.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00094 | 145.0% | -0.1367% | 2.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00111 | 119.6% | -0.1327% | 2.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00107 | 121.7% | -0.1296% | 2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00075 | 170.8% | -0.1285% | 2.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00074 | 172.2% | -0.1275% | 2.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00089 | 124.5% | 0.1109% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.13 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **17,124**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
