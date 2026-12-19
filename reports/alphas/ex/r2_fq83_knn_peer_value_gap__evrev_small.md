# r2_fq83_knn_peer_value_gap__evrev_small

__evrev outside the 1,000 largest names only (variant d's expected home).

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 12% / 7% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.26 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.99% |
| daily turnover | 4.2% |
| cost-model cost a year | 2.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.75% / 0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.61 |
| residual Sharpe after momentum and reversal | 0.91 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.54 |
| rank IC x 100 | -0.02 | -0.09 |
| IC t-stat | -0.26 | -0.90 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.77 |
| Sharpe, gross, best-net half-life | 0.51 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.34 |
| best-net half-life | 2 | 2 |
| style R² | 0.54 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.91** | -0.46 | 0.08 | 0.36 |
| unsmoothed (h0) | 0.58 | 0.91 | -0.46 | 0.08 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.11 | -0.30 | 0.03 | 0.00 | -0.05 | -0.59 | -0.05 | -0.41 | 0.00 | 0.28 | 0.44 | 0.42 | 0.43 | -0.26 | 0.54 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.58 | 0.86% | 0.91% | 7.2% |
| 2 | 0.28 | 0.51 | 0.99% | 0.53% | 4.2% |
| 5 | 0.28 | 0.48 | 0.97% | 0.43% | 3.4% |
| 10 | 0.26 | 0.44 | 0.88% | 0.38% | 3.0% |
| 20 | 0.24 | 0.41 | 0.80% | 0.34% | 2.7% |
| 40 | 0.20 | 0.37 | 0.68% | 0.32% | 2.5% |
| 60 | 0.16 | 0.32 | 0.52% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.03 | -0.04 | -0.04 | -0.02 | -0.03 | -0.04 | -0.05 | -0.08 | -0.09 | -0.12 | -0.10 | -0.11 | -0.10 | -0.09 | -0.11 | -0.10 | -0.10 | -0.10 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 1.85 | 1.35 | 1.85 | 1.35 | 1.72 | 1.39 |
| 2013 | 0.23 | 0.66 | 0.16 | 0.66 | 0.16 | 0.65 | 0.32 |
| 2014 | 0.14 | 1.40 | 1.00 | 1.40 | 1.00 | 1.51 | 1.23 |
| 2015 | -0.37 | -0.11 | -0.44 | -0.11 | -0.44 | -0.29 | -0.52 |
| 2016 | 0.45 | 1.77 | 1.44 | 1.77 | 1.44 | 1.68 | 1.45 |
| 2017 | -0.04 | 0.34 | -0.04 | 0.34 | -0.04 | 0.11 | -0.15 |
| 2018 | -0.27 | -0.06 | -0.44 | -0.06 | -0.44 | -0.11 | -0.37 |
| 2019 | -0.53 | -0.67 | -0.95 | -0.67 | -0.95 | -0.77 | -0.96 |
| 2020 | -0.53 | 0.06 | -0.21 | 0.06 | -0.21 | 0.04 | -0.14 |
| 2021 | 0.40 | 1.43 | 1.16 | 1.43 | 1.16 | 1.41 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 54% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.87% against 2.01%).
- Against the market: long side 1.97% a year (Sharpe 0.61), short side 0.04% (Sharpe 0.01; positive = its names lagged the market); long share 98%. Raw: long 9.86%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.21% | 0.11 | 0.63 |
| mid | 54% | 1.10% | 0.52 | 0.34 |
| high | 35% | 0.71% | 0.78 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.149% | -7.4% | 541 |
| NUVA@2004-05-13 | NUVA | 0.103% | 5.1% | 1580 |
| ZOLT@2004-01-02 |  | -0.100% | -5.0% | 543 |
| KLIC@2004-01-02 | KLIC | 0.097% | 4.8% | 2507 |
| WATT@2014-03-28 | WATT | 0.094% | 4.7% | 649 |
| ITMN@2004-01-02 | ITMN | 0.094% | 4.7% | 480 |
| SGMS@2004-01-02 | SGMS | -0.091% | -4.5% | 1975 |
| MGNX@2013-10-10 | MGNX | 0.087% | 4.3% | 1724 |
| KBH@2004-01-02 | KBH | 0.086% | 4.3% | 2274 |
| AAON@2004-01-02 | AAON | -0.085% | -4.2% | 2280 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01730 | 38.4% | -0.6649% | -3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00363 | 170.8% | 0.6194% | 3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00385 | 151.2% | -0.5817% | -2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00237 | 230.9% | 0.5481% | 2.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00345 | 130.0% | 0.4488% | 2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00334 | 130.4% | 0.4359% | 2.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00352 | 83.0% | 0.2922% | 1.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00423 | 68.6% | -0.2902% | -1.4% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | -0.00536 | 53.7% | -0.2880% | -1.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00324 | 87.7% | 0.2845% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.12 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **80,782**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
