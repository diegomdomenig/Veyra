# r2_fs78_opinc_reclass_shift__gp_down

Gross-profit version, downward leg only (+|ro|): cost moved into cost of revenue.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.38** |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.37 / -0.42 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.32 / -0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -356% / 47% / -71% |
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.07 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.42 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -1.97% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.49% / -0.89% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.38 | -0.37 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.42 | -0.41 |
| residual Sharpe after momentum and reversal | -0.37 | -0.35 |
| Sharpe, gross, returns clipped at ±30% | -0.32 | -0.31 |
| rank IC x 100 | -0.36 | -0.49 |
| IC t-stat | -2.07 | -2.88 |
| P&L t-stat, gross, unsmoothed | -1.42 | -1.38 |
| Sharpe, gross, best-net half-life | -0.38 | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.49 |
| best-net half-life | 5 | 5 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.38 | **-0.37** | -0.08 | 0.04 | 0.01 |
| unsmoothed (h0) | -0.42 | -0.42 | -0.08 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | -0.08 | -0.03 | 0.07 | -0.02 | -0.10 | -0.05 | -0.03 | -0.03 | 0.03 | 0.05 | 0.10 | 0.05 | -0.04 | 0.03 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | -0.42 | -2.21% | 0.41% | 3.3% |
| 2 | -0.55 | -0.39 | -2.04% | 0.36% | 2.9% |
| 5 | -0.53 | -0.38 | -1.97% | 0.35% | 2.8% |
| 10 | -0.57 | -0.41 | -2.08% | 0.34% | 2.7% |
| 20 | -0.67 | -0.51 | -2.45% | 0.34% | 2.7% |
| 40 | -0.69 | -0.53 | -2.51% | 0.34% | 2.7% |
| 60 | -0.78 | -0.62 | -2.84% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.34 | -0.33 | -0.32 | -0.33 | -0.34 | -0.36 | -0.38 | -0.36 | -0.36 | -0.35 | -0.34 | -0.30 | -0.32 | -0.30 | -0.28 | -0.31 | -0.28 | -0.28 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | -1.22 | -1.38 | -1.28 | -1.46 | -1.22 | -1.38 |
| 2013 | 0.24 | -0.60 | -0.80 | -0.59 | -0.80 | -0.60 | -0.80 |
| 2014 | 0.52 | 0.68 | 0.49 | 0.68 | 0.47 | 0.68 | 0.49 |
| 2015 | -1.35 | -1.38 | -1.54 | -1.37 | -1.56 | -1.38 | -1.54 |
| 2016 | 0.15 | 2.02 | 1.86 | 1.76 | 1.58 | 2.02 | 1.86 |
| 2017 | -0.21 | -1.38 | -1.51 | -1.27 | -1.42 | -1.38 | -1.51 |
| 2018 | -1.22 | 1.24 | 1.08 | 1.08 | 0.90 | 1.24 | 1.08 |
| 2019 | 0.08 | 0.02 | -0.20 | -0.16 | -0.41 | 0.02 | -0.20 |
| 2020 | -1.99 | -0.44 | -0.57 | -0.42 | -0.56 | -0.44 | -0.57 |
| 2021 | 0.42 | -1.70 | -1.84 | -1.76 | -1.92 | -1.70 | -1.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.38

