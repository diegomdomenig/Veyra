# r2_in5_buy_breadth__seas_w10

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB minus SEAS(NB), the mean NB of the windows ending 252, 504 and 756 sessions before; W = 10 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.09 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.12 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 16% / -14% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.86 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.67% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.91 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.54 | 0.36 |
| residual Sharpe after momentum and reversal | 1.09 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 1.02 |
| rank IC x 100 | 0.10 | 0.06 |
| IC t-stat | 0.86 | 0.61 |
| P&L t-stat, gross, unsmoothed | 1.68 | 1.17 |
| Sharpe, gross, best-net half-life | 0.98 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.98 | **1.09** | -0.10 | 0.04 | 0.11 |
| unsmoothed (h0) | 0.54 | 0.50 | -0.03 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.14 | 0.00 | 0.05 | -0.02 | -0.04 | -0.28 | -0.08 | 0.02 | -0.11 | 0.09 | 0.06 | 0.10 | -0.02 | -0.06 | 0.14 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.26 | 0.54 | -2.49% | 3.30% | 26.2% |
| 2 | -1.07 | 0.28 | -1.96% | 2.22% | 17.6% |
| 5 | -0.72 | 0.39 | -1.19% | 1.58% | 12.5% |
| 10 | -0.36 | 0.54 | -0.54% | 1.10% | 8.7% |
| 20 | -0.04 | 0.67 | -0.06% | 0.77% | 6.1% |
| 40 | 0.28 | 0.86 | 0.39% | 0.56% | 4.4% |
| 60 | 0.46 | 0.98 | 0.64% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.02 | 0.03 | -0.05 | -0.06 | -0.01 | -0.04 | 0.00 | 0.12 | 0.14 | 0.16 | 0.22 | 0.17 | 0.20 | 0.13 | 0.10 | 0.05 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | -0.66 | -1.27 | 0.21 | -1.95 | -0.66 | -1.27 |
| 2013 | 0.44 | 0.51 | -0.14 | -0.19 | -2.41 | 0.51 | -0.14 |
| 2014 | 0.41 | 1.42 | 0.77 | -0.08 | -2.10 | 1.42 | 0.77 |
| 2015 | -0.62 | -0.25 | -0.77 | 0.13 | -1.76 | -0.25 | -0.77 |
| 2016 | -0.49 | 2.29 | 1.77 | 1.38 | -0.36 | 2.29 | 1.77 |
| 2017 | 0.34 | 0.85 | 0.24 | 0.45 | -1.59 | 0.85 | 0.24 |
| 2018 | 0.22 | 2.06 | 1.46 | 1.16 | -0.68 | 2.06 | 1.46 |
| 2019 | 0.07 | 2.10 | 1.58 | 0.61 | -1.17 | 2.10 | 1.58 |
| 2020 | -0.15 | 1.26 | 0.86 | 1.21 | -0.19 | 1.26 | 0.86 |
| 2021 | 0.37 | 0.16 | -0.29 | 0.02 | -1.52 | 0.16 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.98

- Top 1% of name-days: 20% of the gross P&L (16% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 1.51% against 1.37%).
- Against the market: long side 0.69% a year (Sharpe 0.59), short side 0.67% (Sharpe 0.53; positive = its names lagged the market); long share 51%. Raw: long 8.56%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.54% | 0.59 | 0.36 |
| mid | 45% | 0.61% | 0.56 | 0.33 |
| high | 16% | 0.22% | 0.29 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EQT@2004-01-02 | EQT | -0.061% | -4.5% | 2517 |
| ERI@2014-09-22 | CZR | -0.055% | -4.0% | 1177 |
| AXSM@2015-11-19 | AXSM | 0.054% | 4.0% | 695 |
| PAYC@2014-04-15 | PAYC | -0.046% | -3.4% | 1701 |
| ANAC@2010-11-24 |  | -0.046% | -3.4% | 568 |
| BAS@2005-12-09 | BAS | 0.046% | 3.3% | 1383 |
| OPK@2007-06-13 | OPK | 0.045% | 3.3% | 1321 |
| NVAX@2004-01-02 | NVAX | -0.044% | -3.2% | 985 |
| ANGI@2011-11-17 | ANGI | -0.043% | -3.1% | 2034 |
| X@2004-01-02 | X | -0.043% | -3.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00184 | 168.1% | -0.3098% | -2.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00385 | 76.3% | -0.2936% | -2.1% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00412 | 61.5% | -0.2531% | -1.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00330 | 68.6% | -0.2264% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00117 | 193.5% | -0.2262% | -1.6% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | -0.00820 | 27.4% | -0.2247% | -1.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00235 | -81.4% | 0.1912% | 1.4% | yes |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00218 | -87.3% | 0.1901% | 1.4% | yes |
| 2019-06-17 | BID@2004-01-02 | BID | -0.00322 | 58.6% | -0.1885% | -1.4% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | 0.00515 | 35.7% | 0.1836% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: 6% of the gross P&L (29% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.17% against 1.06%).
- Against the market: long side 0.80% a year (Sharpe 0.43), short side 0.26% (Sharpe 0.12; positive = its names lagged the market); long share 75%. Raw: long 8.67%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 0.71% | 0.52 | 0.35 |
| mid | -29% | -0.30% | -0.22 | 0.32 |
| high | 62% | 0.66% | 0.63 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.132% | 12.4% | 1302 |
| CVM@2004-01-02 | CVM | -0.129% | -12.2% | 588 |
| SN@2011-12-14 | SN | -0.093% | -8.8% | 1116 |
| GEB@2004-01-02 | INO | -0.089% | -8.4% | 1305 |
| ANGI@2011-11-17 | ANGI | -0.089% | -8.4% | 2034 |
| ITCI@2014-01-31 | ITCI | -0.086% | -8.1% | 1595 |
| WFT@2004-01-02 | WFT | 0.084% | 7.9% | 1321 |
| FCBP@2004-01-02 | PACW | -0.077% | -7.3% | 2517 |
| OFG@2004-01-02 | OFG | 0.073% | 6.9% | 2517 |
| OVAS@2013-04-30 | OVAS | 0.070% | 6.6% | 463 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01304 | 72.5% | -0.9456% | -8.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00359 | 168.1% | -0.6037% | -5.7% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | -0.01332 | 40.8% | -0.5437% | -5.1% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00762 | 69.6% | -0.5303% | -5.0% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00719 | 61.5% | -0.4419% | -4.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00223 | 193.5% | -0.4306% | -4.1% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00762 | -55.6% | 0.4231% | 4.0% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.01587 | 22.9% | 0.3640% | 3.4% |  |
| 2018-10-19 | OZRK@2004-01-02 | OZK | -0.01293 | -26.8% | 0.3461% | 3.3% |  |
| 2014-04-21 | AVII@2004-01-02 | SRPT | -0.00858 | 39.3% | -0.3370% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.11 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **32,244**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
