# r2_an52_pt_batch_relative__init

Sector launch: at least 4 initiations by one broker in one 2-digit SIC and session, x = the upside at issue U relative to the launch's mean and sd, DECAY 42.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 15% / 37% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 2.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 13.1% |
| cost-model cost a year | 7.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 2.35% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.54 |
| residual Sharpe after momentum and reversal | 0.37 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.57 |
| rank IC x 100 | 0.06 | 0.09 |
| IC t-stat | 1.59 | 2.28 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.62 |
| Sharpe, gross, best-net half-life | 0.48 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.25 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.37** | 0.10 | 0.15 | 0.02 |
| unsmoothed (h0) | 0.48 | 0.37 | 0.10 | 0.15 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | 0.04 | -0.02 | 0.00 | 0.06 | 0.07 | -0.13 | 0.05 | 0.01 | -0.08 | -0.03 | -0.08 | -0.05 | 0.08 | 0.03 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.48 | 0.65% | 1.65% | 13.1% |
| 2 | 0.07 | 0.36 | 0.34% | 1.24% | 9.8% |
| 5 | -0.03 | 0.24 | -0.12% | 1.00% | 8.0% |
| 10 | -0.27 | -0.02 | -1.12% | 0.80% | 6.4% |
| 20 | -0.30 | -0.05 | -1.03% | 0.60% | 4.8% |
| 40 | -0.31 | -0.06 | -0.89% | 0.46% | 3.6% |
| 60 | -0.30 | -0.06 | -0.80% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.05 | 0.04 | 0.04 | 0.08 | 0.05 | 0.07 | 0.08 | 0.08 | 0.10 | 0.10 | 0.08 | 0.08 | 0.08 | 0.08 | 0.07 | 0.04 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.67 | 0.29 | 0.67 | 0.29 | 0.67 | 0.29 |
| 2013 | -0.02 | 0.19 | -0.30 | 0.19 | -0.30 | 0.19 | -0.30 |
| 2014 | 0.01 | 0.10 | -0.38 | 0.10 | -0.38 | 0.10 | -0.38 |
| 2015 | 0.06 | 1.75 | 1.37 | 1.75 | 1.37 | 1.75 | 1.37 |
| 2016 | -0.11 | -0.20 | -0.50 | -0.20 | -0.50 | -0.20 | -0.50 |
| 2017 | 0.16 | 0.89 | 0.64 | 0.89 | 0.64 | 0.89 | 0.64 |
| 2018 | 0.01 | 0.96 | 0.39 | 0.96 | 0.39 | 0.96 | 0.39 |
| 2019 | 0.10 | 0.55 | 0.13 | 0.55 | 0.13 | 0.55 | 0.13 |
| 2020 | 0.32 | 0.02 | -0.27 | 0.02 | -0.27 | 0.02 | -0.27 |
| 2021 | 0.03 | 0.26 | -0.10 | 0.26 | -0.10 | 0.26 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: 9% of the gross P&L (15% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 2.22% against 2.55%).
- Against the market: long side 0.21% a year (Sharpe 0.04), short side 2.35% (Sharpe 0.47; positive = its names lagged the market); long share 8%. Raw: long 7.44%, short -4.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.24% | 0.42 | 0.09 |
| mid | 53% | 1.34% | 0.42 | 0.26 |
| high | -2% | -0.04% | -0.01 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.770% | 30.3% | 184 |
| WLL@2004-01-02 | WLL | -0.533% | -21.0% | 515 |
| PTCT@2013-06-20 | PTCT | 0.359% | 14.1% | 294 |
| VRX@2004-01-02 | BHC | 0.319% | 12.5% | 252 |
| HPQ@2004-01-02 | HPQ | 0.257% | 10.1% | 416 |
| LEAP@2005-06-29 | LEAP | -0.238% | -9.3% | 92 |
| PSTG@2015-10-07 | PSTG | 0.232% | 9.1% | 168 |
| EOLS@2018-02-08 | EOLS | -0.228% | -8.9% | 80 |
| KMRT@2004-01-02 | SHLD | -0.226% | -8.9% | 42 |
| KNXA@2005-06-24 | KNXA | 0.225% | 8.8% | 42 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.05080 | 119.6% | 6.0757% | 23.9% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.04651 | -61.6% | 2.8671% | 11.3% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.04083 | -48.7% | 1.9886% | 7.8% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03558 | 54.5% | -1.9375% | -7.6% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.03810 | -37.5% | -1.4305% | -5.6% |  |
| 2021-08-04 | EXPI@2018-05-21 | EXPI | 0.03688 | 36.0% | 1.3259% | 5.2% |  |
| 2020-03-19 | WEN@2004-01-02 | WEN | 0.03101 | 42.7% | 1.3244% | 5.2% |  |
| 2012-08-27 | KNXA@2005-06-24 | KNXA | 0.03025 | 41.4% | 1.2516% | 4.9% |  |
| 2015-10-23 | HZNP@2011-07-28 | HZNP | 0.04028 | 30.0% | 1.2095% | 4.8% |  |
| 2016-02-23 | WLL@2004-01-02 | WLL | 0.08118 | -14.7% | -1.1949% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.05 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **92,997**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
