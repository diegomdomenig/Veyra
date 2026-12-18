# r2_ow67_13d_first_fast__small_act_h10

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; __small_act, H = 10.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.17** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.19 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.22 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -507% / 44% / -114% |
| rank IC (1 session ahead), mean | 0.0087 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 2.82 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -1.57% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.43% / -0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.17 | -0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.34 | -0.39 |
| residual Sharpe after momentum and reversal | -0.19 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | -0.22 | -0.18 |
| rank IC x 100 | 0.87 | -0.14 |
| IC t-stat | 2.82 | -0.74 |
| P&L t-stat, gross, unsmoothed | -1.11 | -1.31 |
| Sharpe, gross, best-net half-life | -0.17 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.17 | **-0.19** | -0.11 | 0.10 | 0.02 |
| unsmoothed (h0) | -0.34 | -0.34 | -0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.03 | -0.06 | -0.04 | -0.00 | 0.05 | -0.10 | -0.05 | -0.08 | 0.04 | 0.04 | 0.05 | 0.05 | 0.09 | 0.01 | 0.03 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.34 | -5.31% | 1.89% | 15.0% |
| 2 | -0.60 | -0.42 | -5.67% | 1.56% | 12.3% |
| 5 | -0.50 | -0.33 | -4.29% | 1.23% | 9.8% |
| 10 | -0.51 | -0.35 | -3.83% | 0.97% | 7.7% |
| 20 | -0.36 | -0.22 | -2.30% | 0.66% | 5.3% |
| 40 | -0.35 | -0.20 | -1.83% | 0.52% | 4.1% |
| 60 | -0.32 | -0.17 | -1.57% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.87 | 0.75 | 0.63 | 0.66 | 0.67 | 0.63 | 0.52 | 0.44 | 0.60 | 0.55 | 0.59 | 0.51 | 0.42 | 0.47 | 0.55 | 0.53 | 0.59 | 0.70 | 0.84 | 0.77 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.72 | -0.51 | -0.67 | -1.86 | -2.16 | -0.51 | -0.67 |
| 2013 | 0.75 | -0.06 | -0.24 | 0.26 | -0.08 | -0.06 | -0.24 |
| 2014 | 1.60 | 0.11 | -0.12 | 0.39 | -0.02 | 0.11 | -0.12 |
| 2015 | 0.29 | -0.39 | -0.54 | -0.63 | -0.87 | -0.39 | -0.54 |
| 2016 | -1.51 | 1.49 | 1.36 | 0.55 | 0.27 | 1.49 | 1.36 |
| 2017 | 0.54 | 0.04 | -0.09 | -0.61 | -0.72 | 0.04 | -0.09 |
| 2018 | 0.36 | -0.41 | -0.57 | 0.94 | 0.66 | -0.41 | -0.57 |
| 2019 | 1.37 | -1.44 | -1.60 | -2.05 | -2.31 | -1.44 | -1.60 |
| 2020 | 1.21 | -1.12 | -1.24 | -0.66 | -0.87 | -1.12 | -1.24 |
| 2021 | 4.11 | 0.98 | 0.81 | 0.41 | 0.16 | 0.98 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.17

