# r2_in5_buy_breadth__seas_hist_w60

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; -SEAS(NB) where NB = 0, else 0 (windows ending 252, 504, 756 sessions before); W = 60 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.03 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -112% / 13% / -16% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 75% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.68 |
| residual Sharpe after momentum and reversal | 0.82 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.82 |
| rank IC x 100 | 0.04 | 0.12 |
| IC t-stat | 0.48 | 1.58 |
| P&L t-stat, gross, unsmoothed | 2.68 | 2.06 |
| Sharpe, gross, best-net half-life | 0.77 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.82** | -0.02 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.86 | 0.82 | -0.02 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | 0.04 | 0.12 | 0.13 | -0.06 | -0.09 | -0.07 | 0.04 | 0.20 | -0.08 | -0.09 | -0.14 | -0.13 | -0.26 | 0.05 | 0.20 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.86 | -0.01% | 0.66% | 5.3% |
| 2 | 0.08 | 0.81 | 0.09% | 0.52% | 4.2% |
| 5 | 0.14 | 0.80 | 0.15% | 0.47% | 3.7% |
| 10 | 0.16 | 0.78 | 0.18% | 0.43% | 3.4% |
| 20 | 0.17 | 0.73 | 0.19% | 0.39% | 3.1% |
| 40 | 0.24 | 0.74 | 0.28% | 0.34% | 2.7% |
| 60 | 0.29 | 0.77 | 0.35% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.05 | 0.06 | 0.05 | 0.06 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 | 0.07 | 0.07 | 0.06 | 0.05 | 0.06 | 0.06 | 0.07 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | -0.58 | -1.66 | -0.58 | -1.66 | -1.28 | -1.86 |
| 2013 | 0.52 | -0.33 | -1.43 | -0.33 | -1.43 | -1.45 | -2.07 |
| 2014 | 0.18 | 0.76 | -0.29 | 0.76 | -0.29 | 1.06 | 0.50 |
| 2015 | 0.06 | 1.23 | 0.24 | 1.23 | 0.24 | 1.27 | 0.73 |
| 2016 | -0.04 | 2.25 | 1.38 | 2.25 | 1.38 | 1.62 | 1.10 |
| 2017 | -0.19 | 0.38 | -0.59 | 0.38 | -0.59 | 0.58 | 0.04 |
| 2018 | -0.22 | 2.22 | 1.32 | 2.22 | 1.32 | 2.48 | 1.96 |
| 2019 | 0.05 | 1.24 | 0.37 | 1.24 | 0.37 | 1.77 | 1.26 |
| 2020 | -0.41 | 1.26 | 0.56 | 1.26 | 0.56 | 1.57 | 1.21 |
| 2021 | 0.21 | -0.15 | -0.86 | -0.15 | -0.86 | -0.45 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: -112% of the gross P&L (13% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.02% against 0.90%).
- Against the market: long side 0.34% a year (Sharpe 0.53), short side 0.54% (Sharpe 0.55; positive = its names lagged the market); long share 39%. Raw: long 8.21%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.62% | 0.89 | 0.35 |
| mid | 18% | 0.16% | 0.22 | 0.33 |
| high | 13% | 0.12% | 0.20 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.057% | -6.3% | 985 |
| FLGT@2016-09-29 | FLGT | -0.036% | -4.0% | 442 |
| CRC@2014-12-01 | CRC | 0.035% | 3.9% | 943 |
| AXK@2004-01-02 | AXDX | 0.034% | 3.8% | 1302 |
| WATT@2014-03-28 | WATT | -0.033% | -3.7% | 669 |
| CWEI@2004-01-02 |  | 0.033% | 3.6% | 1340 |
| EXAS@2004-01-02 | EXAS | -0.031% | -3.4% | 2517 |
| X@2004-01-02 | X | -0.030% | -3.4% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.030% | -3.3% | 2517 |
| W@2014-10-02 | W | -0.028% | -3.2% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00150 | 168.1% | -0.2515% | -2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00104 | 171.6% | -0.1783% | -2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00121 | 145.0% | -0.1748% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00090 | 193.5% | -0.1745% | -1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00056 | 281.1% | 0.1584% | 1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1451% | 1.6% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00164 | 76.6% | -0.1252% | -1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00109 | 114.4% | -0.1251% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00101 | 121.7% | -0.1232% | -1.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00136 | -87.3% | 0.1190% | 1.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.02 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **32,832**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
