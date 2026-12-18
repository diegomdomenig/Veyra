# r2_lc11_passenger_rev__both

[D] moves of t-1 matched with articles known on t-1 or t, own-news test t-2..t.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.27** |
| Sharpe, gross, unsmoothed | -0.52 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.43 / -0.57 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.24 / -0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 154% / 36% / 88% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.56 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0033 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.62 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.12 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -1.64 |
| annual return, net of 5 bps | -2.01% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.57% / -0.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.27 | -0.15 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.52 | -0.56 |
| residual Sharpe after momentum and reversal | -0.43 | -0.35 |
| Sharpe, gross, returns clipped at ±30% | -0.24 | -0.12 |
| rank IC x 100 | 0.13 | 0.01 |
| IC t-stat | 0.56 | 0.08 |
| P&L t-stat, gross, unsmoothed | -1.62 | -1.80 |
| Sharpe, gross, best-net half-life | -0.35 | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 | -0.61 |
| best-net half-life | 40 | 40 |
| style R² | 0.07 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.27 | **-0.43** | -0.00 | 0.15 | 0.04 |
| unsmoothed (h0) | -0.52 | -0.57 | 0.03 | 0.12 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.12 | -0.06 | 0.07 | -0.01 | 0.00 | -0.15 | -0.12 | 0.04 | -0.08 | 0.06 | 0.08 | 0.09 | 0.10 | -0.02 | 0.07 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.03 | -0.52 | -25.13% | 20.60% | 163.5% |
| 2 | -2.19 | -0.50 | -9.71% | 7.22% | 57.3% |
| 5 | -1.50 | -0.33 | -5.12% | 3.73% | 29.6% |
| 10 | -1.12 | -0.27 | -3.26% | 2.22% | 17.7% |
| 20 | -0.93 | -0.28 | -2.33% | 1.38% | 10.9% |
| 40 | -0.86 | -0.35 | -2.01% | 0.93% | 7.4% |
| 60 | -0.87 | -0.42 | -2.02% | 0.79% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | -0.15 | -0.07 | -0.25 | 0.17 | -0.10 | 0.21 | 0.22 | 0.19 | 0.24 | -0.14 | -0.21 | -0.29 | 0.13 | 0.07 | 0.05 | -0.12 | 0.03 | 0.33 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.77 | 1.43 | 0.34 | -1.58 | -3.62 | 1.31 | 0.60 |
| 2013 | -0.77 | -0.15 | -1.22 | 0.52 | -1.56 | 0.08 | -0.54 |
| 2014 | 0.00 | 0.05 | -1.34 | -0.31 | -4.57 | 0.51 | -0.35 |
| 2015 | -0.53 | 0.66 | -0.47 | -2.01 | -4.97 | -0.05 | -0.70 |
| 2016 | -0.03 | 0.10 | -1.09 | -1.01 | -4.80 | 0.35 | -0.34 |
| 2017 | 2.16 | 2.65 | 1.47 | 2.82 | -0.50 | 2.05 | 1.37 |
| 2018 | 0.74 | 0.57 | -0.57 | -0.37 | -3.61 | -0.39 | -1.08 |
| 2019 | 0.02 | -1.83 | -2.85 | -1.64 | -4.33 | -0.67 | -1.27 |
| 2020 | -0.54 | -1.54 | -2.10 | -0.62 | -2.45 | -1.42 | -1.85 |
| 2021 | -0.64 | -1.65 | -2.10 | -0.68 | -2.53 | -1.94 | -2.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.27

