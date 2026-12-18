# r2_pm59_seasonality_resid__hit_rel_y2to4

Hit rate over years 2-4 of the industry-relative return (no beta).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -99% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 4.53 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0032 / 4.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.73 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.51 |
| residual Sharpe after momentum and reversal | 0.50 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.54 |
| rank IC x 100 | 0.32 | 0.38 |
| IC t-stat | 4.53 | 4.11 |
| P&L t-stat, gross, unsmoothed | 1.62 | 1.58 |
| Sharpe, gross, best-net half-life | 0.20 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.50** | 0.04 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.54 | 0.50 | 0.04 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.04 | 0.10 | -0.04 | -0.04 | 0.31 | 0.01 | 0.52 | 0.03 | -0.31 | -0.36 | -0.19 | -0.25 | 0.26 | 0.39 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.73 | 0.54 | -5.13% | 5.62% | 44.6% |
| 2 | -1.35 | 0.49 | -2.06% | 2.55% | 20.3% |
| 5 | -0.76 | 0.43 | -1.23% | 1.67% | 13.3% |
| 10 | -0.55 | 0.32 | -0.94% | 1.24% | 9.9% |
| 20 | -0.40 | 0.25 | -0.73% | 0.94% | 7.4% |
| 40 | -0.29 | 0.21 | -0.56% | 0.72% | 5.7% |
| 60 | -0.22 | 0.20 | -0.46% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.29 | 0.23 | 0.15 | 0.07 | 0.09 | 0.12 | 0.11 | 0.09 | 0.09 | 0.10 | 0.13 | 0.12 | 0.09 | 0.08 | 0.08 | 0.06 | 0.02 | -0.01 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.78 | -4.23 | 1.78 | -4.23 | 0.21 | -0.37 |
| 2013 | 0.47 | 2.17 | -4.39 | 2.17 | -4.39 | -1.61 | -2.31 |
| 2014 | 0.00 | -0.32 | -5.32 | -0.32 | -5.32 | 0.95 | 0.34 |
| 2015 | 0.71 | 2.96 | -1.61 | 2.96 | -1.61 | 2.06 | 1.51 |
| 2016 | 0.74 | 1.30 | -2.69 | 1.30 | -2.69 | -1.12 | -1.51 |
| 2017 | 0.96 | 3.27 | -1.48 | 3.27 | -1.48 | 0.68 | 0.17 |
| 2018 | 0.05 | 0.10 | -4.28 | 0.10 | -4.28 | -1.04 | -1.58 |
| 2019 | 0.03 | -0.34 | -4.86 | -0.34 | -4.86 | 0.53 | 0.11 |
| 2020 | 0.08 | -1.05 | -4.23 | -1.05 | -4.23 | 1.20 | 0.89 |
| 2021 | -0.22 | -1.76 | -4.93 | -1.76 | -4.93 | -0.12 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: -99% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.79% against 0.74%).
- Against the market: long side 0.36% a year (Sharpe 0.46), short side 0.37% (Sharpe 0.42; positive = its names lagged the market); long share 49%. Raw: long 8.23%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.43% | 0.54 | 0.33 |
| mid | 28% | 0.21% | 0.26 | 0.33 |
| high | 14% | 0.10% | 0.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.053% | -7.2% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.032% | 4.4% | 1520 |
| CNQ@2004-01-02 | CNQ | -0.030% | -4.0% | 2517 |
| PCG@2004-01-02 | PCG | -0.028% | -3.8% | 2517 |
| AVAN@2008-04-07 | CLDX | -0.028% | -3.7% | 921 |
| ITMN@2004-01-02 |  | 0.028% | 3.7% | 691 |
| W@2014-10-02 | W | 0.027% | 3.7% | 1073 |
| CACC@2004-01-02 | CACC | 0.027% | 3.7% | 2142 |
| STRP@2013-08-01 |  | 0.027% | 3.6% | 401 |
| EXAS@2004-01-02 | EXAS | 0.026% | 3.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00106 | 170.8% | 0.1805% | 2.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00116 | 140.1% | 0.1627% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00094 | 171.6% | 0.1609% | 2.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00142 | 112.4% | -0.1600% | -2.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00147 | 98.0% | -0.1441% | -2.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00120 | 103.9% | -0.1250% | -1.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00117 | 106.0% | 0.1235% | 1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00101 | 114.4% | 0.1152% | 1.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00129 | 86.9% | 0.1117% | 1.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00095 | 108.3% | -0.1034% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.28 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **46,580**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
