# r2_nw2_news_day_continuation__1530_z2_h3

[1530] as __1530 with |z1530[t]| >= 2 and H = 3.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 12% / 43% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.44 |
| IC t-stat (Newey-West, 10 lags) | 1.25 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0248 / 1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 2.7% |
| cost-model cost a year | 5.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.72% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.62 |
| residual Sharpe after momentum and reversal | 0.75 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.62 |
| rank IC x 100 | 0.23 | 0.14 |
| IC t-stat | 1.25 | 0.49 |
| P&L t-stat, gross, unsmoothed | 1.32 | 1.58 |
| Sharpe, gross, best-net half-life | 0.47 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.55 |
| best-net half-life | 0 | 0 |
| style R² | 0.18 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.75** | -0.01 | -0.24 | 0.09 |
| unsmoothed (h0) | 0.47 | 0.75 | -0.01 | -0.24 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.06 | 0.02 | 0.09 | -0.12 | -0.04 | 0.00 | 0.39 | 0.01 | 0.02 | -0.01 | -0.04 | -0.06 | -0.06 | -0.03 | 0.18 | 1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.35 | 0.47 | 1.04% | 0.34% | 2.7% |
| 2 | 0.11 | 0.19 | 0.36% | 0.26% | 2.1% |
| 5 | -0.12 | -0.05 | -0.45% | 0.26% | 2.0% |
| 10 | -0.24 | -0.16 | -0.96% | 0.27% | 2.1% |
| 20 | -0.28 | -0.20 | -1.25% | 0.29% | 2.3% |
| 40 | -0.17 | -0.08 | -0.88% | 0.35% | 2.8% |
| 60 | -0.14 | -0.04 | -0.78% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | -0.34 | -0.02 | 0.06 | -0.67 | -0.46 | -0.35 | -0.01 | -0.20 | 0.14 | 0.38 | 0.30 | -0.16 | -0.19 | -0.21 | -0.25 | -0.12 | -0.61 | -0.09 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.51 | 1.28 | 1.02 | 1.28 | 1.02 | 1.28 | 1.02 |
| 2013 | -0.52 | -1.00 | -1.26 | -1.00 | -1.26 | -1.00 | -1.26 |
| 2014 | 0.66 | 0.82 | 0.65 | 0.82 | 0.65 | 0.82 | 0.65 |
| 2015 | -0.73 | -1.56 | -1.65 | -1.56 | -1.65 | -1.56 | -1.65 |
| 2016 | -0.49 | -0.76 | -1.02 | -0.76 | -1.02 | -0.76 | -1.02 |
| 2017 | 0.79 | 0.52 | 0.30 | 0.52 | 0.30 | 0.52 | 0.30 |
| 2018 | 0.22 | 1.41 | 1.29 | 1.41 | 1.29 | 1.41 | 1.29 |
| 2019 | 1.06 | 0.76 | 0.65 | 0.76 | 0.65 | 0.76 | 0.65 |
| 2020 | -0.14 | 1.01 | 0.87 | 1.01 | 0.87 | 1.01 | 0.87 |
| 2021 | 5.38 | 1.00 | 0.98 | 1.00 | 0.98 | 1.00 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.37% against 1.38%).
- Against the market: long side 0.67% a year (Sharpe 0.40), short side 0.72% (Sharpe 0.37; positive = its names lagged the market); long share 48%. Raw: long 0.48%, short 0.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.58% | 0.37 | 0.00 |
| mid | 6% | 0.08% | 0.09 | 0.01 |
| high | 52% | 0.72% | 0.40 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BA@2004-01-02 | BA | 0.319% | 23.0% | 11 |
| GCO@2004-01-02 | GCO | -0.270% | -19.5% | 8 |
| TPIC@2016-07-22 | TPIC | 0.251% | 18.1% | 3 |
| FOLD@2007-05-31 | FOLD | -0.239% | -17.2% | 7 |
| VVI@2004-01-02 | VVI | 0.237% | 17.1% | 3 |
| TLRY@2018-07-19 | TLRY | 0.237% | 17.1% | 3 |
| SZI@2004-05-12 | XPO | 0.219% | 15.8% | 1 |
| LCC@2005-09-27 | AAL | -0.201% | -14.6% | 6 |
| DALw@2007-04-26 | DAL | 0.189% | 13.6% | 4 |
| PII@2004-01-02 | PII | -0.149% | -10.8% | 3 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GCO@2004-01-02 | GCO | -0.06157 | 39.5% | -2.4308% | -17.6% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.03731 | 61.6% | 2.2986% | 16.6% |  |
| 2020-03-16 | TPIC@2016-07-22 | TPIC | -0.11399 | -19.5% | 2.2244% | 16.1% |  |
| 2018-12-13 | SZI@2004-05-12 | XPO | -0.08341 | -26.2% | 2.1824% | 15.8% |  |
| 2020-03-12 | BA@2004-01-02 | BA | -0.10786 | -18.1% | 1.9532% | 14.1% |  |
| 2020-03-16 | TLRY@2018-07-19 | TLRY | -0.07629 | -24.2% | 1.8479% | 13.4% |  |
| 2020-03-24 | HP@2004-01-02 | HP | 0.05550 | 28.0% | 1.5554% | 11.3% |  |
| 2020-03-16 | FISV@2004-01-02 | FISV | -0.08731 | -16.7% | 1.4554% | 10.5% |  |
| 2020-03-18 | VVI@2004-01-02 | VVI | -0.04218 | -33.4% | 1.4109% | 10.2% |  |
| 2020-03-12 | DALw@2007-04-26 | DAL | -0.06387 | -21.0% | 1.3411% | 9.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | -0.29 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **24,810**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
