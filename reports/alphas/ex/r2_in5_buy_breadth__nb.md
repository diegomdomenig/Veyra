# r2_in5_buy_breadth__nb

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB alone, including single buyers, not scaled by the roster (variant d; the control for the buyer count); W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.19 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1243% / 23% / 76% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.80 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / 0.02% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.23 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.09 | 0.23 |
| residual Sharpe after momentum and reversal | 0.19 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.30 |
| rank IC x 100 | 0.27 | 0.06 |
| IC t-stat | 1.97 | 0.50 |
| P&L t-stat, gross, unsmoothed | 0.27 | 0.71 |
| Sharpe, gross, best-net half-life | -0.10 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.09 | **0.19** | -0.15 | 0.04 | 0.15 |
| unsmoothed (h0) | 0.09 | 0.19 | -0.15 | 0.04 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.19 | -0.21 | -0.10 | 0.06 | -0.04 | -0.52 | -0.08 | -0.32 | -0.09 | 0.36 | 0.39 | 0.32 | 0.41 | -0.25 | 0.47 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.09 | -1.45% | 1.37% | 10.9% |
| 2 | -0.65 | 0.02 | -1.19% | 0.97% | 7.7% |
| 5 | -0.54 | 0.03 | -0.97% | 0.77% | 6.1% |
| 10 | -0.49 | -0.00 | -0.87% | 0.61% | 4.8% |
| 20 | -0.48 | -0.07 | -0.85% | 0.48% | 3.8% |
| 40 | -0.43 | -0.08 | -0.79% | 0.39% | 3.1% |
| 60 | -0.43 | -0.10 | -0.78% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.30 | 0.31 | 0.33 | 0.37 | 0.37 | 0.37 | 0.37 | 0.32 | 0.29 | 0.35 | 0.33 | 0.33 | 0.32 | 0.30 | 0.24 | 0.21 | 0.18 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.59 | -0.36 | 0.59 | -0.36 | 0.01 | -0.36 |
| 2013 | 0.47 | 2.39 | 1.27 | 2.39 | 1.27 | 0.92 | 0.46 |
| 2014 | -0.00 | -1.65 | -2.67 | -1.65 | -2.67 | -1.54 | -1.98 |
| 2015 | -0.16 | -0.90 | -1.78 | -0.90 | -1.78 | -0.92 | -1.22 |
| 2016 | -0.19 | 0.90 | 0.08 | 0.90 | 0.08 | 1.56 | 1.21 |
| 2017 | 0.28 | -0.51 | -1.53 | -0.51 | -1.53 | 0.27 | -0.16 |
| 2018 | 0.48 | 0.06 | -0.93 | 0.06 | -0.93 | -0.84 | -1.21 |
| 2019 | 1.04 | 1.59 | 0.66 | 1.59 | 0.66 | 1.37 | 1.09 |
| 2020 | 0.45 | -1.60 | -2.30 | -1.60 | -2.30 | -1.00 | -1.24 |
| 2021 | 0.27 | 0.79 | -0.03 | 0.79 | -0.03 | -0.35 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.09

- Top 1% of name-days: 1243% of the gross P&L (23% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.33% against 0.17%).
- Against the market: long side -0.04% a year (Sharpe -0.02), short side 0.20% (Sharpe 0.13; positive = its names lagged the market); long share -28%. Raw: long 7.84%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 233% | 0.39% | 0.36 | 0.34 |
| mid | -153% | -0.26% | -0.22 | 0.32 |
| high | 20% | 0.03% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAVL@2014-07-31 | ADVM | -0.113% | -67.2% | 650 |
| AXK@2004-01-02 | AXDX | 0.093% | 55.4% | 1302 |
| VRX@2004-01-02 | BHC | 0.086% | 51.0% | 2517 |
| UNT@2004-01-02 | UNT | -0.079% | -47.1% | 1929 |
| ASPS@2009-08-10 | ASPS | 0.073% | 43.6% | 2223 |
| MTDR@2012-02-02 | MTDR | 0.066% | 39.2% | 1992 |
| ATRA@2014-10-16 | ATRA | -0.061% | -36.4% | 1574 |
| ARVN@2018-09-27 | ARVN | 0.060% | 35.5% | 525 |
| ZOLT@2004-01-02 |  | 0.059% | 34.9% | 543 |
| ZONA@2004-01-02 | RPRX | -0.055% | -32.9% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00422 | 199.7% | 0.8419% | 50.1% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01271 | -62.3% | -0.7917% | -47.1% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | 0.01624 | -25.9% | -0.4202% | -25.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00367 | 95.1% | 0.3489% | 20.8% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.00682 | 38.4% | 0.2621% | 15.6% |  |
| 2021-05-07 | EPZM@2013-05-31 | EPZM | 0.01192 | 21.7% | 0.2591% | 15.4% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | 0.00919 | -27.7% | -0.2549% | -15.2% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00399 | 62.1% | 0.2479% | 14.8% |  |
| 2021-11-04 | RCII@2004-01-02 | RCII | 0.01333 | -18.4% | -0.2452% | -14.6% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | 0.00619 | 39.3% | 0.2434% | 14.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.31 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **31,586**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
