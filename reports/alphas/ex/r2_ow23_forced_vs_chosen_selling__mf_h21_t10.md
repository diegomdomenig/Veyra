# r2_ow23_forced_vs_chosen_selling__mf_h21_t10

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 21 sessions, forced at -10%.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 27% / -8% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.71 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.28% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.84 |
| residual Sharpe after momentum and reversal | 0.68 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.85 |
| rank IC x 100 | -0.11 | -0.01 |
| IC t-stat | -0.71 | -0.09 |
| P&L t-stat, gross, unsmoothed | 1.90 | 2.49 |
| Sharpe, gross, best-net half-life | 0.55 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.68** | -0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.65 | 0.68 | -0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.13 | -0.02 | 0.04 | -0.02 | -0.03 | 0.04 | -0.14 | 0.05 | 0.11 | 0.10 | 0.14 | 0.11 | -0.11 | 0.06 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.65 | -1.59% | 2.56% | 20.3% |
| 2 | -0.63 | 0.40 | -1.18% | 1.70% | 13.5% |
| 5 | -0.48 | 0.42 | -0.86% | 1.38% | 11.0% |
| 10 | -0.13 | 0.51 | -0.21% | 0.80% | 6.3% |
| 20 | -0.00 | 0.55 | -0.01% | 0.59% | 4.7% |
| 40 | 0.04 | 0.54 | 0.06% | 0.45% | 3.6% |
| 60 | 0.09 | 0.55 | 0.12% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.13 | -0.10 | -0.10 | 0.03 | -0.03 | -0.02 | -0.02 | -0.13 | -0.11 | -0.09 | -0.14 | -0.15 | -0.09 | -0.09 | -0.05 | -0.01 | -0.13 | -0.13 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.01 | -1.62 | -0.01 | -1.62 | 0.20 | -0.37 |
| 2013 | 0.22 | -0.06 | -1.93 | -0.06 | -1.93 | 0.59 | 0.07 |
| 2014 | -0.40 | -0.20 | -1.93 | -0.20 | -1.93 | 0.61 | 0.08 |
| 2015 | 0.56 | -0.35 | -2.11 | -0.35 | -2.11 | 0.75 | 0.18 |
| 2016 | -1.06 | 2.05 | 0.40 | 2.05 | 0.40 | 0.33 | -0.22 |
| 2017 | 0.85 | 1.53 | -0.14 | 1.53 | -0.14 | 1.12 | 0.57 |
| 2018 | 0.01 | 1.27 | -0.33 | 1.27 | -0.33 | -0.17 | -0.68 |
| 2019 | -0.26 | -0.66 | -2.34 | -0.66 | -2.34 | 0.68 | 0.25 |
| 2020 | -0.51 | 0.41 | -0.70 | 0.41 | -0.70 | -0.34 | -0.77 |
| 2021 | -0.56 | 2.00 | 0.76 | 2.00 | 0.76 | 1.55 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: 36% of the gross P&L (27% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.15% against 1.17%).
- Against the market: long side 0.82% a year (Sharpe 0.53), short side 0.36% (Sharpe 0.21; positive = its names lagged the market); long share 69%. Raw: long 6.62%, short -5.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -40% | -0.47% | -0.39 | 0.24 |
| mid | 123% | 1.45% | 1.00 | 0.27 |
| high | 17% | 0.20% | 0.18 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | 0.072% | 6.1% | 1164 |
| AIMT@2015-08-06 |  | -0.064% | -5.5% | 741 |
| CHGO@2004-01-02 | BJRI | -0.062% | -5.3% | 2003 |
| UPWK@2018-10-03 | UPWK | 0.060% | 5.1% | 452 |
| LEN@2004-01-02 | LEN | -0.059% | -5.1% | 2003 |
| RUBI@2014-04-02 | MGNI | 0.056% | 4.7% | 772 |
| CPA@2005-12-15 | CPA | -0.053% | -4.5% | 2003 |
| NCLH@2013-01-18 | NCLH | -0.052% | -4.4% | 1624 |
| BBBY@2004-01-02 | BBBY | 0.052% | 4.4% | 1987 |
| HLEX@2004-01-02 |  | -0.046% | -4.0% | 103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00400 | 171.6% | -0.6869% | -5.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00339 | 145.0% | 0.4915% | 4.2% |  |
| 2012-04-18 | HLEX@2004-01-02 | CHSI | -0.01166 | 34.1% | -0.3980% | -3.4% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | 0.00853 | 43.6% | 0.3715% | 3.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00397 | 83.4% | -0.3307% | -2.8% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.00839 | -36.9% | 0.3096% | 2.6% |  |
| 2016-08-01 | FLTX@2012-10-05 | FLTX | 0.00790 | 38.7% | 0.3058% | 2.6% |  |
| 2017-01-30 | OPB@2014-04-16 | OPB | -0.01147 | -25.1% | 0.2882% | 2.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00306 | 92.5% | 0.2834% | 2.4% |  |
| 2021-12-17 | NVTA@2015-02-12 | NVTA | -0.01526 | 18.5% | -0.2823% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.11 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **27,652**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
