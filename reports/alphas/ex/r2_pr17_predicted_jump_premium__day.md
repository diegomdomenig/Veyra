# r2_pr17_predicted_jump_premium__day

As the main one, window -2..+2: around the predicted day only.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 388% / 49% / 87% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.27 |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -0.85% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / -0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.30 |
| residual Sharpe after momentum and reversal | 0.25 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.17 |
| rank IC x 100 | 0.03 | -0.25 |
| IC t-stat | 0.16 | -1.44 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.97 |
| Sharpe, gross, best-net half-life | -0.06 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.63 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.25** | -0.04 | 0.15 | 0.01 |
| unsmoothed (h0) | 0.30 | 0.25 | -0.04 | 0.15 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | -0.18 | 0.10 | -0.05 | -0.02 | -0.10 | 0.01 | -0.14 | 0.08 | 0.06 | 0.06 | 0.23 | 0.06 | -0.12 | 0.09 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | 0.30 | -7.64% | 9.22% | 73.2% |
| 2 | -1.27 | -0.20 | -4.92% | 3.89% | 30.8% |
| 5 | -1.27 | -0.29 | -3.24% | 2.25% | 17.8% |
| 10 | -1.36 | -0.42 | -2.38% | 1.40% | 11.1% |
| 20 | -1.14 | -0.25 | -1.49% | 0.91% | 7.2% |
| 40 | -0.83 | -0.12 | -1.02% | 0.62% | 4.9% |
| 60 | -0.68 | -0.06 | -0.85% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.05 | -0.07 | -0.15 | -0.18 | -0.09 | -0.22 | -0.29 | -0.22 | -0.09 | -0.16 | -0.42 | -0.17 | -0.02 | 0.14 | 0.21 | 0.04 | -0.11 | -0.11 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | -1.35 | -3.25 | -1.35 | -3.25 | -1.37 | -2.01 |
| 2013 | 0.49 | 1.04 | -1.08 | 1.04 | -1.08 | 0.03 | -0.74 |
| 2014 | 0.20 | 1.48 | -0.65 | 1.48 | -0.65 | 0.27 | -0.39 |
| 2015 | 0.17 | 0.66 | -1.41 | 0.66 | -1.41 | 0.89 | 0.31 |
| 2016 | 0.34 | 2.41 | 0.69 | 2.41 | 0.69 | 1.27 | 0.63 |
| 2017 | -0.19 | -0.28 | -2.24 | -0.28 | -2.24 | -0.67 | -1.33 |
| 2018 | -0.35 | -0.15 | -1.96 | -0.15 | -1.96 | -0.24 | -0.87 |
| 2019 | -0.27 | -0.29 | -1.94 | -0.29 | -1.94 | -0.77 | -1.43 |
| 2020 | -0.60 | 1.72 | 0.64 | 1.72 | 0.64 | -1.59 | -2.16 |
| 2021 | 0.71 | -1.53 | -2.57 | -1.53 | -2.57 | 1.43 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: 388% of the gross P&L (49% of the absolute contributions); top 10 names: 87%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 1.05% against 1.83%).
- Against the market: long side 1.87% a year (Sharpe 0.29), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 9.56%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.85% | 0.23 | 0.29 |
| mid | 66% | 1.22% | 0.32 | 0.32 |
| high | -13% | -0.23% | -0.06 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLUG@2004-01-02 | PLUG | 0.490% | 26.7% | 440 |
| FLXN@2014-02-12 |  | 0.482% | 26.3% | 1052 |
| GES@2004-01-02 | GES | 0.473% | 25.8% | 2514 |
| RECN@2004-01-02 | RGP | -0.396% | -21.6% | 2302 |
| MW@2004-01-02 | TLRD | -0.390% | -21.3% | 1947 |
| DALw@2007-04-26 | DAL | -0.382% | -20.8% | 2514 |
| WVE@2015-11-11 | WVE | 0.364% | 19.8% | 447 |
| ULTA@2007-10-25 | ULTA | 0.356% | 19.4% | 2514 |
| GME@2004-01-02 | GME | 0.313% | 17.1% | 2283 |
| GIII@2004-01-02 | GIII | 0.296% | 16.1% | 2514 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.09335 | 58.7% | 5.4749% | 29.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.03957 | 124.5% | 4.9256% | 26.9% |  |
| 2020-06-30 | AYI@2004-01-02 | AYI | 0.43230 | 7.2% | 3.1020% | 16.9% |  |
| 2020-06-29 | AYI@2004-01-02 | AYI | 0.43517 | 5.8% | 2.5146% | 13.7% |  |
| 2021-12-27 | ALNY@2004-05-28 | ALNY | 0.13736 | -17.1% | -2.3493% | -12.8% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.03774 | 57.4% | 2.1661% | 11.8% |  |
| 2021-12-21 | RAD@2004-01-02 | RAD | 0.09482 | 21.4% | 2.0264% | 11.1% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.03606 | 52.7% | 1.9002% | 10.4% |  |
| 2020-07-06 | PLUG@2004-01-02 | PLUG | 0.19533 | 9.7% | 1.8889% | 10.3% |  |
| 2020-04-01 | DALw@2007-04-26 | DAL | 0.11537 | -16.3% | -1.8844% | -10.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.12 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **3,544**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
