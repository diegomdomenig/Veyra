# r2_pr58_liq_shock__w63

LIQU with a 63-session current window against the 12 blocks before it.

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.63 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.52 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 12% / 20% |
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.90 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 3.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / 0.68% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.42 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.54 | 0.42 |
| residual Sharpe after momentum and reversal | 0.63 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.42 |
| rank IC x 100 | 0.62 | 0.79 |
| IC t-stat | 3.90 | 4.01 |
| P&L t-stat, gross, unsmoothed | 1.71 | 1.36 |
| Sharpe, gross, best-net half-life | 0.54 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.26 |
| best-net half-life | 10 | 5 |
| style R² | 0.82 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.55 | **0.63** | 0.67 | -0.05 | 0.83 |
| unsmoothed (h0) | 0.54 | 0.61 | 0.66 | -0.07 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.23 | 0.20 | 0.02 | -0.05 | 0.09 | 0.83 | 0.04 | 0.32 | 0.26 | -0.36 | -0.38 | -0.32 | -0.30 | 0.29 | 0.82 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.54 | 0.45% | 1.09% | 8.7% |
| 2 | 0.30 | 0.55 | 1.00% | 0.59% | 4.7% |
| 5 | 0.34 | 0.55 | 1.14% | 0.47% | 3.7% |
| 10 | 0.35 | 0.54 | 1.17% | 0.41% | 3.3% |
| 20 | 0.33 | 0.51 | 1.15% | 0.37% | 2.9% |
| 40 | 0.32 | 0.48 | 1.13% | 0.34% | 2.7% |
| 60 | 0.31 | 0.47 | 1.15% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.62 | 0.61 | 0.62 | 0.62 | 0.62 | 0.62 | 0.62 | 0.61 | 0.61 | 0.61 | 0.61 | 0.62 | 0.62 | 0.63 | 0.62 | 0.62 | 0.61 | 0.61 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 0.13 | -0.16 | 0.08 | -0.43 | 0.25 | -0.03 |
| 2013 | 0.35 | 0.63 | 0.21 | 0.49 | -0.33 | 0.72 | 0.35 |
| 2014 | 0.56 | 0.59 | 0.14 | 0.63 | -0.26 | 0.60 | 0.19 |
| 2015 | 1.55 | 1.53 | 1.34 | 1.49 | 1.14 | 1.52 | 1.35 |
| 2016 | -0.36 | -1.35 | -1.59 | -1.35 | -1.79 | -1.42 | -1.63 |
| 2017 | 0.48 | 1.35 | 1.02 | 1.19 | 0.53 | 1.41 | 1.11 |
| 2018 | 0.70 | 1.01 | 0.73 | 1.10 | 0.57 | 0.91 | 0.66 |
| 2019 | 0.13 | -0.37 | -0.56 | -0.43 | -0.76 | -0.33 | -0.50 |
| 2020 | 1.21 | 0.90 | 0.77 | 0.88 | 0.66 | 0.87 | 0.75 |
| 2021 | 0.91 | 1.64 | 1.37 | 1.81 | 1.27 | 1.45 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.55

- Top 1% of name-days: -11% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.73% against 1.86%).
- Against the market: long side 1.16% a year (Sharpe 0.61), short side 0.74% (Sharpe 0.47; positive = its names lagged the market); long share 61%. Raw: long 8.99%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.46% | -0.29 | 0.35 |
| mid | 60% | 1.11% | 0.72 | 0.34 |
| high | 65% | 1.21% | 1.00 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.049% | 2.7% | 565 |
| PENN@2004-01-02 | PENN | 0.046% | 2.5% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.043% | 2.3% | 903 |
| TSLA@2010-06-29 | TSLA | 0.041% | 2.2% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.037% | 2.0% | 695 |
| TGTX@2013-05-30 | TGTX | 0.032% | 1.7% | 1579 |
| OMI@2004-01-02 | OMI | 0.031% | 1.7% | 2367 |
| IMMU@2004-01-02 |  | 0.030% | 1.6% | 926 |
| TDOC@2015-07-01 | TDOC | 0.030% | 1.6% | 1342 |
| CD@2004-01-02 | CAR | 0.029% | 1.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00138 | 151.2% | 0.2085% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00104 | 193.5% | 0.2019% | 1.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00273 | 68.6% | 0.1876% | 1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00118 | 140.1% | 0.1660% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00173 | 95.2% | 0.1644% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00082 | 199.7% | 0.1634% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00125 | 130.0% | -0.1622% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00090 | 172.2% | 0.1542% | 0.8% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00163 | -73.9% | -0.1207% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00041 | 295.4% | 0.1197% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: -11% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.68% against 1.80%).
- Against the market: long side 1.04% a year (Sharpe 0.55), short side 0.80% (Sharpe 0.51; positive = its names lagged the market); long share 57%. Raw: long 8.88%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.37% | -0.23 | 0.35 |
| mid | 56% | 1.00% | 0.65 | 0.34 |
| high | 65% | 1.16% | 0.97 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.048% | 2.7% | 565 |
| PENN@2004-01-02 | PENN | 0.043% | 2.4% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.042% | 2.3% | 903 |
| TSLA@2010-06-29 | TSLA | 0.042% | 2.3% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.035% | 1.9% | 695 |
| TGTX@2013-05-30 | TGTX | 0.032% | 1.8% | 1579 |
| IMMU@2004-01-02 |  | 0.031% | 1.7% | 926 |
| GME@2004-01-02 | GME | 0.030% | 1.7% | 2285 |
| TDOC@2015-07-01 | TDOC | 0.029% | 1.6% | 1342 |
| OMI@2004-01-02 | OMI | 0.029% | 1.6% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00305 | 68.6% | 0.2094% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00106 | 193.5% | 0.2052% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00135 | 151.2% | 0.2046% | 1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00172 | 95.2% | 0.1642% | 0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00117 | 140.1% | 0.1633% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00081 | 199.7% | 0.1620% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00118 | 130.0% | -0.1540% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00086 | 172.2% | 0.1488% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00071 | 168.1% | -0.1201% | -0.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00142 | -81.2% | -0.1156% | -0.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.56 | 0.82 |

## Trials

Trials in this window, every evaluation counted: **36,136**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
