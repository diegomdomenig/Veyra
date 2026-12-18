# r2_ow23_forced_vs_chosen_selling__mf_fcont

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, flow-weighted pressure (sum tau- x outflow, cut >= 50%).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 333% / 19% / 21% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 4.03 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.21 |
| residual Sharpe after momentum and reversal | 0.38 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.19 |
| rank IC x 100 | 0.38 | 0.23 |
| IC t-stat | 4.03 | 2.85 |
| P&L t-stat, gross, unsmoothed | 1.13 | 0.65 |
| Sharpe, gross, best-net half-life | 0.32 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.23 |
| best-net half-life | 5 | 60 |
| style R² | 0.06 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.38** | -0.02 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.37 | 0.38 | -0.02 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | -0.13 | 0.06 | -0.03 | 0.10 | -0.10 | -0.04 | -0.08 | 0.06 | 0.02 | 0.10 | 0.15 | 0.08 | -0.03 | 0.06 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.37 | -0.43% | 0.74% | 5.9% |
| 2 | -0.18 | 0.34 | -0.28% | 0.55% | 4.4% |
| 5 | -0.17 | 0.32 | -0.25% | 0.48% | 3.8% |
| 10 | -0.22 | 0.24 | -0.33% | 0.43% | 3.4% |
| 20 | -0.29 | 0.15 | -0.42% | 0.39% | 3.1% |
| 40 | -0.36 | 0.05 | -0.52% | 0.34% | 2.7% |
| 60 | -0.40 | -0.00 | -0.57% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.38 | 0.36 | 0.33 | 0.35 | 0.35 | 0.35 | 0.37 | 0.35 | 0.37 | 0.39 | 0.41 | 0.41 | 0.41 | 0.39 | 0.40 | 0.40 | 0.38 | 0.40 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | -0.00 | -0.63 | -0.00 | -0.63 | 0.10 | -0.39 |
| 2013 | -0.06 | -0.63 | -1.46 | -0.63 | -1.46 | -0.25 | -0.85 |
| 2014 | 0.48 | -0.26 | -1.14 | -0.26 | -1.14 | -0.78 | -1.43 |
| 2015 | 0.26 | 0.38 | -0.30 | 0.38 | -0.30 | 0.51 | 0.00 |
| 2016 | 0.32 | 1.56 | 0.82 | 1.56 | 0.82 | 1.31 | 0.78 |
| 2017 | 0.65 | 1.41 | 0.79 | 1.41 | 0.79 | 1.40 | 0.92 |
| 2018 | 0.43 | 1.00 | 0.40 | 1.00 | 0.40 | 0.60 | 0.14 |
| 2019 | 0.17 | 0.40 | -0.26 | 0.40 | -0.26 | 0.68 | 0.17 |
| 2020 | 0.90 | -0.70 | -1.27 | -0.70 | -1.27 | -0.47 | -0.90 |
| 2021 | 0.37 | 0.57 | 0.02 | 0.57 | 0.02 | 0.20 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: 333% of the gross P&L (19% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.52% against 0.56%).
- Against the market: long side 0.17% a year (Sharpe 0.10), short side 0.41% (Sharpe 0.47; positive = its names lagged the market); long share 30%. Raw: long 8.02%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.04% | -0.03 | 0.35 |
| mid | 106% | 0.60% | 0.53 | 0.35 |
| high | 1% | 0.00% | 0.01 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.075% | 13.3% | 1595 |
| ARCO@2011-04-14 | ARCO | -0.050% | -8.9% | 1466 |
| MED@2004-01-02 | MED | 0.048% | 8.6% | 2517 |
| BOOT@2014-10-30 | BOOT | 0.048% | 8.4% | 1471 |
| DXCM@2005-04-14 | DXCM | 0.046% | 8.1% | 2517 |
| ABX@2004-01-02 | GOLD | -0.045% | -8.1% | 2517 |
| HUGO@2004-01-02 | TRQ | -0.044% | -7.8% | 417 |
| FSLR@2006-11-17 | FSLR | -0.043% | -7.7% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.043% | 7.6% | 1742 |
| STMP@2004-01-02 |  | 0.043% | 7.6% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00335 | 193.5% | 0.6486% | 11.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00195 | 230.9% | 0.4499% | 8.0% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00549 | 53.6% | 0.2945% | 5.2% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00528 | 55.4% | 0.2923% | 5.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00244 | 112.2% | 0.2731% | 4.9% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00420 | 59.9% | 0.2515% | 4.5% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00328 | 71.6% | 0.2345% | 4.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00227 | 92.5% | 0.2100% | 3.7% |  |
| 2021-01-08 | AVII@2004-01-02 | SRPT | 0.00409 | -51.3% | -0.2099% | -3.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00142 | 145.0% | 0.2052% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.32 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **26,630**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
