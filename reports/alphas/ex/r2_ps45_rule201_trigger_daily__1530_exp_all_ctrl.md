# r2_ps45_rule201_trigger_daily__1530_exp_all_ctrl

Control for __1530_exp: -1 for every name whose day t-1 low was 7% or more below the close of t-2 and has not triggered by 15:30 of t (the same falls, no threshold split).

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 47% / -42% |
| rank IC (1 session ahead), mean | -0.0061 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.53 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0158 / -2.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.71 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 7.8% |
| cost-model cost a year | 5.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.44% / 0.67% |
| beta to the equal-weighted market | -0.06 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.56 |
| residual Sharpe after momentum and reversal | 0.75 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.77 |
| rank IC x 100 | -0.61 | -0.19 |
| IC t-stat | -2.53 | -1.15 |
| P&L t-stat, gross, unsmoothed | 2.00 | 1.70 |
| Sharpe, gross, best-net half-life | 0.05 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.75** | 0.01 | -0.24 | 0.02 |
| unsmoothed (h0) | 0.65 | 0.75 | 0.01 | -0.24 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.26 | -0.34 | -0.46 | 0.15 | 0.05 | -0.37 | 0.02 | 0.15 | 0.04 | 0.25 | -0.08 | -0.06 | 0.17 | 0.06 | -0.04 | 0.37 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.71 | 0.65 | -12.43% | 16.87% | 133.9% |
| 2 | -1.09 | 0.20 | -4.74% | 5.38% | 42.7% |
| 5 | -0.69 | 0.11 | -2.75% | 2.93% | 23.3% |
| 10 | -0.50 | 0.06 | -1.96% | 1.93% | 15.3% |
| 20 | -0.38 | 0.02 | -1.54% | 1.38% | 10.9% |
| 40 | -0.29 | 0.03 | -1.21% | 1.08% | 8.6% |
| 60 | -0.25 | 0.05 | -1.03% | 0.98% | 7.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.61 | -0.69 | -0.68 | -0.50 | -0.87 | -0.84 | -0.65 | -0.80 | -0.84 | -0.65 | -1.04 | -0.70 | -0.55 | -0.71 | -0.91 | -0.79 | -0.82 | -0.81 | -0.84 | -0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.36 | -0.35 | -3.06 | -0.35 | -3.06 | 0.83 | 0.47 |
| 2013 | -0.60 | 1.62 | -0.69 | 1.62 | -0.69 | 0.75 | 0.30 |
| 2014 | -0.90 | 2.45 | 0.15 | 2.45 | 0.15 | 1.14 | 0.88 |
| 2015 | -1.12 | 1.58 | -1.13 | 1.58 | -1.13 | 0.50 | 0.23 |
| 2016 | 0.77 | -0.36 | -2.61 | -0.36 | -2.61 | -0.53 | -0.82 |
| 2017 | -0.77 | 0.46 | -2.25 | 0.46 | -2.25 | -0.62 | -1.01 |
| 2018 | -0.49 | 1.42 | -1.66 | 1.42 | -1.66 | 0.21 | -0.17 |
| 2019 | -0.06 | 0.03 | -1.71 | 0.03 | -1.71 | -0.84 | -1.14 |
| 2020 | 0.67 | -0.10 | -2.76 | -0.10 | -2.76 | -1.04 | -1.42 |
| 2021 | -2.29 | 0.22 | -1.79 | 0.22 | -1.79 | 0.14 | -0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: -23% of the gross P&L (47% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 5.48% against 4.69%).
- Against the market: long side 0.01% a year (Sharpe 0.00), short side 4.68% (Sharpe 0.56; positive = its names lagged the market); long share 0%. Raw: long 7.70%, short -3.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 2.84% | 0.58 | 0.34 |
| mid | 56% | 2.64% | 0.65 | 0.35 |
| high | -17% | -0.79% | -0.21 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.639% | -13.6% | 1728 |
| AVII@2004-01-02 | SRPT | -0.425% | -9.1% | 2281 |
| ZONA@2004-01-02 | RPRX | -0.382% | -8.2% | 649 |
| TACX@2004-01-27 | HMNY | -0.353% | -7.5% | 80 |
| MMR@2004-01-02 |  | -0.342% | -7.3% | 344 |
| RCPT@2013-05-09 |  | -0.317% | -6.8% | 326 |
| DERM@2014-10-03 |  | -0.306% | -6.5% | 742 |
| APPY@2007-08-28 | RIOT | 0.285% | 6.1% | 437 |
| NVAX@2004-01-02 | NVAX | 0.266% | 5.7% | 973 |
| INSY@2013-05-02 | INSY | 0.243% | 5.2% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.04476 | 130.4% | -5.8376% | -12.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.06999 | 73.9% | -5.1689% | -11.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.05181 | 76.3% | -3.9556% | -8.4% |  |
| 2014-06-10 | RCPT@2013-05-09 | RCPT | -0.08459 | 36.8% | -3.1113% | -6.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.03677 | 84.4% | -3.1015% | -6.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.03552 | 87.0% | -3.0899% | -6.6% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.11014 | 28.0% | -3.0856% | -6.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.02672 | 95.2% | -2.5441% | -5.4% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.04159 | -60.0% | 2.4956% | 5.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.03117 | -72.0% | 2.2437% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.64 | -0.45 | -0.49 |

## Trials

Trials in this window, every evaluation counted: **46,958**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
