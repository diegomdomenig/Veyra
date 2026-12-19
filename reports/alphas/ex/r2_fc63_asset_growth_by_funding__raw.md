# r2_fc63_asset_growth_by_funding__raw

The main on raw assets (no lease adjustment), NaN where the comparison straddles 2019-01-01 or the lease liability appears (ASC 842 guard); growers on raw assets; state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -534% / 13% / 76% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 4.66 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 4.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.25% / 0.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | -0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | -0.00 |
| residual Sharpe after momentum and reversal | 0.22 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.10 |
| rank IC x 100 | 0.36 | 0.40 |
| IC t-stat | 4.66 | 3.89 |
| P&L t-stat, gross, unsmoothed | 0.41 | -0.00 |
| Sharpe, gross, best-net half-life | 0.14 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.19 |
| best-net half-life | 0 | 60 |
| style R² | 0.30 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.22** | -0.01 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.14 | 0.22 | -0.01 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.17 | -0.39 | 0.06 | 0.03 | -0.21 | -0.06 | 0.09 | -0.10 | 0.20 | 0.08 | 0.08 | 0.43 | 0.11 | -0.12 | 0.30 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.14 | -0.40% | 0.48% | 3.8% |
| 2 | -0.22 | 0.06 | -0.47% | 0.38% | 3.1% |
| 5 | -0.27 | 0.01 | -0.57% | 0.36% | 2.8% |
| 10 | -0.28 | -0.01 | -0.59% | 0.34% | 2.7% |
| 20 | -0.32 | -0.06 | -0.67% | 0.31% | 2.5% |
| 40 | -0.29 | -0.04 | -0.61% | 0.30% | 2.4% |
| 60 | -0.23 | 0.02 | -0.49% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.34 | 0.34 | 0.33 | 0.33 | 0.33 | 0.31 | 0.31 | 0.30 | 0.29 | 0.30 | 0.30 | 0.29 | 0.30 | 0.29 | 0.29 | 0.29 | 0.28 | 0.28 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | -0.71 | -1.20 | -0.71 | -1.20 | -0.71 | -1.20 |
| 2013 | -0.01 | -0.86 | -1.27 | -0.86 | -1.27 | -0.86 | -1.27 |
| 2014 | 0.37 | -0.24 | -0.55 | -0.24 | -0.55 | -0.24 | -0.55 |
| 2015 | 0.47 | 1.25 | 0.92 | 1.25 | 0.92 | 1.25 | 0.92 |
| 2016 | 0.39 | 0.61 | 0.28 | 0.61 | 0.28 | 0.61 | 0.28 |
| 2017 | 0.44 | -0.58 | -0.96 | -0.58 | -0.96 | -0.58 | -0.96 |
| 2018 | 0.24 | 0.14 | -0.19 | 0.14 | -0.19 | 0.14 | -0.19 |
| 2019 | -0.42 | -2.33 | -2.68 | -2.33 | -2.68 | -2.33 | -2.68 |
| 2020 | 0.19 | -0.37 | -0.70 | -0.37 | -0.70 | -0.37 | -0.70 |
| 2021 | 1.10 | 2.07 | 1.83 | 2.07 | 1.83 | 2.07 | 1.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: -534% of the gross P&L (13% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.57% against 0.30%).
- Against the market: long side -0.25% a year (Sharpe -0.12), short side 0.54% (Sharpe 0.21; positive = its names lagged the market); long share -88%. Raw: long 8.02%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 260% | 0.78% | 0.74 | 0.27 |
| mid | -59% | -0.18% | -0.14 | 0.32 |
| high | -101% | -0.30% | -0.32 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.091% | -30.1% | 2047 |
| ADPT@2014-06-25 | ADPT | -0.087% | -28.7% | 420 |
| HXL@2004-01-02 | HXL | -0.085% | -28.2% | 1779 |
| ALGN@2004-01-02 | ALGN | 0.084% | 27.9% | 2119 |
| FLGT@2016-09-29 | FLGT | 0.080% | 26.6% | 417 |
| SAM@2004-01-02 | SAM | 0.074% | 24.7% | 1532 |
| CROX@2006-02-08 | CROX | 0.067% | 22.2% | 1121 |
| TTD@2016-09-21 | TTD | 0.064% | 21.1% | 787 |
| AMD@2004-01-02 | AMD | 0.063% | 20.8% | 948 |
| EPAM@2012-02-08 | EPAM | 0.060% | 20.0% | 1847 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-29 | HXL@2004-01-02 | HXL | -0.04851 | 11.7% | -0.5681% | -18.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00191 | 281.1% | -0.5357% | -17.8% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00922 | -55.8% | -0.5138% | -17.1% |  |
| 2020-04-28 | HXL@2004-01-02 | HXL | -0.05304 | 8.5% | -0.4499% | -14.9% |  |
| 2020-04-27 | PD@2019-04-11 | PD | -0.12233 | 3.3% | -0.3990% | -13.3% |  |
| 2020-04-27 | CSL@2004-01-02 | CSL | -0.07261 | 5.5% | -0.3978% | -13.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00131 | 295.4% | -0.3877% | -12.9% |  |
| 2019-05-13 | SUPN@2012-05-01 | SUPN | 0.04650 | -8.3% | -0.3870% | -12.9% |  |
| 2020-04-29 | INTC@2004-01-02 | INTC | 0.06992 | 5.2% | 0.3630% | 12.1% |  |
| 2020-04-29 | POL@2004-01-02 | POL | 0.03787 | 9.1% | 0.3458% | 11.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.45 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **88,104**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
