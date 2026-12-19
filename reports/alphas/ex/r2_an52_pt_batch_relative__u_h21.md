# r2_an52_pt_batch_relative__u_h21

As u, DECAY over 21 sessions.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 18% / 31% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 1.84% |
| daily turnover | 11.1% |
| cost-model cost a year | 3.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.88% / 1.61% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.94 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.94 |
| residual Sharpe after momentum and reversal | 0.76 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.94 |
| rank IC x 100 | 0.07 | 0.09 |
| IC t-stat | 1.59 | 2.14 |
| P&L t-stat, gross, unsmoothed | 2.55 | 2.72 |
| Sharpe, gross, best-net half-life | 0.77 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.51 |
| best-net half-life | 5 | 40 |
| style R² | 0.03 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.76** | 0.04 | 0.18 | 0.02 |
| unsmoothed (h0) | 0.86 | 0.76 | 0.04 | 0.18 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | 0.04 | -0.05 | 0.03 | 0.06 | 0.01 | -0.16 | 0.02 | -0.04 | -0.05 | -0.01 | -0.04 | -0.04 | 0.03 | 0.03 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.86 | 1.67% | 2.80% | 22.3% |
| 2 | 0.33 | 0.74 | 1.68% | 1.89% | 15.0% |
| 5 | 0.41 | 0.77 | 1.84% | 1.40% | 11.1% |
| 10 | 0.30 | 0.64 | 1.11% | 1.00% | 7.9% |
| 20 | 0.31 | 0.63 | 0.89% | 0.69% | 5.5% |
| 40 | 0.26 | 0.58 | 0.62% | 0.50% | 3.9% |
| 60 | 0.22 | 0.53 | 0.47% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.09 | 0.11 | 0.09 | 0.12 | 0.13 | 0.12 | 0.08 | 0.08 | 0.06 | 0.03 | 0.01 | 0.04 | 0.05 | 0.09 | 0.11 | 0.08 | 0.08 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.82 | 0.18 | 0.82 | 0.18 | 0.68 | 0.24 |
| 2013 | -0.13 | 0.39 | -0.53 | 0.39 | -0.53 | 0.37 | -0.22 |
| 2014 | 0.00 | 0.81 | 0.09 | 0.81 | 0.09 | -0.10 | -0.55 |
| 2015 | 0.06 | 1.51 | 1.01 | 1.51 | 1.01 | 1.77 | 1.45 |
| 2016 | 0.08 | 0.25 | -0.30 | 0.25 | -0.30 | 0.22 | -0.12 |
| 2017 | 0.03 | 1.21 | 0.92 | 1.21 | 0.92 | 0.80 | 0.61 |
| 2018 | -0.16 | -0.44 | -1.38 | -0.44 | -1.38 | 0.02 | -0.56 |
| 2019 | 0.25 | 2.37 | 1.53 | 2.37 | 1.53 | 1.83 | 1.28 |
| 2020 | 0.23 | 0.82 | 0.21 | 0.82 | 0.21 | 1.27 | 0.88 |
| 2021 | 0.09 | 0.93 | 0.08 | 0.93 | 0.08 | 1.29 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 70% of the gross P&L (18% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 3.86% against 4.72%).
- Against the market: long side 1.58% a year (Sharpe 0.29), short side 3.14% (Sharpe 0.67; positive = its names lagged the market); long share 33%. Raw: long 8.75%, short -4.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.87% | 0.51 | 0.09 |
| mid | 49% | 2.29% | 0.81 | 0.25 |
| high | 12% | 0.56% | 0.15 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 1.038% | 22.0% | 193 |
| VRX@2004-01-02 | BHC | 0.510% | 10.8% | 305 |
| WLL@2004-01-02 | WLL | -0.432% | -9.2% | 719 |
| HPQ@2004-01-02 | HPQ | 0.368% | 7.8% | 397 |
| SM@2004-01-02 | SM | -0.308% | -6.5% | 626 |
| ADXS@2013-10-17 | ADXS | 0.294% | 6.2% | 21 |
| OVAS@2013-04-30 | OVAS | 0.269% | 5.7% | 21 |
| DNR@2004-01-02 | DNR | -0.250% | -5.3% | 192 |
| SWN@2004-01-02 | SWN | -0.239% | -5.1% | 387 |
| LPI@2011-12-15 | LPI | 0.234% | 5.0% | 239 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.07895 | 119.6% | 9.4437% | 20.0% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.06662 | -48.7% | 3.2446% | 6.9% |  |
| 2016-03-02 | ADXS@2013-10-17 | ADXS | 0.06440 | 26.6% | 1.7136% | 3.6% |  |
| 2012-02-08 | ONE@2010-06-17 | ONE | 0.10854 | -15.5% | -1.6804% | -3.6% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03056 | 54.5% | -1.6641% | -3.5% |  |
| 2014-08-04 | NE@2004-01-02 | NE | 0.11101 | -13.1% | -1.4573% | -3.1% |  |
| 2015-10-23 | HZNP@2011-07-28 | HZNP | 0.04721 | 30.0% | 1.4177% | 3.0% |  |
| 2016-01-25 | OVAS@2013-04-30 | OVAS | -0.08568 | -15.2% | 1.3027% | 2.8% |  |
| 2015-10-21 | VRX@2004-01-02 | VRX | -0.06745 | -19.2% | 1.2929% | 2.7% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.03252 | -37.5% | -1.2209% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.15 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **93,179**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
