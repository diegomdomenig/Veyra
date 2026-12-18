# r2_xs11_uncovered_filing__x502_hold21

As __x502 (hard items other than a bare 5.02), held flat 21 sessions.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.93 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 13% / 16% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -1.49 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 15.1% |
| cost-model cost a year | 7.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 2.18% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.76 |
| residual Sharpe after momentum and reversal | 0.93 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.82 |
| rank IC x 100 | 0.07 | 0.05 |
| IC t-stat | 1.76 | 1.16 |
| P&L t-stat, gross, unsmoothed | 2.55 | 2.24 |
| Sharpe, gross, best-net half-life | 0.66 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.13 |
| best-net half-life | 2 | 2 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.93** | 0.03 | -0.13 | 0.02 |
| unsmoothed (h0) | 0.84 | 0.93 | 0.03 | -0.13 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.09 | 0.00 | 0.07 | -0.06 | -0.09 | 0.04 | 0.13 | 0.01 | 0.07 | -0.01 | -0.04 | -0.05 | -0.05 | -0.03 | 0.04 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.84 | 0.21% | 2.90% | 23.0% |
| 2 | 0.08 | 0.66 | 0.28% | 1.91% | 15.1% |
| 5 | 0.02 | 0.54 | 0.08% | 1.46% | 11.6% |
| 10 | -0.02 | 0.44 | -0.07% | 1.10% | 8.7% |
| 20 | -0.08 | 0.33 | -0.20% | 0.77% | 6.1% |
| 40 | -0.16 | 0.22 | -0.33% | 0.55% | 4.4% |
| 60 | -0.15 | 0.21 | -0.31% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.03 | 0.05 | 0.06 | 0.07 | 0.09 | 0.09 | 0.08 | 0.08 | 0.09 | 0.05 | 0.06 | 0.08 | 0.07 | 0.06 | 0.05 | 0.06 | 0.07 | 0.04 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.56 | 0.60 | 1.56 | 0.60 | 1.71 | 0.99 |
| 2013 | 0.10 | 1.07 | -0.03 | 1.07 | -0.03 | 1.69 | 0.90 |
| 2014 | -0.14 | 0.14 | -0.81 | 0.14 | -0.81 | 0.38 | -0.35 |
| 2015 | 0.14 | 1.89 | 1.12 | 1.89 | 1.12 | 1.60 | 1.05 |
| 2016 | 0.14 | 1.54 | 0.72 | 1.54 | 0.72 | 0.82 | 0.21 |
| 2017 | -0.11 | -0.53 | -1.25 | -0.53 | -1.25 | -0.50 | -1.11 |
| 2018 | 0.16 | 0.30 | -0.42 | 0.30 | -0.42 | 0.19 | -0.34 |
| 2019 | 0.21 | 1.86 | 1.06 | 1.86 | 1.06 | 1.69 | 1.10 |
| 2020 | 0.13 | 2.24 | 1.65 | 2.24 | 1.65 | 1.41 | 0.99 |
| 2021 | -0.12 | -1.87 | -2.66 | -1.87 | -2.66 | -2.22 | -2.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 45% of the gross P&L (13% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 3.54% against 3.37%).
- Against the market: long side 0.43% a year (Sharpe 0.15), short side 2.85% (Sharpe 0.89; positive = its names lagged the market); long share 13%. Raw: long 8.27%, short -4.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.52% | 0.51 | 0.32 |
| mid | 61% | 2.07% | 0.79 | 0.36 |
| high | -7% | -0.22% | -0.11 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOSL@2004-01-02 | FOSL | -0.218% | -6.5% | 105 |
| BXC@2004-12-14 | BXC | 0.165% | 4.9% | 59 |
| AT@2010-07-23 | AT | 0.162% | 4.8% | 64 |
| ZGNX@2010-11-23 | ZGNX | -0.157% | -4.7% | 194 |
| HAL@2004-01-02 | HAL | 0.151% | 4.5% | 68 |
| NVAX@2004-01-02 | NVAX | 0.149% | 4.4% | 92 |
| APPY@2007-08-28 | RIOT | -0.146% | -4.3% | 116 |
| RNT@2004-01-02 | PRG | 0.144% | 4.3% | 324 |
| ATH@2016-12-09 | ATH | 0.141% | 4.2% | 223 |
| DERM@2014-10-03 |  | 0.139% | 4.1% | 68 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.01256 | 172.2% | -2.1638% | -6.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.02434 | 87.7% | -2.1350% | -6.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.01869 | 84.4% | 1.5764% | 4.7% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.02490 | 55.7% | 1.3862% | 4.1% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.02482 | -53.5% | -1.3288% | -4.0% |  |
| 2021-01-26 | CTL@2004-01-02 | LUMN | 0.03271 | 28.1% | 0.9191% | 2.7% |  |
| 2015-07-23 | FTK@2005-07-27 | FTK | 0.02209 | 37.9% | 0.8376% | 2.5% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | -0.02250 | 36.0% | -0.8090% | -2.4% |  |
| 2021-01-25 | AXK@2004-01-02 | AXDX | -0.01697 | 47.6% | -0.8080% | -2.4% |  |
| 2021-01-28 | AXK@2004-01-02 | AXDX | -0.02583 | -31.1% | 0.8037% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.20 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **17,712**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
