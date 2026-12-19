# r2_pa59_ll_overnight_peer_gap__etf

PA59 (ON-t) with the stock's sector or industry ETF e*(i) in place of the peers: (b x the ETF's overnight residual - own) / sd.

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.18 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 4.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.95 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.19 |
| Sharpe, net, traded one session later | -0.98 |
| Sharpe, net of the cost model ($100M) | -2.24 |
| annual return, net of 5 bps | -2.21% |
| daily turnover | 12.8% |
| cost-model cost a year | 4.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.38% / 0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.36 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.50 | 0.31 |
| residual Sharpe after momentum and reversal | 0.49 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.39 |
| rank IC x 100 | 0.38 | 0.39 |
| IC t-stat | 4.18 | 3.55 |
| P&L t-stat, gross, unsmoothed | 1.50 | 1.04 |
| Sharpe, gross, best-net half-life | -0.15 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.95 | -0.63 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.49** | -0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.50 | 0.49 | -0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.12 | -0.15 | -0.02 | 0.06 | -0.06 | -0.65 | -0.11 | -0.31 | -0.20 | 0.27 | 0.30 | 0.21 | 0.23 | -0.27 | 0.51 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.19 | 0.50 | -15.98% | 16.60% | 131.8% |
| 2 | -5.06 | 0.22 | -9.24% | 9.39% | 74.5% |
| 5 | -3.42 | -0.03 | -6.40% | 6.09% | 48.3% |
| 10 | -2.40 | -0.11 | -4.69% | 4.22% | 33.5% |
| 20 | -1.63 | -0.14 | -3.41% | 2.87% | 22.8% |
| 40 | -1.15 | -0.16 | -2.59% | 1.97% | 15.7% |
| 60 | -0.95 | -0.15 | -2.21% | 1.61% | 12.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.08 | -0.01 | 0.05 | -0.11 | -0.10 | -0.20 | -0.13 | -0.06 | -0.01 | -0.09 | -0.06 | 0.09 | 0.04 | -0.24 | -0.12 | -0.12 | 0.04 | -0.07 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.44 | -15.49 | -0.44 | -15.49 | 0.51 | -0.88 |
| 2013 | 0.20 | -1.45 | -18.11 | -1.45 | -18.11 | -0.69 | -2.11 |
| 2014 | 0.63 | 0.86 | -13.00 | 0.86 | -13.00 | 1.18 | 0.06 |
| 2015 | 0.77 | 0.61 | -11.10 | 0.61 | -11.10 | -1.24 | -1.99 |
| 2016 | 0.67 | 2.25 | -9.14 | 2.25 | -9.14 | 1.92 | 0.95 |
| 2017 | 0.64 | 2.58 | -11.47 | 2.58 | -11.47 | -0.55 | -1.73 |
| 2018 | 0.11 | 0.19 | -12.94 | 0.19 | -12.94 | 2.09 | 0.86 |
| 2019 | 0.15 | 0.40 | -11.62 | 0.40 | -11.62 | 0.42 | -0.62 |
| 2020 | 0.59 | 0.49 | -4.22 | 0.49 | -4.22 | -1.31 | -1.76 |
| 2021 | -0.06 | -0.13 | -8.66 | -0.13 | -8.66 | -1.12 | -1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: -69% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.92% against 0.87%).
- Against the market: long side 0.44% a year (Sharpe 0.46), short side 0.43% (Sharpe 0.45; positive = its names lagged the market); long share 50%. Raw: long 8.32%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.11% | 0.11 | 0.34 |
| mid | 51% | 0.45% | 0.45 | 0.33 |
| high | 37% | 0.32% | 0.34 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.032% | 3.7% | 1451 |
| IMMU@2004-01-02 | IMMU | 0.032% | 3.6% | 779 |
| WPXw@2011-12-12 |  | -0.031% | -3.6% | 1833 |
| ACAD@2004-05-27 | ACAD | -0.031% | -3.5% | 2117 |
| SSYS@2004-01-02 | SSYS | 0.030% | 3.4% | 2517 |
| WATT@2014-03-28 | WATT | 0.029% | 3.4% | 547 |
| PCG@2004-01-02 | PCG | -0.029% | -3.3% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.027% | 3.1% | 1745 |
| OMER@2009-10-08 | OMER | -0.026% | -3.0% | 1619 |
| TLRY@2018-07-19 | TLRY | -0.025% | -2.9% | 463 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00151 | 172.2% | 0.2594% | 3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00117 | 193.5% | -0.2267% | -2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00108 | 170.8% | -0.1851% | -2.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00135 | 124.5% | 0.1686% | 1.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00145 | 99.8% | 0.1449% | 1.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00123 | 108.0% | 0.1334% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00044 | 295.4% | -0.1312% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00073 | 168.1% | 0.1220% | 1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00090 | 120.1% | 0.1086% | 1.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00097 | 106.0% | -0.1032% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.33 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **87,943**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
