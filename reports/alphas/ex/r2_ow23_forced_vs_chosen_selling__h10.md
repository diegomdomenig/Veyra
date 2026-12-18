# r2_ow23_forced_vs_chosen_selling__h10

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); all ACT filers, live 10 sessions.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -127% / 24% / -0% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.18 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / -0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.87 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.65 | 0.81 |
| residual Sharpe after momentum and reversal | 0.63 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.86 |
| rank IC x 100 | 0.03 | 0.16 |
| IC t-stat | 0.28 | 1.60 |
| P&L t-stat, gross, unsmoothed | 2.03 | 2.45 |
| Sharpe, gross, best-net half-life | 0.16 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.63** | 0.03 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.65 | 0.63 | 0.03 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.01 | -0.02 | 0.06 | -0.07 | 0.08 | 0.21 | -0.02 | 0.09 | 0.06 | -0.10 | -0.02 | -0.02 | 0.09 | 0.02 | 0.09 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.18 | 0.65 | -3.94% | 4.88% | 38.7% |
| 2 | -1.21 | 0.64 | -2.00% | 2.81% | 22.3% |
| 5 | -0.80 | 0.58 | -1.21% | 1.83% | 14.5% |
| 10 | -0.65 | 0.41 | -0.93% | 1.27% | 10.1% |
| 20 | -0.59 | 0.22 | -0.82% | 0.87% | 6.9% |
| 40 | -0.46 | 0.17 | -0.64% | 0.63% | 5.0% |
| 60 | -0.40 | 0.16 | -0.57% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.10 | 0.02 | -0.09 | -0.10 | -0.09 | 0.04 | 0.14 | 0.10 | 0.24 | 0.20 | 0.10 | 0.11 | 0.09 | -0.01 | 0.14 | -0.02 | 0.00 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | 2.08 | -1.26 | 2.08 | -1.26 | 0.51 | -0.15 |
| 2013 | -0.18 | 0.89 | -2.33 | 0.89 | -2.33 | 0.42 | -0.29 |
| 2014 | -0.56 | 0.94 | -1.88 | 0.94 | -1.88 | -0.38 | -1.03 |
| 2015 | 0.19 | -0.59 | -3.62 | -0.59 | -3.62 | -0.01 | -0.55 |
| 2016 | 0.53 | 1.35 | -1.75 | 1.35 | -1.75 | -1.26 | -1.86 |
| 2017 | 0.24 | 0.43 | -2.69 | 0.43 | -2.69 | 0.10 | -0.42 |
| 2018 | -0.25 | 1.54 | -1.72 | 1.54 | -1.72 | -0.90 | -1.54 |
| 2019 | 0.37 | -0.26 | -3.03 | -0.26 | -3.03 | 0.80 | 0.23 |
| 2020 | -0.08 | 1.15 | -0.97 | 1.15 | -0.97 | 1.08 | 0.65 |
| 2021 | 0.50 | -0.51 | -2.96 | -0.51 | -2.96 | 0.59 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: -127% of the gross P&L (24% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.20% against 1.17%).
- Against the market: long side 0.80% a year (Sharpe 0.49), short side 0.34% (Sharpe 0.20; positive = its names lagged the market); long share 70%. Raw: long 8.95%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.44% | 0.37 | 0.25 |
| mid | 54% | 0.63% | 0.49 | 0.29 |
| high | 8% | 0.10% | 0.07 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | -0.075% | -6.4% | 2332 |
| MXWL@2004-01-02 | MXWL | 0.063% | 5.4% | 827 |
| SZI@2004-05-12 | XPO | 0.056% | 4.8% | 2198 |
| SVU@2004-01-02 |  | 0.053% | 4.5% | 1104 |
| JWN@2004-01-02 | JWN | -0.051% | -4.3% | 2332 |
| ANR@2005-02-15 | ANR | -0.051% | -4.3% | 511 |
| KSS@2004-01-02 | KSS | -0.050% | -4.3% | 2332 |
| APA@2004-01-02 | APA | 0.049% | 4.2% | 2312 |
| NOI@2004-01-02 | NOV | 0.048% | 4.1% | 2332 |
| CLB@2004-01-02 | CLB | -0.046% | -3.9% | 2332 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | CNK@2007-04-24 | CNK | -0.01112 | 73.1% | -0.8129% | -7.0% |  |
| 2017-06-27 | CBI@2004-01-02 | CBI | -0.01086 | 39.0% | -0.4237% | -3.6% |  |
| 2013-03-20 | MXWL@2004-01-02 | MXWL | -0.01874 | -20.6% | 0.3855% | 3.3% |  |
| 2020-06-29 | ICPT@2012-10-11 | ICPT | -0.00877 | -39.7% | 0.3486% | 3.0% |  |
| 2020-03-17 | CNK@2007-04-24 | CNK | -0.01102 | -31.3% | 0.3447% | 3.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00391 | 83.0% | 0.3244% | 2.8% |  |
| 2020-03-18 | HAL@2004-01-02 | HAL | -0.01221 | -24.9% | 0.3042% | 2.6% |  |
| 2016-06-16 | KFY@2004-01-02 | KFY | -0.01504 | -19.1% | 0.2874% | 2.5% |  |
| 2014-12-09 | GDP@2004-01-02 | GDP | -0.00737 | 38.2% | -0.2813% | -2.4% |  |
| 2020-03-18 | SZI@2004-05-12 | XPO | -0.01099 | -25.2% | 0.2772% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.05 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **28,548**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
