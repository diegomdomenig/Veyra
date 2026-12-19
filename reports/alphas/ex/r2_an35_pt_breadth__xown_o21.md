# r2_an35_pt_breadth__xown_o21

As main (42-session breadth) with the own 21-session log return through t-1 regressed out per session.

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 14% / 22% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.21 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 3.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.68% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.49 |
| residual Sharpe after momentum and reversal | 0.43 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.50 |
| rank IC x 100 | 0.30 | 0.41 |
| IC t-stat | 3.21 | 3.73 |
| P&L t-stat, gross, unsmoothed | 2.03 | 1.49 |
| Sharpe, gross, best-net half-life | 0.56 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.43** | 0.41 | 0.07 | 0.54 |
| unsmoothed (h0) | 0.65 | 0.43 | 0.41 | 0.07 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.11 | 0.17 | 0.03 | -0.02 | -0.02 | 0.80 | -0.08 | 0.37 | 0.16 | -0.39 | -0.30 | -0.28 | -0.24 | 0.29 | 0.72 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.65 | -0.24% | 1.64% | 13.0% |
| 2 | 0.09 | 0.59 | 0.23% | 1.02% | 8.1% |
| 5 | 0.14 | 0.56 | 0.34% | 0.81% | 6.4% |
| 10 | 0.16 | 0.52 | 0.42% | 0.67% | 5.3% |
| 20 | 0.21 | 0.50 | 0.56% | 0.54% | 4.3% |
| 40 | 0.29 | 0.53 | 0.83% | 0.43% | 3.4% |
| 60 | 0.35 | 0.56 | 1.02% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.29 | 0.32 | 0.32 | 0.32 | 0.32 | 0.32 | 0.31 | 0.29 | 0.27 | 0.27 | 0.25 | 0.25 | 0.23 | 0.27 | 0.28 | 0.30 | 0.26 | 0.24 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.12 | -0.81 | 0.12 | -0.81 | 0.34 | 0.09 |
| 2013 | 0.81 | 1.88 | 0.75 | 1.88 | 0.75 | 1.40 | 1.07 |
| 2014 | 0.01 | 1.05 | -0.02 | 1.05 | -0.02 | 0.85 | 0.45 |
| 2015 | 0.12 | 1.67 | 0.79 | 1.67 | 0.79 | 1.05 | 0.76 |
| 2016 | -0.06 | -1.02 | -1.88 | -1.02 | -1.88 | -0.75 | -1.05 |
| 2017 | -0.19 | 1.59 | 0.84 | 1.59 | 0.84 | 0.64 | 0.36 |
| 2018 | 0.49 | 0.81 | 0.04 | 0.81 | 0.04 | 0.91 | 0.69 |
| 2019 | 0.19 | -0.56 | -1.30 | -0.56 | -1.30 | -0.83 | -1.04 |
| 2020 | 0.66 | 0.77 | 0.28 | 0.77 | 0.28 | 0.70 | 0.56 |
| 2021 | 0.83 | 0.63 | 0.02 | 0.63 | 0.02 | 1.63 | 1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: 19% of the gross P&L (14% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.61% against 1.65%).
- Against the market: long side 1.30% a year (Sharpe 0.70), short side 0.35% (Sharpe 0.21; positive = its names lagged the market); long share 79%. Raw: long 9.18%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.36% | 0.47 | 0.16 |
| mid | 31% | 0.51% | 0.44 | 0.30 |
| high | 47% | 0.78% | 0.41 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.088% | 5.4% | 2493 |
| ZYNE@2015-08-05 | ZYNE | -0.083% | -5.0% | 481 |
| NFLX@2004-01-02 | NFLX | 0.082% | 4.9% | 2505 |
| KITE@2014-06-20 |  | 0.061% | 3.7% | 543 |
| AMD@2004-01-02 | AMD | 0.061% | 3.7% | 1525 |
| BCRX@2004-01-02 | BCRX | -0.051% | -3.1% | 700 |
| FL@2004-01-02 | FL | 0.050% | 3.0% | 2290 |
| INHX@2004-06-04 |  | 0.050% | 3.0% | 40 |
| SHOP@2015-05-21 | SHOP | 0.049% | 3.0% | 1353 |
| GPRO@2014-06-26 | GPRO | 0.048% | 2.9% | 966 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.01107 | 52.5% | -0.5811% | -3.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00345 | 140.1% | 0.4839% | 2.9% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.01156 | -34.1% | -0.3939% | -2.4% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.01276 | 28.0% | 0.3573% | 2.2% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00821 | -35.5% | 0.2914% | 1.8% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.01009 | -27.9% | 0.2818% | 1.7% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.01219 | 22.9% | -0.2785% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00147 | 170.8% | 0.2516% | 1.5% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.01174 | 20.8% | 0.2441% | 1.5% |  |
| 2017-08-03 | CENX@2004-01-02 | CENX | 0.01148 | -20.4% | -0.2339% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.30 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **92,801**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
