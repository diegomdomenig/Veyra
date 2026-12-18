# r2_pr17_predicted_jump_premium__neg_in

Among predicted-event names only: minus the mean residual of the matched past events (the __signed result, mirrored).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 23% / 6% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.38 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0052 / 2.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -2.01 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 17.1% |
| cost-model cost a year | 9.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / -0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.46 |
| residual Sharpe after momentum and reversal | 0.42 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.46 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 2.38 | 1.88 |
| P&L t-stat, gross, unsmoothed | 1.13 | 1.43 |
| Sharpe, gross, best-net half-life | 0.30 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.21 |
| best-net half-life | 5 | 2 |
| style R² | 0.13 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.42** | -0.26 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.37 | 0.42 | -0.26 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | -0.06 | -0.05 | 0.06 | -0.05 | -0.31 | -0.10 | -0.13 | -0.07 | 0.07 | 0.09 | 0.11 | 0.08 | -0.04 | 0.13 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.37 | -4.54% | 7.31% | 58.0% |
| 2 | -0.34 | 0.30 | -2.16% | 3.79% | 30.1% |
| 5 | -0.30 | 0.30 | -1.20% | 2.16% | 17.1% |
| 10 | -0.41 | 0.14 | -1.14% | 1.28% | 10.1% |
| 20 | -0.45 | 0.00 | -1.03% | 0.79% | 6.3% |
| 40 | -0.37 | 0.00 | -0.78% | 0.54% | 4.3% |
| 60 | -0.36 | -0.03 | -0.76% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.06 | 0.07 | 0.09 | 0.12 | 0.14 | 0.13 | 0.13 | 0.08 | 0.04 | 0.01 | -0.02 | 0.00 | -0.01 | 0.01 | -0.00 | 0.03 | -0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.32 | -0.78 | 0.32 | -0.78 | 0.70 | 0.02 |
| 2013 | 0.14 | -0.78 | -1.82 | -0.78 | -1.82 | -0.01 | -0.75 |
| 2014 | -0.01 | 0.66 | -0.78 | 0.66 | -0.78 | 0.92 | 0.17 |
| 2015 | -0.27 | -1.28 | -2.40 | -1.28 | -2.40 | -0.93 | -1.61 |
| 2016 | 0.35 | 0.73 | -0.42 | 0.73 | -0.42 | 1.81 | 1.06 |
| 2017 | 0.10 | 2.00 | 1.11 | 2.00 | 1.11 | 2.20 | 1.65 |
| 2018 | 0.44 | 1.36 | 0.22 | 1.36 | 0.22 | 1.84 | 1.10 |
| 2019 | 0.50 | 2.76 | 1.92 | 2.76 | 1.92 | 0.47 | -0.18 |
| 2020 | 0.01 | 0.06 | -0.60 | 0.06 | -0.60 | -0.71 | -1.12 |
| 2021 | -0.01 | -1.55 | -2.22 | -1.55 | -2.22 | -1.54 | -1.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: 37% of the gross P&L (23% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 2.80% against 3.02%).
- Against the market: long side 3.85% a year (Sharpe 0.56), short side -0.87% (Sharpe -0.15; positive = its names lagged the market); long share 129%. Raw: long 11.37%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 2.23% | 0.40 | 0.30 |
| mid | -8% | -0.25% | -0.05 | 0.34 |
| high | 35% | 1.05% | 0.24 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WVE@2015-11-11 | WVE | 0.686% | 22.7% | 42 |
| DERM@2014-10-03 | DERM | 0.652% | 21.6% | 56 |
| ACHN@2006-10-26 | ACHN | -0.532% | -17.6% | 55 |
| PLAY@2014-10-10 | PLAY | -0.463% | -15.3% | 146 |
| GIII@2004-01-02 | GIII | -0.435% | -14.4% | 282 |
| PRVB@2018-07-24 | PRVB | -0.402% | -13.3% | 14 |
| SAGE@2014-07-18 | SAGE | 0.359% | 11.9% | 55 |
| FATE@2013-10-01 | FATE | -0.348% | -11.5% | 40 |
| ITMN@2004-01-02 | ITMN | 0.335% | 11.1% | 123 |
| ARNA@2004-01-02 | ARNA | 0.323% | 10.7% | 188 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.06655 | 84.4% | 5.6138% | 18.6% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.09740 | 52.8% | 5.1422% | 17.0% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.07887 | -58.3% | -4.5974% | -15.2% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.06082 | 58.7% | -3.5670% | -11.8% |  |
| 2021-12-16 | QURE@2014-02-05 | QURE | 0.11816 | -29.6% | -3.4975% | -11.6% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.04432 | 70.0% | 3.1044% | 10.3% |  |
| 2020-03-17 | XNCR@2013-12-03 | XNCR | -0.07856 | 37.7% | -2.9654% | -9.8% |  |
| 2021-07-06 | PRVB@2018-07-24 | PRVB | 0.11121 | -26.4% | -2.9342% | -9.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.02145 | 124.5% | 2.6709% | 8.8% |  |
| 2018-06-19 | PTCT@2013-06-20 | PTCT | 0.08590 | -30.6% | -2.6264% | -8.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.18 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **7,422**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
