# r2_pr17_predicted_jump_premium__day

As the main one, window -2..+2: around the predicted day only.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 345% / 49% / 78% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.23 |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -1.54 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.34 |
| residual Sharpe after momentum and reversal | 0.30 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.21 |
| rank IC x 100 | 0.06 | -0.13 |
| IC t-stat | 0.30 | -0.75 |
| P&L t-stat, gross, unsmoothed | 1.12 | 1.09 |
| Sharpe, gross, best-net half-life | -0.14 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 | -0.69 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.30** | -0.05 | 0.14 | 0.01 |
| unsmoothed (h0) | 0.35 | 0.30 | -0.05 | 0.14 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | -0.17 | 0.08 | -0.05 | -0.02 | -0.09 | -0.00 | -0.15 | 0.08 | 0.09 | 0.09 | 0.22 | 0.12 | -0.13 | 0.09 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | 0.35 | -7.37% | 9.21% | 73.1% |
| 2 | -1.23 | -0.15 | -4.72% | 3.89% | 30.8% |
| 5 | -1.23 | -0.25 | -3.12% | 2.25% | 17.8% |
| 10 | -1.34 | -0.39 | -2.33% | 1.40% | 11.1% |
| 20 | -1.15 | -0.27 | -1.50% | 0.90% | 7.2% |
| 40 | -0.87 | -0.16 | -1.06% | 0.62% | 4.9% |
| 60 | -0.77 | -0.14 | -0.94% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.04 | -0.09 | -0.17 | -0.23 | -0.16 | -0.25 | -0.25 | -0.22 | -0.07 | -0.12 | -0.42 | -0.17 | 0.00 | 0.17 | 0.28 | -0.00 | -0.14 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.32 | -1.65 | -3.59 | -1.65 | -3.59 | -0.92 | -1.56 |
| 2013 | 0.51 | 1.30 | -0.75 | 1.30 | -0.75 | 0.20 | -0.59 |
| 2014 | 0.14 | 1.66 | -0.56 | 1.66 | -0.56 | -0.05 | -0.74 |
| 2015 | -0.00 | 0.70 | -1.34 | 0.70 | -1.34 | 0.84 | 0.24 |
| 2016 | 0.37 | 2.37 | 0.71 | 2.37 | 0.71 | 1.30 | 0.65 |
| 2017 | 0.00 | -0.32 | -2.29 | -0.32 | -2.29 | -1.12 | -1.78 |
| 2018 | -0.27 | 0.24 | -1.65 | 0.24 | -1.65 | -0.69 | -1.37 |
| 2019 | -0.08 | -0.15 | -1.80 | -0.15 | -1.80 | -0.91 | -1.59 |
| 2020 | -0.39 | 1.65 | 0.57 | 1.65 | 0.57 | -1.54 | -2.11 |
| 2021 | 0.63 | -1.57 | -2.61 | -1.57 | -2.61 | 1.40 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: 345% of the gross P&L (49% of the absolute contributions); top 10 names: 78%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 1.27% against 2.09%).
- Against the market: long side 1.93% a year (Sharpe 0.30), short side 0.19% (Sharpe 0.09; positive = its names lagged the market); long share 91%. Raw: long 9.65%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.66% | 0.18 | 0.30 |
| mid | 71% | 1.49% | 0.39 | 0.32 |
| high | -3% | -0.06% | -0.02 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLUG@2004-01-02 | PLUG | 0.488% | 23.3% | 377 |
| FLXN@2014-02-12 |  | 0.481% | 23.0% | 1052 |
| GES@2004-01-02 | GES | 0.467% | 22.3% | 2514 |
| RECN@2004-01-02 | RGP | -0.402% | -19.2% | 2325 |
| DALw@2007-04-26 | DAL | -0.383% | -18.3% | 2514 |
| ULTA@2007-10-25 | ULTA | 0.365% | 17.5% | 2514 |
| WVE@2015-11-11 | WVE | 0.357% | 17.1% | 447 |
| MW@2004-01-02 | TLRD | -0.352% | -16.8% | 1947 |
| GME@2004-01-02 | GME | 0.314% | 15.0% | 2283 |
| GIII@2004-01-02 | GIII | 0.295% | 14.1% | 2514 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.09313 | 58.7% | 5.4621% | 26.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.03954 | 124.5% | 4.9223% | 23.6% |  |
| 2020-06-30 | AYI@2004-01-02 | AYI | 0.43202 | 7.2% | 3.1000% | 14.8% |  |
| 2020-06-29 | AYI@2004-01-02 | AYI | 0.43514 | 5.8% | 2.5145% | 12.0% |  |
| 2021-12-27 | ALNY@2004-05-28 | ALNY | 0.13768 | -17.1% | -2.3547% | -11.3% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.03634 | 57.4% | 2.0858% | 10.0% |  |
| 2021-12-21 | RAD@2004-01-02 | RAD | 0.09527 | 21.4% | 2.0360% | 9.7% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.03599 | 52.7% | 1.8966% | 9.1% |  |
| 2013-09-13 | ULTA@2007-10-25 | ULTA | 0.10930 | 17.3% | 1.8955% | 9.1% |  |
| 2020-07-06 | PLUG@2004-01-02 | PLUG | 0.19570 | 9.7% | 1.8925% | 9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.10 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **7,114**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
