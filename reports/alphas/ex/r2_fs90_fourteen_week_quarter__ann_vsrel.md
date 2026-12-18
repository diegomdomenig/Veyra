# r2_fs90_fourteen_week_quarter__ann_vsrel

Anniversary leg alone, ranked only among names with an expected release in the same window (other expected releasers 0); names outside NaN.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 57% / 34% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.53 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0166 / 0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -2.41 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 24.9% |
| cost-model cost a year | 30.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 1.46% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.28 |
| residual Sharpe after momentum and reversal | 0.27 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.32 |
| rank IC x 100 | -0.07 | 0.12 |
| IC t-stat | -0.53 | 1.03 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.88 |
| Sharpe, gross, best-net half-life | 0.26 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.27** | -0.06 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.26 | 0.27 | -0.06 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | -0.04 | 0.03 | -0.03 | -0.04 | -0.01 | 0.00 | 0.01 | 0.02 | 0.02 | 0.00 | 0.02 | 0.04 | -0.02 | 0.01 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.26 | -0.46% | 3.14% | 24.9% |
| 2 | -0.25 | -0.04 | -2.60% | 2.05% | 16.3% |
| 5 | -0.18 | 0.02 | -1.55% | 1.52% | 12.0% |
| 10 | -0.36 | -0.18 | -2.69% | 1.14% | 9.0% |
| 20 | -0.21 | -0.05 | -1.30% | 0.77% | 6.1% |
| 40 | -0.21 | -0.02 | -0.81% | 0.48% | 3.8% |
| 60 | -0.33 | -0.13 | -1.11% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.12 | -0.03 | 0.05 | -0.02 | -0.02 | 0.00 | 0.11 | 0.01 | 0.08 | 0.06 | 0.06 | 0.07 | 0.07 | 0.11 | 0.15 | 0.15 | 0.01 | -0.11 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.79 | 1.48 | 1.79 | 1.48 | 1.79 | 1.48 |
| 2013 | -0.15 | 1.21 | 0.87 | 1.21 | 0.87 | 1.21 | 0.87 |
| 2014 | -0.63 | -0.69 | -0.87 | -0.69 | -0.87 | -0.69 | -0.87 |
| 2015 | 0.31 | 0.66 | 0.21 | 0.66 | 0.21 | 0.66 | 0.21 |
| 2016 | -0.16 | -0.66 | -1.02 | -0.66 | -1.02 | -0.66 | -1.02 |
| 2017 | 0.18 | 0.10 | -0.25 | 0.10 | -0.25 | 0.10 | -0.25 |
| 2018 | 0.44 | 0.91 | 0.49 | 0.91 | 0.49 | 0.91 | 0.49 |
| 2019 | -0.20 | -0.27 | -0.54 | -0.27 | -0.54 | -0.27 | -0.54 |
| 2020 | -0.22 | -0.12 | -0.36 | -0.12 | -0.36 | -0.12 | -0.36 |
| 2021 | -0.44 | 1.12 | 0.70 | 1.12 | 0.70 | 1.12 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 11% of the gross P&L (57% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 3.15% against 2.81%).
- Against the market: long side 1.32% a year (Sharpe 0.26), short side 1.46% (Sharpe 0.14; positive = its names lagged the market); long share 47%. Raw: long 5.77%, short -2.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.59% | -0.08 | 0.16 |
| mid | 78% | 2.18% | 0.35 | 0.17 |
| high | 43% | 1.22% | 0.21 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.761% | -62.7% | 115 |
| NTAP@2004-01-02 | NTAP | -0.870% | -31.0% | 296 |
| FSLR@2006-11-17 | FSLR | 0.868% | 30.9% | 341 |
| VSI@2009-10-28 | VSI | 0.749% | 26.7% | 233 |
| LZB@2004-01-02 | LZB | -0.658% | -23.4% | 125 |
| SCS@2004-01-02 | SCS | 0.562% | 20.0% | 159 |
| LW@2016-11-10 | LW | 0.548% | 19.5% | 79 |
| WDC@2004-01-02 | WDC | 0.539% | 19.2% | 348 |
| SGH@2017-05-24 | SGH | 0.502% | 17.9% | 73 |
| HDS@2013-06-27 | HDS | 0.489% | 17.4% | 113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.33424 | 47.2% | -15.7809% | -56.2% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | -0.37077 | 22.1% | -8.2079% | -29.2% |  |
| 2013-02-26 | VSI@2009-10-28 | VSI | -0.38935 | -18.6% | 7.2549% | 25.8% |  |
| 2016-08-18 | NTAP@2004-01-02 | NTAP | -0.27524 | 17.4% | -4.7988% | -17.1% |  |
| 2021-11-23 | DY@2004-01-02 | DY | 0.23228 | 19.7% | 4.5649% | 16.3% |  |
| 2021-07-27 | LW@2016-11-10 | LW | -0.32109 | -13.5% | 4.3428% | 15.5% |  |
| 2013-11-12 | HOLX@2004-01-02 | HOLX | -0.41303 | -10.4% | 4.3091% | 15.4% |  |
| 2019-09-25 | SGH@2017-05-24 | SGH | -0.35261 | -11.4% | 4.0299% | 14.4% |  |
| 2012-09-20 | MLHR@2004-01-02 | MLHR | -0.45922 | -8.5% | 3.9117% | 13.9% |  |
| 2014-11-07 | VSAT@2004-01-02 | VSAT | -0.43112 | 8.5% | -3.6702% | -13.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.13 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **62,386**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
