# r2_fc10_cash_vs_accrual_growth__fcf_h1_n50

__fcf on the first session after the 10-Q only, on sessions with at least 50 such names.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.14** |
| Sharpe, gross, unsmoothed | 2.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.17 / 2.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.20 / 2.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0414 |
| IC information ratio, annualised | 7.73 |
| IC t-stat (Newey-West, 10 lags) | 9.36 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0414 / 9.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.38 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / -0.35% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 1% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.14 | 1.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.14 | 1.91 |
| residual Sharpe after momentum and reversal | 2.17 | 1.92 |
| Sharpe, gross, returns clipped at ±30% | 2.20 | 2.01 |
| rank IC x 100 | 4.14 | 3.75 |
| IC t-stat | 9.36 | 7.77 |
| P&L t-stat, gross, unsmoothed | 5.38 | 4.97 |
| Sharpe, gross, best-net half-life | 0.69 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.30 |
| best-net half-life | 40 | 40 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.14 | **2.17** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 2.14 | 2.17 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.03 | -0.05 | 0.06 | -0.02 | 0.00 | -0.03 | 0.14 | -0.07 | -0.01 | -0.00 | 0.02 | -0.04 | 0.04 | -0.00 | 0.04 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 2.14 | -0.06% | 3.54% | 28.1% |
| 2 | -0.07 | 1.50 | -0.08% | 1.92% | 15.3% |
| 5 | 0.17 | 1.51 | 0.25% | 1.91% | 15.1% |
| 10 | -0.66 | 0.71 | -0.99% | 1.94% | 15.4% |
| 20 | -0.48 | 0.79 | -0.79% | 1.91% | 15.2% |
| 40 | 0.25 | 0.69 | 0.42% | 0.51% | 4.1% |
| 60 | 0.15 | 0.60 | 0.23% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 4.14 | 1.80 | 0.48 | 1.01 | 0.98 | 0.63 | 0.46 | 0.83 | 0.21 | 0.75 | 1.72 | -0.10 | -0.25 | 0.10 | 0.38 | 0.20 | 0.47 | 0.82 | -0.31 | -0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.67 | 2.02 | -0.98 | 2.02 | -0.98 | 0.84 | 0.36 |
| 2013 | 3.83 | 1.85 | -0.82 | 1.85 | -0.82 | 0.56 | 0.06 |
| 2014 | 3.72 | 2.58 | 0.24 | 2.58 | 0.24 | 0.83 | 0.30 |
| 2015 | 2.70 | 0.45 | -1.52 | 0.45 | -1.52 | 1.54 | 0.99 |
| 2016 | 6.54 | 3.50 | 1.00 | 3.50 | 1.00 | 0.21 | -0.25 |
| 2017 | 6.38 | 3.35 | 1.01 | 3.35 | 1.01 | 1.53 | 1.08 |
| 2018 | 5.47 | 3.00 | 0.76 | 3.00 | 0.76 | 1.41 | 0.92 |
| 2019 | 2.36 | 1.50 | -0.89 | 1.50 | -0.89 | 1.28 | 0.84 |
| 2020 | 3.34 | 2.20 | 0.67 | 2.20 | 0.67 | -2.07 | -2.41 |
| 2021 | 2.85 | 1.76 | -0.44 | 1.76 | -0.44 | 2.47 | 2.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.14

- Top 1% of name-days: 19% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 2.20 (return a year 3.57% against 3.51%).
- Against the market: long side 2.08% a year (Sharpe 1.59), short side 1.43% (Sharpe 1.00; positive = its names lagged the market); long share 59%. Raw: long 2.99%, short 0.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.53% | 1.33 | 0.05 |
| mid | 38% | 1.32% | 1.32 | 0.05 |
| high | 19% | 0.66% | 0.80 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VECO@2004-01-02 | VECO | 0.097% | 2.8% | 31 |
| ORB@2004-01-02 | ORB | 0.086% | 2.4% | 9 |
| EPZM@2013-05-31 | EPZM | 0.079% | 2.3% | 21 |
| VNDA@2006-04-12 | VNDA | -0.077% | -2.2% | 23 |
| MGNX@2013-10-10 | MGNX | 0.074% | 2.1% | 25 |
| GOGO@2013-06-21 | GOGO | 0.068% | 1.9% | 16 |
| FOE@2004-01-02 | FOE | 0.067% | 1.9% | 28 |
| DAN@2008-02-01 | DAN | -0.066% | -1.9% | 20 |
| FET@2012-04-12 | FET | 0.057% | 1.6% | 19 |
| X@2004-01-02 | X | 0.055% | 1.6% | 23 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.05214 | 16.5% | 0.8615% | 2.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00717 | 95.9% | -0.6875% | -2.0% |  |
| 2015-08-12 | ENV@2010-07-29 | ENV | -0.02933 | 21.8% | -0.6399% | -1.8% |  |
| 2018-05-08 | GOGO@2013-06-21 | GOGO | -0.01581 | -35.7% | 0.5637% | 1.6% |  |
| 2018-10-30 | FSLR@2006-11-17 | FSLR | -0.06577 | 7.8% | -0.5104% | -1.5% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00668 | -69.3% | -0.4630% | -1.3% |  |
| 2013-08-07 | ADVS@2004-01-02 | ADVS | 0.05176 | -8.2% | -0.4257% | -1.2% |  |
| 2016-11-09 | ASTE@2004-01-02 | ASTE | 0.02580 | 16.1% | 0.4159% | 1.2% |  |
| 2019-07-30 | CLB@2004-01-02 | CLB | -0.06056 | 6.8% | -0.4111% | -1.2% |  |
| 2021-02-24 | MOS@2004-10-25 | MOS | -0.04471 | 8.8% | -0.3922% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 5.05 | 3.80 | -0.94 |

## Trials

Trials in this window, every evaluation counted: **50,878**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
