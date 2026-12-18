# r2_ow23_forced_vs_chosen_selling__mf_h5

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 5 sessions.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -77% / 31% / -0% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.49 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.28% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.83 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.80 | 0.77 |
| residual Sharpe after momentum and reversal | 0.81 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.84 |
| rank IC x 100 | 0.29 | 0.24 |
| IC t-stat | 1.29 | 1.64 |
| P&L t-stat, gross, unsmoothed | 2.62 | 2.50 |
| Sharpe, gross, best-net half-life | 0.68 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.32 |
| best-net half-life | 60 | 40 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.81** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.80 | 0.81 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.05 | -0.01 | 0.01 | 0.01 | 0.02 | 0.04 | -0.08 | 0.03 | 0.05 | 0.04 | 0.02 | 0.06 | -0.05 | 0.02 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.49 | 0.80 | -2.50% | 3.68% | 29.2% |
| 2 | -0.85 | 0.66 | -1.34% | 2.24% | 17.8% |
| 5 | -0.57 | 0.63 | -0.90% | 1.73% | 13.8% |
| 10 | -0.54 | 0.50 | -0.88% | 1.49% | 11.8% |
| 20 | 0.01 | 0.68 | 0.01% | 0.67% | 5.3% |
| 40 | 0.14 | 0.71 | 0.18% | 0.49% | 3.9% |
| 60 | 0.16 | 0.68 | 0.21% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.11 | 0.13 | -0.06 | 0.00 | -0.29 | -0.09 | -0.11 | -0.08 | 0.20 | 0.17 | -0.11 | 0.04 | 0.22 | 0.29 | 0.17 | 0.25 | 0.27 | 0.30 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.71 | -1.48 | 0.71 | -1.48 | 0.82 | 0.20 |
| 2013 | 0.60 | -0.05 | -2.77 | -0.05 | -2.77 | -0.60 | -1.19 |
| 2014 | 0.24 | -0.01 | -3.01 | -0.01 | -3.01 | 0.16 | -0.42 |
| 2015 | 1.48 | 0.65 | -1.59 | 0.65 | -1.59 | 0.54 | -0.03 |
| 2016 | 0.42 | 1.37 | -0.43 | 1.37 | -0.43 | -0.13 | -0.68 |
| 2017 | 1.14 | 1.08 | -1.14 | 1.08 | -1.14 | 1.68 | 1.07 |
| 2018 | 0.04 | -0.05 | -2.24 | -0.05 | -2.24 | 0.84 | 0.26 |
| 2019 | -0.00 | 0.62 | -1.96 | 0.62 | -1.96 | 1.34 | 0.80 |
| 2020 | -0.47 | 2.57 | 0.47 | 2.57 | 0.47 | 0.21 | -0.32 |
| 2021 | -0.72 | 0.53 | -1.77 | 0.53 | -1.77 | 1.57 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: -77% of the gross P&L (31% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.24% against 1.31%).
- Against the market: long side 0.58% a year (Sharpe 0.44), short side 0.74% (Sharpe 0.42; positive = its names lagged the market); long share 44%. Raw: long 5.98%, short -4.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.49% | -0.44 | 0.13 |
| mid | 91% | 1.19% | 1.01 | 0.16 |
| high | 46% | 0.61% | 0.55 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.064% | 4.9% | 959 |
| CLVS@2011-11-16 | CLVS | -0.061% | -4.7% | 924 |
| DALw@2007-04-26 | DAL | -0.055% | -4.2% | 1234 |
| UTHR@2004-01-02 | UTHR | 0.052% | 4.0% | 1234 |
| HLEX@2004-01-02 |  | -0.049% | -3.7% | 69 |
| DLLR@2005-01-28 | DLLR | 0.048% | 3.7% | 292 |
| ABFS@2004-01-02 | ARCB | -0.045% | -3.5% | 1234 |
| CRS@2004-01-02 | CRS | -0.044% | -3.4% | 1234 |
| COHR@2004-01-02 | COHR | 0.044% | 3.3% | 1234 |
| VPRT@2005-09-30 | CMPR | 0.041% | 3.1% | 1234 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-08-23 | DLLR@2005-01-28 | DLLR | -0.01645 | -28.9% | 0.4749% | 3.6% |  |
| 2016-06-02 | CONN@2004-01-02 | CONN | -0.01558 | -26.3% | 0.4098% | 3.1% |  |
| 2012-04-18 | HLEX@2004-01-02 | CHSI | -0.01166 | 34.1% | -0.3980% | -3.0% |  |
| 2017-04-27 | SNCR@2006-06-15 | SNCR | -0.00766 | -46.0% | 0.3526% | 2.7% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.00734 | -48.0% | 0.3526% | 2.7% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | -0.00626 | -55.8% | 0.3488% | 2.7% |  |
| 2017-01-30 | OPB@2014-04-16 | OPB | -0.01358 | -25.1% | 0.3413% | 2.6% |  |
| 2019-11-25 | MDCO@2004-01-02 | MDCO | -0.01516 | 22.2% | -0.3373% | -2.6% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.00631 | 52.9% | -0.3337% | -2.6% |  |
| 2021-12-17 | NVTA@2015-02-12 | NVTA | -0.01717 | 18.5% | -0.3176% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.15 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **27,372**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
