# r2_lc11_passenger_rev__thr15

[D], mover threshold |z_j| > 1.5.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.08 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.07 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 47% / 23% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.03 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.85 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -1.35% |
| daily turnover | 6.4% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.31% / -0.00% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.18 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | -0.29 | -0.39 |
| residual Sharpe after momentum and reversal | -0.08 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.19 |
| rank IC x 100 | 0.23 | 0.01 |
| IC t-stat | 1.03 | 0.05 |
| P&L t-stat, gross, unsmoothed | -0.87 | -1.18 |
| Sharpe, gross, best-net half-life | -0.13 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.06 | **-0.08** | 0.01 | 0.19 | 0.03 |
| unsmoothed (h0) | -0.29 | -0.35 | -0.01 | 0.15 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.10 | -0.01 | 0.04 | -0.04 | -0.01 | -0.17 | -0.10 | 0.01 | -0.11 | 0.05 | 0.06 | 0.08 | 0.06 | -0.02 | 0.06 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.38 | -0.29 | -23.53% | 21.29% | 169.0% |
| 2 | -1.85 | 0.06 | -7.41% | 7.40% | 58.7% |
| 5 | -1.23 | 0.03 | -3.96% | 3.79% | 30.1% |
| 10 | -0.90 | -0.00 | -2.52% | 2.27% | 18.0% |
| 20 | -0.72 | -0.04 | -1.76% | 1.41% | 11.2% |
| 40 | -0.63 | -0.10 | -1.42% | 0.95% | 7.6% |
| 60 | -0.60 | -0.13 | -1.35% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | -0.21 | -0.07 | 0.15 | 0.05 | -0.22 | 0.06 | 0.11 | 0.42 | 0.06 | 0.16 | -0.06 | -0.27 | 0.02 | 0.16 | 0.11 | 0.24 | 0.01 | 0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.38 | 0.25 | -1.75 | -0.98 | -3.87 | 1.48 | 0.84 |
| 2013 | -0.88 | -0.56 | -3.01 | -1.18 | -5.41 | 0.08 | -0.54 |
| 2014 | -0.59 | -0.22 | -3.34 | -0.01 | -4.46 | 1.14 | 0.41 |
| 2015 | 0.57 | -0.35 | -2.53 | -0.16 | -3.55 | -1.14 | -1.66 |
| 2016 | 0.87 | -0.11 | -2.68 | -0.57 | -4.45 | 1.03 | 0.41 |
| 2017 | 1.47 | 1.70 | -0.57 | 2.26 | -1.33 | 0.98 | 0.37 |
| 2018 | -0.36 | 1.53 | -0.53 | 0.65 | -2.77 | -0.50 | -1.20 |
| 2019 | 0.11 | -0.97 | -2.73 | -1.98 | -4.84 | 1.15 | 0.58 |
| 2020 | -0.49 | -0.74 | -2.16 | -1.20 | -3.32 | -0.62 | -1.02 |
| 2021 | 0.23 | 0.31 | -0.90 | 0.69 | -1.70 | -1.75 | -2.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.06

