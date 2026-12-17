# r2_pr17_predicted_jump_premium__mag_in

Among predicted-event names only: the mean |e| / iv_63 of matched events.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.73** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.72 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.64 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 26% / 31% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 6.2% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.56 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.13 | 0.05 |
| residual Sharpe after momentum and reversal | 0.72 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.43 |
| rank IC x 100 | 0.04 | 0.03 |
| IC t-stat | 0.85 | 0.68 |
| P&L t-stat, gross, unsmoothed | -0.40 | 0.18 |
| Sharpe, gross, best-net half-life | 0.69 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.03 |
| best-net half-life | 20 | 40 |
| style R² | 0.04 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.73 | **0.72** | 0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | -0.13 | -0.09 | -0.04 | -0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.05 | -0.08 | -0.03 | 0.05 | -0.15 | -0.03 | -0.05 | -0.04 | 0.04 | -0.01 | 0.02 | 0.08 | -0.02 | -0.07 | 0.04 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | -0.13 | -8.43% | 7.30% | 57.9% |
| 2 | -0.27 | 0.48 | -1.45% | 3.76% | 29.8% |
| 5 | 0.01 | 0.67 | 0.02% | 2.13% | 16.9% |
| 10 | 0.10 | 0.73 | 0.24% | 1.26% | 10.0% |
| 20 | 0.12 | 0.69 | 0.22% | 0.78% | 6.2% |
| 40 | 0.11 | 0.59 | 0.18% | 0.53% | 4.2% |
| 60 | 0.09 | 0.54 | 0.14% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.14 | 0.09 | 0.13 | 0.13 | 0.15 | 0.10 | 0.04 | 0.03 | 0.07 | 0.06 | 0.02 | 0.11 | 0.03 | 0.05 | -0.01 | -0.06 | -0.03 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 1.72 | 1.31 | 1.13 | 0.29 | 1.41 | 1.00 |
| 2013 | -0.25 | 1.20 | 0.27 | -1.52 | -2.84 | 1.17 | 0.35 |
| 2014 | 0.19 | -0.00 | -0.86 | 0.53 | -0.91 | 0.28 | -0.44 |
| 2015 | 0.23 | 3.08 | 2.31 | 2.06 | 0.78 | 2.37 | 1.74 |
| 2016 | 0.19 | 2.99 | 2.28 | 0.33 | -0.71 | 2.96 | 2.33 |
| 2017 | 0.18 | -0.74 | -1.61 | -0.29 | -1.36 | -1.34 | -2.10 |
| 2018 | -0.08 | 0.23 | -0.47 | -1.12 | -2.28 | 0.74 | 0.11 |
| 2019 | -0.09 | -0.03 | -0.84 | -1.42 | -2.49 | -0.03 | -0.74 |
| 2020 | -0.06 | -0.23 | -0.74 | -0.84 | -1.70 | -0.30 | -0.77 |
| 2021 | 0.03 | -0.45 | -0.95 | -0.16 | -1.17 | -0.00 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.73

- Top 1% of name-days: 63% of the gross P&L (26% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.36% against 1.75%).
- Against the market: long side 1.23% a year (Sharpe 0.55), short side 0.53% (Sharpe 0.26; positive = its names lagged the market); long share 70%. Raw: long 9.06%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.38% | 0.27 | 0.30 |
| mid | 88% | 1.53% | 0.89 | 0.35 |
| high | -9% | -0.16% | -0.12 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.357% | 20.4% | 2327 |
| TLRY@2018-07-19 | TLRY | -0.113% | -6.5% | 252 |
| FATE@2013-10-01 | FATE | 0.098% | 5.6% | 397 |
| TDSC@2004-01-02 | DDD | -0.096% | -5.5% | 2299 |
| CONN@2004-01-02 | CONN | -0.090% | -5.1% | 1931 |
| CRSP@2016-10-19 | CRSP | 0.081% | 4.6% | 771 |
| UBNT@2011-10-14 | UI | 0.078% | 4.5% | 2058 |
| HZNP@2011-07-28 | HZNP | 0.078% | 4.5% | 1988 |
| EXPR@2010-05-13 | EXPR | 0.078% | 4.4% | 1683 |
| BSFT@2010-06-16 |  | 0.074% | 4.2% | 1430 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01363 | 199.7% | 2.7215% | 15.6% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.01168 | 52.8% | 0.6167% | 3.5% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.01060 | -54.9% | 0.5816% | 3.3% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | 0.01043 | 44.0% | 0.4588% | 2.6% |  |
| 2021-07-19 | CYTK@2004-04-29 | CYTK | 0.01083 | 40.4% | 0.4376% | 2.5% |  |
| 2018-03-22 | OMER@2009-10-08 | OMER | -0.01146 | 35.3% | -0.4047% | -2.3% |  |
| 2020-10-16 | CIT@2009-12-10 | CIT | -0.01473 | 26.6% | -0.3925% | -2.2% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00600 | 65.4% | -0.3924% | -2.2% |  |
| 2020-10-28 | TUP@2004-01-02 | TUP | 0.01110 | 35.1% | 0.3895% | 2.2% |  |
| 2018-06-29 | XLRN@2013-09-19 | XLRN | -0.00900 | 42.8% | -0.3852% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 213% of the gross P&L (22% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -1.25% against -0.88%).
- Against the market: long side 1.32% a year (Sharpe 0.23), short side -2.21% (Sharpe -0.42; positive = its names lagged the market); long share -149%. Raw: long 8.84%, short -9.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 140% | -1.24% | -0.28 | 0.28 |
| mid | -78% | 0.69% | 0.15 | 0.34 |
| high | 38% | -0.34% | -0.08 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 1.002% | -113.3% | 266 |
| DERM@2014-10-03 | DERM | -0.451% | 51.0% | 66 |
| STGS@2004-01-02 | SSI | -0.371% | 41.9% | 96 |
| TLRY@2018-07-19 | TLRY | -0.359% | 40.6% | 53 |
| ITMN@2004-01-02 | ITMN | 0.333% | -37.6% | 123 |
| ICPT@2004-01-02 | ICPT | 0.315% | -35.7% | 144 |
| WDFC@2004-01-02 | WDFC | -0.314% | 35.5% | 282 |
| JBL@2004-01-02 | JBL | -0.312% | 35.3% | 296 |
| FRED@2004-01-02 | FRED | -0.291% | 32.9% | 74 |
| WVE@2015-11-11 | WVE | 0.264% | -29.9% | 44 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.03073 | 199.7% | 6.1386% | -69.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.04604 | 84.4% | -3.8839% | 44.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.02091 | 124.5% | 2.6027% | -29.5% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.04841 | 52.8% | 2.5559% | -28.9% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | -0.05226 | 40.7% | -2.1244% | 24.0% |  |
| 2020-03-24 | ARES@2014-05-02 | ARES | -0.11414 | 18.4% | -2.1008% | 23.8% |  |
| 2020-03-17 | BPA@2004-01-02 | ANIP | -0.05808 | 34.9% | -2.0265% | 22.9% |  |
| 2020-10-07 | PLUG@2004-01-02 | PLUG | -0.16450 | 12.3% | -2.0220% | 22.9% |  |
| 2012-11-16 | SCMR@2004-01-02 | SCMR | -0.08747 | -21.5% | 1.8814% | -21.3% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.02710 | -69.2% | -1.8746% | 21.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.10 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **3,628**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
