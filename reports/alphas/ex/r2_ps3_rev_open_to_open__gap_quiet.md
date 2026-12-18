# r2_ps3_rev_open_to_open__gap_quiet

Minus z_on(t) where 09:30-15:30 dollar volume of t is below the median of its own norm: a gap without volume is pressure.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -190% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 3.13 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.88 |
| Sharpe, net, traded one session later | -1.15 |
| Sharpe, net of the cost model ($100M) | -2.08 |
| annual return, net of 5 bps | -2.51% |
| daily turnover | 10.6% |
| cost-model cost a year | 3.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.57% / -0.36% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | -0.01 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.17 | -0.09 |
| residual Sharpe after momentum and reversal | 0.16 | -0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.04 |
| rank IC x 100 | 0.23 | 0.23 |
| IC t-stat | 3.13 | 2.03 |
| P&L t-stat, gross, unsmoothed | 0.56 | -0.32 |
| Sharpe, gross, best-net half-life | -0.43 | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.16 | -0.84 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.17 | **0.16** | -0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.17 | 0.16 | -0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.16 | -0.07 | -0.06 | 0.05 | -0.02 | -0.58 | -0.16 | -0.35 | -0.17 | 0.28 | 0.32 | 0.22 | 0.23 | -0.27 | 0.45 | -1.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.88 | 0.17 | -19.38% | 19.51% | 154.8% |
| 2 | -5.24 | -0.11 | -9.39% | 8.94% | 71.0% |
| 5 | -3.54 | -0.27 | -6.17% | 5.44% | 43.2% |
| 10 | -2.55 | -0.37 | -4.58% | 3.67% | 29.1% |
| 20 | -1.82 | -0.42 | -3.52% | 2.45% | 19.5% |
| 40 | -1.35 | -0.44 | -2.82% | 1.66% | 13.1% |
| 60 | -1.16 | -0.43 | -2.51% | 1.33% | 10.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.02 | -0.04 | 0.06 | -0.08 | -0.08 | -0.05 | -0.01 | -0.10 | -0.04 | -0.09 | -0.11 | 0.07 | -0.02 | -0.21 | -0.03 | -0.18 | 0.06 | -0.10 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.32 | -14.84 | -0.32 | -14.84 | 0.13 | -1.35 |
| 2013 | 0.10 | -0.34 | -15.96 | -0.34 | -15.96 | -1.37 | -2.75 |
| 2014 | 0.53 | 1.02 | -12.36 | 1.02 | -12.36 | -0.21 | -1.42 |
| 2015 | 0.55 | 0.97 | -8.92 | 0.97 | -8.92 | -1.15 | -1.77 |
| 2016 | 0.26 | 0.77 | -8.19 | 0.77 | -8.19 | 1.12 | 0.41 |
| 2017 | 0.53 | 1.57 | -11.16 | 1.57 | -11.16 | 0.38 | -0.86 |
| 2018 | -0.09 | -0.13 | -12.05 | -0.13 | -12.05 | 1.85 | 0.50 |
| 2019 | 0.16 | -0.13 | -11.71 | -0.13 | -11.71 | 0.66 | -0.47 |
| 2020 | 0.13 | -0.76 | -5.56 | -0.76 | -5.56 | -1.75 | -2.14 |
| 2021 | 0.08 | 0.23 | -6.77 | 0.23 | -6.77 | -1.29 | -1.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.17

- Top 1% of name-days: -190% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.50% against 0.38%).
- Against the market: long side -0.07% a year (Sharpe -0.04), short side 0.44% (Sharpe 0.28; positive = its names lagged the market); long share -18%. Raw: long 7.82%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.08% | -0.06 | 0.33 |
| mid | 35% | 0.13% | 0.11 | 0.33 |
| high | 85% | 0.32% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | -0.065% | -17.2% | 976 |
| ACAD@2004-05-27 | ACAD | -0.043% | -11.4% | 1167 |
| ICPT@2012-10-11 | ICPT | 0.043% | 11.4% | 1132 |
| APPY@2007-08-28 | RIOT | 0.043% | 11.3% | 233 |
| GES@2004-01-02 | GES | 0.038% | 10.0% | 1334 |
| LE@2014-04-07 | LE | 0.037% | 9.9% | 881 |
| BE@2018-07-25 | BE | -0.037% | -9.7% | 246 |
| PUMP@2017-03-17 | PUMP | -0.036% | -9.6% | 285 |
| KRA@2009-12-17 | KRA | 0.036% | 9.5% | 1270 |
| VRTS@2009-01-02 | VRTS | -0.036% | -9.4% | 1071 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00318 | 124.5% | 0.3962% | 10.5% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.00521 | 59.8% | -0.3113% | -8.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00283 | -92.8% | -0.2624% | -6.9% | yes |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.00502 | -51.9% | -0.2605% | -6.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00216 | 119.6% | 0.2586% | 6.8% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00448 | -57.4% | -0.2570% | -6.8% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00463 | -55.0% | 0.2548% | 6.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00238 | 106.0% | -0.2525% | -6.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00163 | 146.0% | -0.2377% | -6.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00228 | 103.9% | -0.2374% | -6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.16 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **6,778**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
