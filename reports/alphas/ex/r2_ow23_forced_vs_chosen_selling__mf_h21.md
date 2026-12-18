# r2_ow23_forced_vs_chosen_selling__mf_h21

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 21 sessions.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 28% / -3% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.88 |
| residual Sharpe after momentum and reversal | 0.79 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.88 |
| rank IC x 100 | -0.03 | -0.03 |
| IC t-stat | -0.22 | -0.21 |
| P&L t-stat, gross, unsmoothed | 2.38 | 2.69 |
| Sharpe, gross, best-net half-life | 0.55 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.79** | 0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.77 | 0.79 | 0.02 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | -0.09 | -0.02 | 0.03 | -0.02 | 0.04 | 0.07 | -0.07 | 0.05 | 0.05 | 0.03 | 0.04 | 0.05 | -0.04 | 0.03 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.77 | -1.23% | 2.49% | 19.7% |
| 2 | -0.45 | 0.53 | -0.87% | 1.67% | 13.3% |
| 5 | -0.30 | 0.55 | -0.57% | 1.36% | 10.8% |
| 10 | -0.09 | 0.54 | -0.16% | 0.82% | 6.5% |
| 20 | -0.01 | 0.54 | -0.01% | 0.58% | 4.6% |
| 40 | 0.05 | 0.54 | 0.08% | 0.45% | 3.6% |
| 60 | 0.10 | 0.55 | 0.14% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.01 | -0.01 | -0.04 | -0.01 | -0.06 | 0.00 | -0.01 | -0.08 | -0.02 | -0.04 | -0.12 | -0.12 | -0.06 | -0.10 | 0.01 | -0.01 | -0.08 | -0.07 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.04 | -1.49 | 0.04 | -1.49 | -0.11 | -0.65 |
| 2013 | 0.13 | -0.75 | -2.53 | -0.75 | -2.53 | 0.20 | -0.31 |
| 2014 | -0.43 | -0.27 | -1.93 | -0.27 | -1.93 | 0.49 | -0.03 |
| 2015 | 0.61 | 0.20 | -1.40 | 0.20 | -1.40 | 0.87 | 0.34 |
| 2016 | -0.02 | 1.66 | 0.14 | 1.66 | 0.14 | -0.48 | -1.00 |
| 2017 | 0.60 | 1.69 | 0.01 | 1.69 | 0.01 | 1.71 | 1.17 |
| 2018 | 0.12 | 1.59 | 0.07 | 1.59 | 0.07 | 0.20 | -0.30 |
| 2019 | -0.24 | 0.73 | -0.88 | 0.73 | -0.88 | 0.99 | 0.53 |
| 2020 | -0.58 | 0.41 | -0.51 | 0.41 | -0.51 | -0.19 | -0.63 |
| 2021 | -0.61 | 1.89 | 0.71 | 1.89 | 0.71 | 1.52 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 39% of the gross P&L (28% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.40% against 1.45%).
- Against the market: long side 0.54% a year (Sharpe 0.36), short side 0.91% (Sharpe 0.51; positive = its names lagged the market); long share 37%. Raw: long 6.65%, short -5.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.40% | -0.32 | 0.23 |
| mid | 122% | 1.77% | 1.18 | 0.26 |
| high | 6% | 0.09% | 0.07 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 |  | -0.068% | -4.7% | 734 |
| CHGO@2004-01-02 | BJRI | -0.067% | -4.6% | 1970 |
| LEN@2004-01-02 | LEN | -0.066% | -4.5% | 1970 |
| UPWK@2018-10-03 | UPWK | 0.061% | 4.2% | 449 |
| CLVS@2011-11-16 | CLVS | -0.060% | -4.1% | 1504 |
| BBBY@2004-01-02 | BBBY | 0.056% | 3.9% | 1954 |
| CPA@2005-12-15 | CPA | -0.053% | -3.7% | 1970 |
| OII@2004-01-02 | OII | 0.051% | 3.5% | 1619 |
| CROX@2006-02-08 | CROX | 0.051% | 3.5% | 1970 |
| BOOT@2014-10-30 | BOOT | 0.051% | 3.5% | 1146 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00432 | 171.6% | -0.7414% | -5.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00361 | 145.0% | 0.5239% | 3.6% |  |
| 2012-04-18 | HLEX@2004-01-02 | CHSI | -0.01166 | 34.1% | -0.3980% | -2.7% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | 0.00853 | 43.6% | 0.3715% | 2.6% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00397 | 83.4% | -0.3308% | -2.3% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.00609 | 52.9% | -0.3223% | -2.2% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.00839 | -36.9% | 0.3096% | 2.1% |  |
| 2016-01-21 | UCO@2004-01-02 | AROC | -0.01788 | 17.2% | -0.3071% | -2.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00326 | 92.5% | 0.3013% | 2.1% |  |
| 2017-01-30 | OPB@2014-04-16 | OPB | -0.01147 | -25.1% | 0.2882% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.06 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **26,490**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