- Top 1% of name-days: -356% of the gross P&L (47% of the absolute contributions); top 10 names: -71%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -1.17% against -1.40%).
- Against the market: long side -0.49% a year (Sharpe -0.13), short side -0.89% (Sharpe -0.55; positive = its names lagged the market); long share 36%. Raw: long 6.18%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | -0.08% | -0.03 | 0.33 |
| mid | -0% | 0.00% | 0.00 | 0.28 |
| high | 94% | -1.32% | -0.65 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVETV@2019-02-05 | CVET | 0.340% | -24.3% | 462 |
| TLRY@2018-07-19 | TLRY | -0.329% | 23.6% | 582 |
| BW@2015-07-01 | BW | -0.308% | 22.0% | 252 |
| PTC@2004-01-02 | PAR | 0.283% | -20.3% | 442 |
| CYBX@2004-01-02 | LIVN | 0.275% | -19.7% | 2194 |
| DNDN@2004-01-02 | DNDN | -0.271% | 19.4% | 166 |
| QLYS@2012-09-28 | QLYS | 0.258% | -18.5% | 1555 |
| NFLX@2004-01-02 | NFLX | 0.252% | -18.1% | 2269 |
| CHEF@2011-07-28 | CHEF | 0.252% | -18.0% | 705 |
| CPAA@2016-09-15 | SMPL | 0.243% | -17.4% | 705 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-10 | BW@2015-07-01 | BW | 0.02729 | -72.3% | -1.9735% | 14.2% |  |
| 2017-03-01 | BW@2015-07-01 | BW | 0.03463 | -37.4% | -1.2948% | 9.3% |  |
| 2020-04-27 | CVETV@2019-02-05 | CVET | 0.03540 | 32.5% | 1.1503% | -8.2% |  |
| 2020-03-24 | RNT@2004-01-02 | AAN | 0.03509 | 32.4% | 1.1362% | -8.1% |  |
| 2012-05-08 | DNDN@2004-01-02 | DNDN | 0.04243 | -25.1% | -1.0672% | 7.7% |  |
| 2012-05-03 | VCLK@2004-01-02 | VCLK | 0.04673 | -22.2% | -1.0383% | 7.4% |  |
| 2018-10-10 | ESL@2004-01-02 | ESL | 0.03235 | 30.0% | 0.9699% | -7.0% |  |
| 2017-02-28 | USTR@2004-01-02 | ESND | 0.03415 | -27.9% | -0.9524% | 6.8% |  |
| 2019-11-07 | COMM@2013-10-25 | COMM | 0.03470 | 27.1% | 0.9421% | -6.8% |  |
| 2015-03-04 | BV@2012-02-24 | BV | 0.03141 | -29.4% | -0.9235% | 6.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.42

- Top 1% of name-days: -301% of the gross P&L (47% of the absolute contributions); top 10 names: -68%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -1.34% against -1.58%).
- Against the market: long side -0.74% a year (Sharpe -0.19), short side -0.82% (Sharpe -0.51; positive = its names lagged the market); long share 47%. Raw: long 5.84%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | 0.03% | 0.01 | 0.33 |
| mid | 8% | -0.13% | -0.05 | 0.28 |
| high | 94% | -1.47% | -0.73 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.348% | 22.1% | 582 |
| CVETV@2019-02-05 | CVET | 0.332% | -21.0% | 462 |
| BW@2015-07-01 | BW | -0.328% | 20.8% | 252 |
| PTC@2004-01-02 | PAR | 0.306% | -19.4% | 442 |
| CHEF@2011-07-28 | CHEF | 0.301% | -19.1% | 695 |
| QLYS@2012-09-28 | QLYS | 0.275% | -17.4% | 1535 |
| CYBX@2004-01-02 | LIVN | 0.266% | -16.8% | 2174 |
| NFLX@2004-01-02 | NFLX | 0.258% | -16.4% | 2249 |
| CPAA@2016-09-15 | SMPL | 0.257% | -16.3% | 695 |
| DNDN@2004-01-02 | DNDN | -0.250% | 15.8% | 166 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-10 | BW@2015-07-01 | BW | 0.03110 | -72.3% | -2.2490% | 14.3% |  |
| 2020-03-24 | RNT@2004-01-02 | AAN | 0.03710 | 32.4% | 1.2012% | -7.6% |  |
| 2017-03-01 | BW@2015-07-01 | BW | 0.03198 | -37.4% | -1.1957% | 7.6% |  |
| 2020-11-09 | CHEF@2011-07-28 | CHEF | 0.02709 | 42.7% | 1.1564% | -7.3% |  |
| 2020-04-27 | CVETV@2019-02-05 | CVET | 0.03488 | 32.5% | 1.1334% | -7.2% |  |
| 2012-05-03 | VCLK@2004-01-02 | VCLK | 0.04678 | -22.2% | -1.0396% | 6.6% |  |
| 2018-10-10 | ESL@2004-01-02 | ESL | 0.03236 | 30.0% | 0.9700% | -6.2% |  |
| 2012-05-08 | DNDN@2004-01-02 | DNDN | 0.03738 | -25.1% | -0.9402% | 6.0% |  |
| 2017-02-28 | USTR@2004-01-02 | ESND | 0.03327 | -27.9% | -0.9277% | 5.9% |  |
| 2019-11-07 | COMM@2013-10-25 | COMM | 0.03366 | 27.1% | 0.9138% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.14 | -0.65 |

## Trials

Trials in this window, every evaluation counted: **39,930**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
