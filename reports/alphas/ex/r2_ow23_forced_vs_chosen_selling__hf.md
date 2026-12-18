# r2_ow23_forced_vs_chosen_selling__hf

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); hedge-fund filers only (ADV, variant b).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.30** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.38 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.20 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 20% / 7% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 2.09 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.02 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -1.26% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.38% / -0.20% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.30 | -0.09 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | -0.31 | -0.09 |
| residual Sharpe after momentum and reversal | -0.38 | -0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.20 | -0.03 |
| rank IC x 100 | 0.15 | 0.09 |
| IC t-stat | 2.09 | 1.23 |
| P&L t-stat, gross, unsmoothed | -1.02 | -0.30 |
| Sharpe, gross, best-net half-life | -0.31 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.41 |
| best-net half-life | 20 | 20 |
| style R² | 0.12 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.30 | **-0.38** | 0.02 | 0.04 | 0.01 |
| unsmoothed (h0) | -0.31 | -0.37 | 0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | 0.01 | 0.07 | -0.10 | 0.22 | 0.07 | -0.09 | -0.02 | 0.02 | 0.01 | 0.06 | 0.07 | 0.17 | -0.00 | 0.12 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.31 | -1.63% | 0.79% | 6.3% |
| 2 | -0.77 | -0.33 | -1.48% | 0.60% | 4.8% |
| 5 | -0.71 | -0.30 | -1.36% | 0.53% | 4.2% |
| 10 | -0.69 | -0.30 | -1.30% | 0.49% | 3.9% |
| 20 | -0.68 | -0.31 | -1.26% | 0.44% | 3.5% |
| 40 | -0.68 | -0.34 | -1.26% | 0.38% | 3.1% |
| 60 | -0.68 | -0.35 | -1.26% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.16 | 0.17 | 0.15 | 0.16 | 0.15 | 0.16 | 0.18 | 0.20 | 0.22 | 0.21 | 0.22 | 0.24 | 0.23 | 0.20 | 0.19 | 0.20 | 0.21 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.22 | -0.23 | 0.19 | -0.42 | 0.19 | -0.25 |
| 2013 | 0.31 | 1.25 | 0.75 | 1.36 | 0.59 | 1.31 | 0.85 |
| 2014 | 0.17 | -1.45 | -1.87 | -1.04 | -1.62 | -1.49 | -1.87 |
| 2015 | 0.34 | 0.43 | 0.01 | 0.02 | -0.58 | 0.51 | 0.11 |
| 2016 | -0.20 | -0.65 | -1.01 | -0.30 | -0.79 | -0.67 | -1.01 |
| 2017 | 0.23 | -0.78 | -1.19 | -0.31 | -0.87 | -0.92 | -1.31 |
| 2018 | 0.22 | 0.35 | -0.06 | 0.21 | -0.36 | 0.15 | -0.25 |
| 2019 | 0.28 | -0.84 | -1.24 | -0.50 | -1.05 | -0.90 | -1.28 |
| 2020 | 0.13 | 0.40 | 0.11 | -0.22 | -0.63 | 0.51 | 0.23 |
| 2021 | -0.14 | -1.82 | -2.21 | -2.04 | -2.56 | -1.72 | -2.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.30

- Top 1% of name-days: -17% of the gross P&L (20% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.36% against -0.57%).
- Against the market: long side -0.32% a year (Sharpe -0.16), short side -0.25% (Sharpe -0.15; positive = its names lagged the market); long share 55%. Raw: long 7.54%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 173% | -0.98% | -0.67 | 0.32 |
| mid | -83% | 0.47% | 0.35 | 0.37 |
| high | 10% | -0.06% | -0.05 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.070% | 12.4% | 2285 |
| NVAX@2004-01-02 | NVAX | -0.064% | 11.4% | 985 |
| X@2004-01-02 | X | 0.063% | -11.2% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.057% | 10.1% | 2014 |
| TLRY@2018-07-19 | TLRY | -0.051% | 9.0% | 588 |
| ZGNX@2010-11-23 | ZGNX | 0.048% | -8.6% | 1574 |
| EXAS@2004-01-02 | EXAS | -0.048% | 8.4% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.048% | -8.4% | 1868 |
| CROX@2006-02-08 | CROX | 0.045% | -7.9% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.044% | -7.8% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00254 | 281.1% | -0.7139% | 12.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00318 | 99.8% | 0.3171% | -5.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00217 | 134.8% | -0.2928% | 5.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00285 | 96.0% | 0.2736% | -4.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00300 | 87.3% | -0.2617% | 4.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00270 | 95.1% | -0.2563% | 4.5% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00354 | 70.5% | -0.2495% | 4.4% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00337 | 72.9% | 0.2458% | -4.4% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00303 | 80.4% | -0.2437% | 4.3% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00328 | 72.7% | 0.2383% | -4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: -60% of the gross P&L (21% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.41% against -0.59%).
- Against the market: long side -0.38% a year (Sharpe -0.19), short side -0.23% (Sharpe -0.13; positive = its names lagged the market); long share 62%. Raw: long 7.48%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 145% | -0.86% | -0.61 | 0.31 |
| mid | -78% | 0.47% | 0.35 | 0.37 |
| high | 33% | -0.20% | -0.17 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.077% | 13.0% | 985 |
| OSTK@2004-01-02 | OSTK | 0.062% | -10.4% | 2181 |
| MWK@2019-06-12 | ATER | 0.061% | -10.2% | 169 |
| GME@2004-01-02 | GME | -0.061% | 10.2% | 2285 |
| TLRY@2018-07-19 | TLRY | -0.058% | 9.7% | 588 |
| RLGY@2012-10-11 | RLGY | 0.055% | -9.3% | 1722 |
| X@2004-01-02 | X | 0.055% | -9.2% | 2517 |
| PBF@2012-12-13 | PBF | -0.053% | 8.8% | 1974 |
| BLUE@2013-06-19 | BLUE | 0.050% | -8.4% | 1868 |
| BOLD@2016-07-20 |  | 0.049% | -8.3% | 484 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00241 | 281.1% | -0.6788% | 11.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00326 | 99.8% | 0.3252% | -5.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00292 | 106.0% | 0.3095% | -5.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00212 | 134.8% | -0.2854% | 4.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00290 | 96.0% | 0.2784% | -4.7% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00343 | 80.4% | -0.2757% | 4.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00295 | 92.5% | 0.2726% | -4.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00154 | 170.8% | 0.2634% | -4.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00291 | 87.3% | -0.2540% | 4.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00240 | 103.9% | 0.2492% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.20 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **23,494**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