- Top 1% of name-days: -507% of the gross P&L (44% of the absolute contributions); top 10 names: -114%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.98% against -0.84%).
- Against the market: long side -0.43% a year (Sharpe -0.08), short side -0.37% (Sharpe -0.20; positive = its names lagged the market); long share 54%. Raw: long 7.39%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | 0.34% | 0.09 | 0.48 |
| mid | 127% | -1.06% | -0.32 | 0.34 |
| high | 14% | -0.12% | -0.10 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOA@2017-09-29 | SPCE | 0.664% | -78.9% | 545 |
| AXON@2015-06-11 | AXON | -0.468% | 55.7% | 182 |
| FPTB@2004-01-02 | BANC | 0.390% | -46.4% | 1388 |
| WGO@2004-01-02 | WGO | 0.375% | -44.6% | 1999 |
| SNTS@2004-04-01 |  | 0.367% | -43.7% | 368 |
| NCS@2004-01-02 | CNR | -0.364% | 43.3% | 690 |
| REZI@2018-10-29 | REZI | -0.322% | 38.3% | 103 |
| VRTU@2007-08-03 |  | 0.301% | -35.8% | 1356 |
| CHGO@2004-01-02 | BJRI | 0.288% | -34.3% | 2517 |
| TEN@2004-01-02 | TEN | -0.269% | 32.0% | 2175 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.03202 | -73.9% | -2.3659% | 28.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.02523 | 92.8% | 2.3405% | -27.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.01302 | 168.1% | 2.1895% | -26.1% |  |
| 2019-12-09 | IPOA@2017-09-29 | SPCE | 0.12916 | 16.0% | 2.0637% | -24.6% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | 0.02847 | 65.4% | 1.8620% | -22.2% |  |
| 2015-11-11 | EROS@2013-11-13 | EROS | 0.05618 | -31.4% | -1.7654% | 21.0% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.02189 | -72.3% | -1.5825% | 18.8% |  |
| 2017-02-09 | FPTB@2004-01-02 | BANC | 0.06867 | 22.7% | 1.5569% | -18.5% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.02024 | 76.6% | 1.5505% | -18.5% |  |
| 2016-05-20 | IOC@2004-09-08 | IOC | 0.04035 | 37.7% | 1.5197% | -18.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.34

- Top 1% of name-days: 64% of the gross P&L (52% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -1.95% against -3.28%).
- Against the market: long side -2.87% a year (Sharpe -0.29), short side -0.44% (Sharpe -0.16; positive = its names lagged the market); long share 87%. Raw: long 3.40%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | -1.19% | -0.20 | 0.23 |
| mid | 72% | -2.37% | -0.29 | 0.20 |
| high | -9% | 0.28% | 0.19 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXON@2015-06-11 | AXON | -1.272% | 38.8% | 128 |
| WGO@2004-01-02 | WGO | 1.016% | -31.0% | 1176 |
| EROS@2013-11-13 | EROS | -0.969% | 29.5% | 564 |
| PDX@2004-01-02 | MD | -0.765% | 23.3% | 1411 |
| HTWR@2009-02-25 |  | 0.687% | -21.0% | 634 |
| TROX@2012-06-18 | TROX | -0.653% | 19.9% | 1009 |
| PRSP@2018-06-01 |  | -0.628% | 19.2% | 278 |
| PGNY@2019-10-25 | PGNY | 0.573% | -17.5% | 170 |
| EGRX@2014-02-12 | EGRX | 0.507% | -15.5% | 965 |
| ONE@2010-06-17 | ONE | 0.486% | -14.8% | 308 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.25743 | -73.9% | -19.0230% | 58.1% |  |
| 2015-11-11 | EROS@2013-11-13 | EROS | 0.20939 | -31.4% | -6.5793% | 20.1% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.35796 | -15.5% | -5.5572% | 17.0% |  |
| 2020-04-08 | WGO@2004-01-02 | WGO | 0.35199 | 14.9% | 5.2528% | -16.0% |  |
| 2015-11-13 | EROS@2013-11-13 | EROS | 0.20043 | -20.4% | -4.0988% | 12.5% |  |
| 2020-04-06 | WGO@2004-01-02 | WGO | 0.34463 | 11.0% | 3.7931% | -11.6% |  |
| 2020-02-20 | PDX@2004-01-02 | MD | 0.16685 | -21.2% | -3.5327% | 10.8% |  |
| 2018-12-04 | NCS@2004-01-02 | NCS | 0.34022 | -9.9% | -3.3703% | 10.3% |  |
| 2021-03-05 | PGNY@2019-10-25 | PGNY | 0.42337 | 7.1% | 2.9883% | -9.1% |  |
| 2018-01-31 | TOH@2007-10-08 | REN | 0.27161 | 10.6% | 2.8683% | -8.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.79 | 1.16 |

## Trials

Trials in this window, every evaluation counted: **55,008**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