- Top 1% of name-days: 83% of the gross P&L (47% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.27% against 0.24%).
- Against the market: long side -1.21% a year (Sharpe -0.39), short side 1.47% (Sharpe 0.41; positive = its names lagged the market); long share -473%. Raw: long 6.63%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -326% | -0.79% | -0.39 | 0.20 |
| mid | 41% | 0.10% | 0.04 | 0.25 |
| high | 385% | 0.93% | 0.29 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PENN@2004-01-02 | PENN | 0.245% | 101.3% | 2517 |
| UAUA@2006-02-02 | UAL | 0.208% | 85.8% | 2517 |
| KOSS@2004-01-02 | KOSS | -0.199% | -82.3% | 169 |
| NVDA@2004-01-02 | NVDA | -0.192% | -79.2% | 2517 |
| GPRO@2014-06-26 | GPRO | -0.179% | -73.8% | 1243 |
| LIZ@2004-01-02 |  | 0.176% | 72.7% | 1404 |
| JPM@2004-01-02 | JPM | -0.173% | -71.3% | 2517 |
| STRP@2013-08-01 |  | 0.169% | 69.7% | 565 |
| AXSM@2015-11-19 | AXSM | 0.166% | 68.7% | 695 |
| RYAM@2014-06-30 | RYAM | -0.166% | -68.4% | 881 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.02829 | 68.6% | -1.9413% | -80.3% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.03140 | 52.1% | -1.6361% | -67.7% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.03233 | -46.5% | 1.5035% | 62.2% |  |
| 2019-05-09 | RYAM@2014-06-30 | RYAM | 0.04290 | -33.7% | -1.4453% | -59.8% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.03373 | -35.8% | 1.2082% | 50.0% |  |
| 2020-03-10 | MGG@2004-01-02 | MGM | -0.06664 | 16.3% | -1.0845% | -44.8% |  |
| 2021-02-11 | ACB@2018-10-23 | ACB | -0.04342 | -23.5% | 1.0212% | 42.2% |  |
| 2021-04-26 | AMC@2013-12-18 | AMC | -0.07520 | 13.2% | -0.9919% | -41.0% |  |
| 2018-08-24 | HIBB@2004-01-02 | HIBB | -0.03089 | -30.2% | 0.9323% | 38.6% |  |
| 2020-10-19 | CGC@2018-05-24 | CGC | 0.08048 | 11.5% | 0.9290% | 38.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: 144% of the gross P&L (54% of the absolute contributions); top 10 names: 149%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -1.90% against -2.00%).
- Against the market: long side -1.23% a year (Sharpe -0.24), short side -0.70% (Sharpe -0.12; positive = its names lagged the market); long share 64%. Raw: long 7.26%, short -9.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | -0.91% | -0.25 | 0.23 |
| mid | 40% | -0.81% | -0.19 | 0.25 |
| high | 14% | -0.29% | -0.05 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | -0.556% | 27.8% | 2436 |
| NVAX@2004-01-02 | NVAX | -0.397% | 19.8% | 961 |
| AMC@2013-12-18 | AMC | -0.375% | 18.7% | 1434 |
| IHP@2004-01-02 | DIN | -0.338% | 16.9% | 2436 |
| WYNN@2004-01-02 | WYNN | -0.336% | 16.8% | 2436 |
| JPM@2004-01-02 | JPM | -0.333% | 16.6% | 2436 |
| MLNX@2007-02-08 |  | -0.327% | 16.4% | 2035 |
| CAS@2004-01-02 | CAS | -0.302% | 15.1% | 781 |
| HTZ@2006-11-16 | HTZ | -0.300% | 15.0% | 2035 |
| MSFT@2004-01-02 | MSFT | 0.277% | -13.8% | 2436 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.06680 | 52.1% | -3.4813% | 17.4% |  |
| 2015-02-27 | CAS@2004-01-02 | CAS | 0.08454 | -36.0% | -3.0421% | 15.2% |  |
| 2020-11-30 | NVAX@2004-01-02 | NVAX | -0.26527 | 11.0% | -2.9146% | 14.6% |  |
| 2021-04-26 | AMC@2013-12-18 | AMC | -0.21356 | 13.2% | -2.8166% | 14.1% |  |
| 2020-04-06 | LYFT@2019-03-29 | LYFT | 0.16610 | 17.0% | 2.8162% | -14.1% |  |
| 2020-10-09 | NTLA@2016-05-06 | NTLA | -0.18224 | 14.7% | -2.6772% | 13.4% |  |
| 2019-05-09 | RYAM@2014-06-30 | RYAM | 0.07915 | -33.7% | -2.6666% | 13.3% |  |
| 2012-07-27 | ACI@2004-01-02 | ACI | 0.07779 | 29.3% | 2.2774% | -11.4% |  |
| 2018-08-07 | PETD@2004-01-02 | PDCE | 0.19913 | -11.1% | -2.2076% | 11.0% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.06118 | -35.8% | 2.1915% | -11.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.42 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **14,212**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
