# r2_ow23_forced_vs_chosen_selling__mf_h21_early

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 21 sessions, reports known within 35 days.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.02** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 30% / -5% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.41 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / -0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 58% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 1.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.02 | 1.12 |
| residual Sharpe after momentum and reversal | 1.02 | 1.15 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 1.08 |
| rank IC x 100 | -0.09 | 0.10 |
| IC t-stat | -0.41 | 0.66 |
| P&L t-stat, gross, unsmoothed | 3.19 | 3.45 |
| Sharpe, gross, best-net half-life | 0.58 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.41 |
| best-net half-life | 60 | 20 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.02 | **1.02** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.02 | 1.02 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.03 | 0.03 | -0.02 | -0.07 | 0.09 | -0.01 | -0.04 | 0.02 | -0.02 | 0.06 | -0.03 | 0.11 | 0.01 | 0.04 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 1.02 | -0.21% | 1.78% | 14.1% |
| 2 | -0.02 | 0.82 | -0.04% | 1.30% | 10.3% |
| 5 | -0.06 | 0.68 | -0.11% | 1.12% | 8.9% |
| 10 | 0.10 | 0.79 | 0.18% | 1.06% | 8.4% |
| 20 | 0.12 | 0.57 | 0.20% | 0.50% | 4.0% |
| 40 | 0.17 | 0.59 | 0.25% | 0.40% | 3.2% |
| 60 | 0.17 | 0.58 | 0.25% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.07 | -0.12 | -0.25 | -0.12 | -0.22 | -0.07 | -0.14 | -0.18 | -0.15 | -0.10 | -0.23 | -0.15 | -0.03 | -0.07 | 0.05 | -0.07 | -0.05 | -0.15 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -0.55 | -1.79 | -0.55 | -1.79 | 0.87 | 0.42 |
| 2013 | 0.52 | 0.04 | -1.35 | 0.04 | -1.35 | 0.10 | -0.43 |
| 2014 | -0.01 | 0.98 | -0.29 | 0.98 | -0.29 | 0.67 | 0.27 |
| 2015 | 0.60 | 0.28 | -0.95 | 0.28 | -0.95 | 0.05 | -0.38 |
| 2016 | -0.18 | 0.95 | 0.03 | 0.95 | 0.03 | -0.71 | -1.17 |
| 2017 | -0.23 | 1.41 | 0.14 | 1.41 | 0.14 | 0.08 | -0.41 |
| 2018 | 1.13 | 0.12 | -1.15 | 0.12 | -1.15 | -0.12 | -0.59 |
| 2019 | -0.42 | 2.39 | 1.15 | 2.39 | 1.15 | 1.95 | 1.50 |
| 2020 | -1.23 | 1.81 | 0.94 | 1.81 | 0.94 | 0.86 | 0.51 |
| 2021 | -1.03 | 2.07 | 0.93 | 2.07 | 0.93 | 1.46 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.02

- Top 1% of name-days: 1% of the gross P&L (30% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.58% against 1.71%).
- Against the market: long side 0.88% a year (Sharpe 0.63), short side 0.84% (Sharpe 0.48; positive = its names lagged the market); long share 51%. Raw: long 7.38%, short -5.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.08% | 0.08 | 0.16 |
| mid | 65% | 1.12% | 0.93 | 0.19 |
| high | 30% | 0.51% | 0.44 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTI@2004-01-02 | FTI | 0.065% | 3.8% | 1463 |
| EHTH@2006-10-13 | EHTH | 0.056% | 3.3% | 1061 |
| TRGP@2010-12-07 | TRGP | -0.056% | -3.3% | 1463 |
| PLAY@2014-10-10 | PLAY | -0.056% | -3.2% | 913 |
| UPWK@2018-10-03 | UPWK | 0.054% | 3.1% | 335 |
| LINTA@2006-05-10 | QRTEA | -0.050% | -2.9% | 1449 |
| TWP@2004-01-02 | TREX | -0.049% | -2.8% | 1463 |
| SAVE@2011-05-26 | SAVE | -0.049% | -2.8% | 1397 |
| UCO@2004-01-02 | AROC | 0.047% | 2.8% | 1166 |
| HLEX@2004-01-02 |  | -0.047% | -2.8% | 84 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-18 | HLEX@2004-01-02 | CHSI | -0.01166 | 34.1% | -0.3980% | -2.3% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | 0.00853 | 43.6% | 0.3715% | 2.2% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.00609 | 52.9% | -0.3223% | -1.9% |  |
| 2016-01-21 | UCO@2004-01-02 | AROC | -0.01788 | 17.2% | -0.3071% | -1.8% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | -0.00550 | -55.8% | 0.3067% | 1.8% |  |
| 2018-03-02 | PBYI@2012-10-19 | PBYI | -0.02025 | 15.1% | -0.3049% | -1.8% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.00824 | -36.9% | 0.3039% | 1.8% |  |
| 2017-01-30 | OPB@2014-04-16 | OPB | -0.01147 | -25.1% | 0.2882% | 1.7% |  |
| 2020-11-10 | GEB@2004-01-02 | INO | -0.00812 | 35.4% | -0.2877% | -1.7% |  |
| 2016-01-25 | UCO@2004-01-02 | AROC | -0.01781 | -14.9% | 0.2656% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.01 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **28,478**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
