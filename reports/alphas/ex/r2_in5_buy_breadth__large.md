# r2_in5_buy_breadth__large

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB / sqrt(ROSTER + 1) where NB >= 2, traded in the more liquid half only; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.51** |
| Sharpe, gross, unsmoothed | -0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.53 / -0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.49 / -0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -120% / 35% / -24% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.51 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0069 / 1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.76 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.16 |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -2.55% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.12% / 0.47% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.51 | -0.22 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | -0.51 | -0.29 |
| residual Sharpe after momentum and reversal | -0.53 | -0.36 |
| Sharpe, gross, returns clipped at ±30% | -0.49 | -0.22 |
| rank IC x 100 | 0.07 | -0.12 |
| IC t-stat | 0.51 | -0.76 |
| P&L t-stat, gross, unsmoothed | -1.76 | -0.98 |
| Sharpe, gross, best-net half-life | -0.53 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 | -0.39 |
| best-net half-life | 10 | 60 |
| style R² | 0.19 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.51 | **-0.53** | -0.20 | 0.10 | 0.09 |
| unsmoothed (h0) | -0.51 | -0.53 | -0.20 | 0.10 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.13 | -0.11 | -0.07 | 0.06 | 0.03 | -0.33 | -0.12 | -0.22 | -0.07 | 0.18 | 0.21 | 0.23 | 0.24 | -0.12 | 0.19 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | -0.51 | -3.79% | 1.87% | 14.8% |
| 2 | -1.07 | -0.62 | -3.44% | 1.20% | 9.5% |
| 5 | -0.89 | -0.52 | -2.81% | 0.91% | 7.2% |
| 10 | -0.84 | -0.53 | -2.55% | 0.68% | 5.4% |
| 20 | -0.88 | -0.61 | -2.54% | 0.52% | 4.1% |
| 40 | -0.87 | -0.64 | -2.40% | 0.40% | 3.2% |
| 60 | -0.85 | -0.62 | -2.26% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.02 | 0.01 | -0.03 | 0.00 | 0.01 | 0.07 | 0.03 | 0.04 | 0.04 | 0.08 | 0.01 | 0.06 | 0.11 | 0.08 | 0.04 | 0.01 | 0.02 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -0.79 | -1.55 | -0.79 | -1.55 | -1.58 | -1.96 |
| 2013 | 0.44 | 1.18 | 0.42 | 1.18 | 0.42 | 0.08 | -0.30 |
| 2014 | 0.04 | -2.20 | -3.02 | -2.20 | -3.02 | -0.75 | -1.08 |
| 2015 | -0.07 | -1.29 | -1.82 | -1.29 | -1.82 | -1.53 | -1.83 |
| 2016 | 0.46 | -0.09 | -0.67 | -0.09 | -0.67 | 1.14 | 0.80 |
| 2017 | 0.15 | -0.38 | -1.07 | -0.38 | -1.07 | -0.33 | -0.65 |
| 2018 | 0.39 | 0.11 | -0.59 | 0.11 | -0.59 | -0.63 | -0.97 |
| 2019 | -0.20 | -0.60 | -1.38 | -0.60 | -1.38 | -0.44 | -0.76 |
| 2020 | -0.33 | -1.34 | -1.85 | -1.34 | -1.85 | -1.03 | -1.27 |
| 2021 | -0.49 | 0.50 | -0.10 | 0.50 | -0.10 | -0.17 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.51

- Top 1% of name-days: -120% of the gross P&L (35% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe -0.49 (return a year -1.57% against -1.68%).
- Against the market: long side -2.68% a year (Sharpe -0.63), short side 0.98% (Sharpe 0.36; positive = its names lagged the market); long share 157%. Raw: long 5.24%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | n/a | 0.00 |
| mid | 50% | -0.84% | -0.36 | 0.33 |
| high | 50% | -0.84% | -0.32 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | 0.241% | -14.3% | 2390 |
| VRX@2004-01-02 | BHC | 0.236% | -14.1% | 2412 |
| WPXw@2011-12-12 |  | -0.200% | 11.9% | 1915 |
| GMCR@2004-01-02 |  | -0.192% | 11.5% | 1039 |
| CNX@2004-01-02 | CNX | 0.178% | -10.6% | 1596 |
| MAXR@2017-10-10 | MAXR | 0.177% | -10.5% | 198 |
| ECA@2004-01-02 | ECA | -0.158% | 9.4% | 1816 |
| FAST@2004-01-02 | FAST | 0.136% | -8.1% | 2412 |
| TEX@2004-01-02 | TEX | -0.134% | 8.0% | 1864 |
| HRB@2004-01-02 | HRB | 0.127% | -7.5% | 2310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.02058 | 62.1% | 1.2779% | -7.6% |  |
| 2020-10-29 | HOME@2016-08-04 | HOME | 0.05052 | -22.3% | -1.1279% | 6.7% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.02358 | -44.1% | -1.0394% | 6.2% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | 0.02638 | 35.5% | 0.9365% | -5.6% |  |
| 2019-07-30 | CNX@2004-01-02 | CNX | 0.03231 | 26.3% | 0.8508% | -5.1% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.02360 | 35.7% | 0.8418% | -5.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01197 | 67.6% | 0.8095% | -4.8% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.01636 | 47.3% | 0.7736% | -4.6% |  |
| 2016-04-26 | AVII@2004-01-02 | SRPT | 0.02928 | -26.3% | -0.7696% | 4.6% |  |
| 2020-11-09 | CLR@2007-05-15 | CLR | 0.04683 | 16.4% | 0.7690% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.10 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **32,034**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
