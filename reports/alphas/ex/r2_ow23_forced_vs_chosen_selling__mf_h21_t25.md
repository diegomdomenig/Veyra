# r2_ow23_forced_vs_chosen_selling__mf_h21_t25

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 21 sessions, forced at -25%.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 28% / -10% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 0.60% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.70 |
| residual Sharpe after momentum and reversal | 0.69 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.73 |
| rank IC x 100 | 0.12 | 0.10 |
| IC t-stat | 0.72 | 0.81 |
| P&L t-stat, gross, unsmoothed | 2.16 | 2.17 |
| Sharpe, gross, best-net half-life | 0.48 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.07 |
| best-net half-life | 10 | 20 |
| style R² | 0.03 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.69** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.69 | 0.69 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.10 | 0.00 | 0.03 | -0.04 | 0.02 | 0.01 | -0.10 | 0.03 | 0.09 | 0.05 | 0.07 | 0.05 | -0.04 | 0.03 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.69 | -1.28% | 2.39% | 19.0% |
| 2 | -0.43 | 0.53 | -0.83% | 1.63% | 12.9% |
| 5 | -0.16 | 0.68 | -0.30% | 1.33% | 10.6% |
| 10 | -0.15 | 0.48 | -0.24% | 0.80% | 6.3% |
| 20 | -0.17 | 0.37 | -0.26% | 0.57% | 4.5% |
| 40 | -0.25 | 0.23 | -0.36% | 0.44% | 3.5% |
| 60 | -0.27 | 0.18 | -0.39% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.14 | 0.10 | 0.02 | 0.02 | -0.12 | -0.08 | -0.05 | -0.09 | -0.14 | -0.09 | -0.18 | -0.18 | -0.05 | -0.10 | -0.01 | -0.08 | -0.17 | -0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.01 | -1.49 | 0.01 | -1.49 | -0.10 | -0.83 |
| 2013 | 0.21 | -0.66 | -2.31 | -0.66 | -2.31 | 0.80 | 0.01 |
| 2014 | -0.47 | 0.08 | -1.53 | 0.08 | -1.53 | 0.86 | 0.11 |
| 2015 | 0.72 | -0.20 | -1.69 | -0.20 | -1.69 | 0.23 | -0.59 |
| 2016 | 0.19 | 1.29 | -0.16 | 1.29 | -0.16 | 0.18 | -0.60 |
| 2017 | 1.07 | 1.76 | 0.25 | 1.76 | 0.25 | 1.10 | 0.44 |
| 2018 | 0.62 | 1.33 | -0.19 | 1.33 | -0.19 | 1.30 | 0.60 |
| 2019 | 0.08 | 1.12 | -0.52 | 1.12 | -0.52 | 0.98 | 0.37 |
| 2020 | -0.52 | -0.03 | -0.91 | -0.03 | -0.91 | -0.58 | -1.04 |
| 2021 | -0.81 | 2.06 | 0.90 | 2.06 | 0.90 | 0.66 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: -15% of the gross P&L (28% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.31% against 1.30%).
- Against the market: long side 0.31% a year (Sharpe 0.21), short side 1.00% (Sharpe 0.54; positive = its names lagged the market); long share 24%. Raw: long 6.61%, short -5.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | -0.43% | -0.33 | 0.22 |
| mid | 120% | 1.56% | 1.03 | 0.26 |
| high | 13% | 0.18% | 0.14 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 |  | -0.068% | -5.2% | 728 |
| CHGO@2004-01-02 | BJRI | -0.067% | -5.2% | 1954 |
| BBBY@2004-01-02 | BBBY | 0.063% | 4.9% | 1938 |
| LEN@2004-01-02 | LEN | -0.063% | -4.8% | 1954 |
| RUBI@2014-04-02 | MGNI | 0.062% | 4.8% | 745 |
| CLVS@2011-11-16 | CLVS | -0.058% | -4.4% | 1489 |
| OII@2004-01-02 | OII | 0.055% | 4.2% | 1609 |
| DECK@2004-01-02 | DECK | -0.053% | -4.1% | 1954 |
| UPWK@2018-10-03 | UPWK | 0.053% | 4.1% | 443 |
| CPA@2005-12-15 | CPA | -0.052% | -4.0% | 1954 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00434 | 171.6% | -0.7450% | -5.7% |  |
| 2012-04-18 | HLEX@2004-01-02 | CHSI | -0.01166 | 34.1% | -0.3980% | -3.1% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | 0.00853 | 43.6% | 0.3715% | 2.9% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.00609 | 52.9% | -0.3223% | -2.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00385 | 83.4% | -0.3214% | -2.5% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.00839 | -36.9% | 0.3096% | 2.4% |  |
| 2016-01-21 | UCO@2004-01-02 | AROC | -0.01788 | 17.2% | -0.3071% | -2.4% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00437 | -69.6% | -0.3041% | -2.3% |  |
| 2017-01-30 | OPB@2014-04-16 | OPB | -0.01196 | -25.1% | 0.3007% | 2.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00318 | 92.5% | 0.2937% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.07 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **27,708**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
