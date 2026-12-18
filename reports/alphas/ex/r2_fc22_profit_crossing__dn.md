# r2_fc22_profit_crossing__dn

Down-crossings only: Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 120 sessions; up-events and other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -209% / 27% / 11% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.57 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0085 / -2.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.87 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 4.9% |
| cost-model cost a year | 2.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.38% / 1.70% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.55 |
| residual Sharpe after momentum and reversal | 0.47 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.48 |
| rank IC x 100 | -0.08 | 0.25 |
| IC t-stat | -0.57 | 2.01 |
| P&L t-stat, gross, unsmoothed | 1.87 | 1.81 |
| Sharpe, gross, best-net half-life | 0.58 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.25 |
| best-net half-life | 0 | 0 |
| style R² | 0.33 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.47** | 0.27 | -0.01 | 0.28 |
| unsmoothed (h0) | 0.58 | 0.47 | 0.27 | -0.01 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.14 | 0.18 | 0.02 | -0.03 | 0.01 | 0.48 | 0.03 | 0.26 | 0.07 | -0.27 | -0.32 | -0.30 | -0.23 | 0.26 | 0.33 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.58 | 0.46% | 0.61% | 4.9% |
| 2 | 0.11 | 0.42 | 0.25% | 0.47% | 3.7% |
| 5 | 0.04 | 0.33 | 0.10% | 0.41% | 3.3% |
| 10 | -0.01 | 0.26 | -0.02% | 0.38% | 3.0% |
| 20 | -0.06 | 0.21 | -0.13% | 0.35% | 2.7% |
| 40 | -0.12 | 0.15 | -0.26% | 0.31% | 2.5% |
| 60 | -0.15 | 0.12 | -0.30% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.07 | -0.08 | -0.07 | -0.08 | -0.06 | -0.07 | -0.05 | -0.06 | -0.08 | -0.07 | -0.06 | -0.07 | -0.08 | -0.06 | -0.06 | -0.05 | -0.05 | -0.05 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 1.52 | 1.05 | 1.52 | 1.05 | 1.52 | 1.05 |
| 2013 | -0.15 | 0.72 | 0.22 | 0.72 | 0.22 | 0.72 | 0.22 |
| 2014 | -0.39 | 0.69 | 0.21 | 0.69 | 0.21 | 0.69 | 0.21 |
| 2015 | -0.81 | -0.41 | -0.79 | -0.41 | -0.79 | -0.41 | -0.79 |
| 2016 | 0.16 | -0.63 | -1.00 | -0.63 | -1.00 | -0.63 | -1.00 |
| 2017 | 0.25 | 1.80 | 1.42 | 1.80 | 1.42 | 1.80 | 1.42 |
| 2018 | 0.55 | 0.01 | -0.39 | 0.01 | -0.39 | 0.01 | -0.39 |
| 2019 | -0.14 | 1.64 | 1.25 | 1.64 | 1.25 | 1.64 | 1.25 |
| 2020 | -0.17 | 0.60 | 0.35 | 0.60 | 0.35 | 0.60 | 0.35 |
| 2021 | 0.17 | 0.38 | -0.09 | 0.38 | -0.09 | 0.38 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: -209% of the gross P&L (27% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.10% against 1.33%).
- Against the market: long side -0.38% a year (Sharpe -0.27), short side 1.70% (Sharpe 0.59; positive = its names lagged the market); long share -29%. Raw: long 7.39%, short -6.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.64% | 0.49 | 0.35 |
| mid | 30% | 0.40% | 0.32 | 0.32 |
| high | 22% | 0.29% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | 0.123% | 9.2% | 2513 |
| MSTR@2004-01-02 | MSTR | -0.120% | -9.1% | 2513 |
| EXXI@2007-08-01 | EXXI | 0.076% | 5.7% | 733 |
| NVCR@2015-10-02 | NVCR | 0.074% | 5.6% | 1109 |
| IPOA@2017-09-29 | SPCE | -0.065% | -4.9% | 541 |
| MMSI@2004-01-02 | MMSI | -0.063% | -4.8% | 2513 |
| ADPT@2014-06-25 | ADPT | 0.063% | 4.7% | 442 |
| AM@2014-11-05 | AM | 0.063% | 4.7% | 585 |
| UNT@2004-01-02 | UNT | 0.062% | 4.7% | 1929 |
| KNDI@2008-03-18 | KNDI | -0.062% | -4.7% | 1007 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01034 | -44.4% | 0.4586% | 3.5% |  |
| 2021-07-20 | SWI@2018-10-19 | SWI | -0.01115 | -39.7% | 0.4430% | 3.3% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.00771 | -52.4% | 0.4037% | 3.0% |  |
| 2021-02-08 | MSTR@2004-01-02 | MSTR | -0.01359 | 29.2% | -0.3962% | -3.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00311 | 114.4% | -0.3558% | -2.7% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.00920 | 37.5% | -0.3454% | -2.6% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00565 | -57.4% | 0.3241% | 2.4% |  |
| 2021-02-09 | MSTR@2004-01-02 | MSTR | -0.01358 | 22.3% | -0.3026% | -2.3% |  |
| 2021-02-10 | MSTR@2004-01-02 | MSTR | -0.01289 | -23.4% | 0.3021% | 2.3% |  |
| 2018-11-15 | PCG@2004-01-02 | PCG | -0.00925 | -30.7% | 0.2837% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.00 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **67,909**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
