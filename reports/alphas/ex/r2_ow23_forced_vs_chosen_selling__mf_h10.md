# r2_ow23_forced_vs_chosen_selling__mf_h10

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 10 sessions.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 29% / -7% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.22 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.86 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.92 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.92 |
| residual Sharpe after momentum and reversal | 0.83 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.94 |
| rank IC x 100 | 0.04 | 0.01 |
| IC t-stat | 0.22 | 0.05 |
| P&L t-stat, gross, unsmoothed | 2.53 | 2.90 |
| Sharpe, gross, best-net half-life | 0.64 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.83** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.82 | 0.83 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | -0.08 | -0.01 | 0.02 | -0.02 | 0.03 | 0.07 | -0.07 | 0.04 | 0.05 | 0.04 | 0.03 | 0.06 | -0.05 | 0.03 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.82 | -1.52% | 2.81% | 22.3% |
| 2 | -0.42 | 0.72 | -0.75% | 1.85% | 14.7% |
| 5 | -0.38 | 0.58 | -0.67% | 1.51% | 12.0% |
| 10 | -0.35 | 0.53 | -0.60% | 1.27% | 10.1% |
| 20 | -0.00 | 0.60 | -0.00% | 0.62% | 4.9% |
| 40 | 0.10 | 0.62 | 0.14% | 0.47% | 3.7% |
| 60 | 0.15 | 0.64 | 0.21% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | -0.07 | -0.25 | -0.21 | -0.20 | -0.11 | -0.05 | 0.01 | 0.07 | 0.04 | -0.08 | 0.05 | 0.25 | 0.28 | 0.19 | 0.07 | -0.05 | -0.00 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.21 | -1.51 | 0.21 | -1.51 | 0.32 | -0.23 |
| 2013 | 0.38 | -0.35 | -2.46 | -0.35 | -2.46 | -0.27 | -0.81 |
| 2014 | -0.45 | -0.64 | -2.56 | -0.64 | -2.56 | 0.14 | -0.40 |
| 2015 | 0.94 | -0.30 | -2.25 | -0.30 | -2.25 | 0.63 | 0.08 |
| 2016 | 0.04 | 1.68 | 0.04 | 1.68 | 0.04 | -0.28 | -0.82 |
| 2017 | 1.04 | 2.05 | 0.25 | 2.05 | 0.25 | 1.64 | 1.05 |
| 2018 | 0.25 | 0.41 | -1.23 | 0.41 | -1.23 | 0.49 | -0.04 |
| 2019 | -0.77 | 0.41 | -1.37 | 0.41 | -1.37 | 1.48 | 1.00 |
| 2020 | -0.87 | 1.31 | 0.18 | 1.31 | 0.18 | -0.04 | -0.52 |
| 2021 | -0.27 | 2.50 | 0.78 | 2.50 | 0.78 | 1.74 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: -30% of the gross P&L (29% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.43% against 1.44%).
- Against the market: long side 0.60% a year (Sharpe 0.41), short side 0.84% (Sharpe 0.47; positive = its names lagged the market); long share 42%. Raw: long 8.02%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.25% | -0.22 | 0.17 |
| mid | 104% | 1.49% | 1.14 | 0.20 |
| high | 14% | 0.20% | 0.17 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 |  | -0.090% | -6.3% | 568 |
| UPWK@2018-10-03 | UPWK | 0.074% | 5.1% | 351 |
| MWK@2019-06-12 | ATER | 0.055% | 3.8% | 118 |
| MCHP@2004-01-02 | MCHP | -0.054% | -3.7% | 1518 |
| CHGO@2004-01-02 | BJRI | -0.049% | -3.4% | 1518 |
| P@2011-06-15 |  | 0.048% | 3.3% | 985 |
| CYH@2004-01-02 | CYH | 0.048% | 3.3% | 1037 |
| SYNA@2004-01-02 | SYNA | -0.047% | -3.2% | 1518 |
| HLEX@2004-01-02 |  | -0.046% | -3.2% | 81 |
| AR@2013-10-10 | AR | -0.045% | -3.1% | 909 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00550 | 171.6% | -0.9430% | -6.6% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | 0.01127 | 43.6% | 0.4910% | 3.4% |  |
| 2012-04-18 | HLEX@2004-01-02 | CHSI | -0.01166 | 34.1% | -0.3980% | -2.8% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | -0.00608 | -55.8% | 0.3391% | 2.4% |  |
| 2017-01-30 | OPB@2014-04-16 | OPB | -0.01332 | -25.1% | 0.3348% | 2.3% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.00629 | 52.9% | -0.3330% | -2.3% |  |
| 2021-12-17 | NVTA@2015-02-12 | NVTA | -0.01717 | 18.5% | -0.3176% | -2.2% |  |
| 2020-11-10 | GEB@2004-01-02 | INO | -0.00886 | 35.4% | -0.3136% | -2.2% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00523 | -59.5% | 0.3112% | 2.2% |  |
| 2016-01-21 | UCO@2004-01-02 | AROC | -0.01788 | 17.2% | -0.3071% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.06 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **27,330**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