- Top 1% of name-days: 154% of the gross P&L (36% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.65% against -0.78%).
- Against the market: long side -0.77% a year (Sharpe -0.34), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 101%. Raw: long 7.07%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | -0.49% | -0.40 | 0.19 |
| mid | 23% | -0.18% | -0.10 | 0.25 |
| high | 14% | -0.11% | -0.04 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APHA@2018-11-02 |  | -0.371% | 47.5% | 142 |
| SAVE@2011-05-26 | SAVE | 0.190% | -24.4% | 2412 |
| MRNA@2018-12-07 | MRNA | -0.180% | 23.1% | 525 |
| KOSS@2004-01-02 | KOSS | -0.132% | 16.8% | 169 |
| ACB@2018-10-23 | ACB | 0.119% | -15.2% | 337 |
| NVDA@2004-01-02 | NVDA | -0.117% | 14.9% | 2517 |
| ALK@2004-01-02 | ALK | 0.116% | -14.8% | 2517 |
| FDX@2004-01-02 | FDX | -0.109% | 13.9% | 2517 |
| EBS@2006-11-15 | EBS | -0.106% | 13.6% | 2517 |
| XRX@2004-01-02 | XRX | -0.100% | 12.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.02579 | 68.6% | -1.7698% | 22.7% |  |
| 2021-01-06 | APHA@2018-11-02 | APHA | -0.12708 | 11.9% | -1.5080% | 19.3% |  |
| 2020-11-06 | TLRY@2018-07-19 | TLRY | 0.05664 | 23.1% | 1.3110% | -16.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.01041 | 96.0% | -0.9991% | 12.8% |  |
| 2021-02-11 | ACB@2018-10-23 | ACB | -0.04193 | -23.5% | 0.9862% | -12.6% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.01839 | -46.5% | 0.8552% | -11.0% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.03646 | 21.1% | -0.7694% | 9.9% |  |
| 2021-02-10 | ACB@2018-10-23 | ACB | -0.03571 | 21.2% | -0.7572% | 9.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00685 | 108.3% | -0.7415% | 9.5% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.01632 | -44.4% | 0.7253% | -9.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.52

- Top 1% of name-days: 108% of the gross P&L (55% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe -0.48 (return a year -3.89% against -4.29%).
- Against the market: long side -0.37% a year (Sharpe -0.06), short side -3.74% (Sharpe -0.52; positive = its names lagged the market); long share 9%. Raw: long 7.50%, short -11.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | -1.41% | -0.39 | 0.23 |
| mid | 58% | -2.48% | -0.44 | 0.25 |
| high | 9% | -0.40% | -0.07 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| YELP@2012-03-02 | YELP | 0.799% | -18.6% | 2111 |
| SNX@2004-01-02 | SNX | -0.552% | 12.9% | 2392 |
| URBN@2004-01-02 | URBN | -0.550% | 12.8% | 2392 |
| MLNX@2007-02-08 |  | -0.468% | 10.9% | 2019 |
| IHP@2004-01-02 | DIN | -0.436% | 10.1% | 2392 |
| WYNN@2004-01-02 | WYNN | -0.433% | 10.1% | 2392 |
| AA@2016-11-01 | AA | 0.429% | -10.0% | 950 |
| NVAX@2004-01-02 | NVAX | -0.366% | 8.5% | 926 |
| CACC@2004-01-02 | CACC | 0.336% | -7.8% | 2029 |
| CRON@2018-02-27 | CRON | 0.322% | -7.5% | 623 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-05-02 | YELP@2012-03-02 | YELP | 0.31435 | 27.4% | 8.5980% | -20.1% |  |
| 2012-08-21 | URBN@2004-01-02 | URBN | -0.36734 | 18.2% | -6.6939% | 15.6% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.10100 | 52.1% | -5.2632% | 12.3% |  |
| 2020-01-16 | AA@2016-11-01 | AA | -0.34914 | -11.9% | 4.1523% | -9.7% |  |
| 2019-01-11 | SNX@2004-01-02 | SNX | -0.32179 | 12.3% | -3.9469% | 9.2% |  |
| 2021-02-02 | CACC@2004-01-02 | CACC | -0.37104 | -10.5% | 3.9007% | -9.1% |  |
| 2015-02-27 | CAS@2004-01-02 | CAS | 0.08968 | -36.0% | -3.2269% | 7.5% |  |
| 2020-11-30 | NVAX@2004-01-02 | NVAX | -0.26527 | 11.0% | -2.9146% | 6.8% |  |
| 2021-04-26 | AMC@2013-12-18 | AMC | -0.21356 | 13.2% | -2.8166% | 6.6% |  |
| 2020-04-27 | WYNN@2004-01-02 | WYNN | -0.34913 | 8.0% | -2.8072% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.11 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **14,520**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
