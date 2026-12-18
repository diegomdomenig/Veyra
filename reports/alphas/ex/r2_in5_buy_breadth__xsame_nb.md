# r2_in5_buy_breadth__xsame_nb

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; without same-date same-price group purchases; NB alone including single buyers; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1012% / 23% / 55% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / -0.00% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.26 |
| residual Sharpe after momentum and reversal | 0.21 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.30 |
| rank IC x 100 | 0.26 | 0.07 |
| IC t-stat | 1.90 | 0.63 |
| P&L t-stat, gross, unsmoothed | 0.35 | 0.80 |
| Sharpe, gross, best-net half-life | -0.12 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.21** | -0.15 | 0.04 | 0.14 |
| unsmoothed (h0) | 0.12 | 0.21 | -0.15 | 0.04 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.19 | -0.21 | -0.10 | 0.06 | -0.04 | -0.52 | -0.08 | -0.32 | -0.08 | 0.37 | 0.39 | 0.33 | 0.41 | -0.25 | 0.48 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.12 | -1.42% | 1.39% | 11.0% |
| 2 | -0.63 | 0.04 | -1.17% | 0.98% | 7.8% |
| 5 | -0.53 | 0.03 | -0.97% | 0.77% | 6.1% |
| 10 | -0.49 | -0.01 | -0.88% | 0.61% | 4.8% |
| 20 | -0.49 | -0.09 | -0.88% | 0.48% | 3.8% |
| 40 | -0.46 | -0.11 | -0.83% | 0.39% | 3.1% |
| 60 | -0.45 | -0.12 | -0.83% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.28 | 0.29 | 0.32 | 0.35 | 0.35 | 0.34 | 0.35 | 0.29 | 0.27 | 0.33 | 0.30 | 0.29 | 0.28 | 0.26 | 0.20 | 0.17 | 0.15 | 0.15 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.54 | -0.38 | 0.54 | -0.38 | -0.02 | -0.39 |
| 2013 | 0.46 | 2.50 | 1.38 | 2.50 | 1.38 | 0.91 | 0.45 |
| 2014 | -0.01 | -1.77 | -2.79 | -1.77 | -2.79 | -1.68 | -2.12 |
| 2015 | -0.22 | -0.81 | -1.69 | -0.81 | -1.69 | -0.92 | -1.22 |
| 2016 | -0.20 | 0.93 | 0.13 | 0.93 | 0.13 | 1.58 | 1.24 |
| 2017 | 0.25 | -0.62 | -1.64 | -0.62 | -1.64 | 0.26 | -0.15 |
| 2018 | 0.51 | 0.16 | -0.81 | 0.16 | -0.81 | -0.79 | -1.15 |
| 2019 | 1.09 | 1.72 | 0.78 | 1.72 | 0.78 | 1.34 | 1.06 |
| 2020 | 0.37 | -1.52 | -2.23 | -1.52 | -2.23 | -1.05 | -1.29 |
| 2021 | 0.31 | 0.73 | -0.10 | 0.73 | -0.10 | -0.37 | -0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: 1012% of the gross P&L (23% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.38% against 0.22%).
- Against the market: long side 0.04% a year (Sharpe 0.02), short side 0.16% (Sharpe 0.11; positive = its names lagged the market); long share 20%. Raw: long 7.92%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 176% | 0.38% | 0.35 | 0.34 |
| mid | -82% | -0.18% | -0.15 | 0.33 |
| high | 6% | 0.01% | 0.01 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAVL@2014-07-31 | ADVM | -0.116% | -53.2% | 650 |
| VRX@2004-01-02 | BHC | 0.086% | 39.8% | 2517 |
| UNT@2004-01-02 | UNT | -0.080% | -37.0% | 1929 |
| AXK@2004-01-02 | AXDX | 0.079% | 36.3% | 1302 |
| ASPS@2009-08-10 | ASPS | 0.074% | 34.1% | 2223 |
| MTDR@2012-02-02 | MTDR | 0.074% | 34.0% | 1992 |
| ATRA@2014-10-16 | ATRA | -0.063% | -29.0% | 1574 |
| ZOLT@2004-01-02 |  | 0.063% | 28.9% | 543 |
| ARVN@2018-09-27 | ARVN | 0.061% | 28.0% | 525 |
| ZONA@2004-01-02 | RPRX | -0.058% | -26.5% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00438 | 199.7% | 0.8740% | 40.3% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01302 | -62.3% | -0.8112% | -37.4% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | 0.01665 | -25.9% | -0.4309% | -19.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00372 | 95.1% | 0.3535% | 16.3% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.00751 | 38.4% | 0.2888% | 13.3% |  |
| 2021-05-07 | EPZM@2013-05-31 | EPZM | 0.01245 | 21.7% | 0.2706% | 12.5% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | 0.00964 | -27.7% | -0.2673% | -12.3% |  |
| 2021-11-04 | RCII@2004-01-02 | RCII | 0.01408 | -18.4% | -0.2590% | -11.9% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00402 | 62.1% | 0.2496% | 11.5% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | 0.00634 | 39.3% | 0.2489% | 11.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.31 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **32,580**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
