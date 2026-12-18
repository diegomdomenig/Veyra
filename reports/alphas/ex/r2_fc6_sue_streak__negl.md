# r2_fc6_sue_streak__negl

Diagnostic: the main score among negative surprises only (names outside at 0): do longer negative runs lag shorter ones, or rebound?.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.08 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.12 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -365% / 12% / 64% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.77 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / -0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.12 |
| residual Sharpe after momentum and reversal | 0.08 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.15 |
| rank IC x 100 | 0.14 | 0.19 |
| IC t-stat | 2.77 | 3.41 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.37 |
| Sharpe, gross, best-net half-life | 0.05 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.32 |
| best-net half-life | 5 | 5 |
| style R² | 0.13 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.08** | 0.12 | -0.03 | 0.08 |
| unsmoothed (h0) | 0.13 | 0.08 | 0.12 | -0.03 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | -0.05 | 0.02 | 0.04 | -0.11 | 0.26 | 0.04 | 0.04 | 0.05 | -0.07 | -0.17 | 0.01 | -0.08 | 0.13 | 0.13 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.13 | -1.04% | 1.04% | 8.3% |
| 2 | -0.46 | 0.07 | -0.85% | 0.74% | 5.8% |
| 5 | -0.41 | 0.05 | -0.76% | 0.60% | 4.8% |
| 10 | -0.43 | -0.01 | -0.78% | 0.51% | 4.1% |
| 20 | -0.48 | -0.09 | -0.84% | 0.44% | 3.5% |
| 40 | -0.48 | -0.12 | -0.83% | 0.37% | 3.0% |
| 60 | -0.43 | -0.07 | -0.72% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.12 | 0.12 | 0.11 | 0.11 | 0.09 | 0.09 | 0.09 | 0.10 | 0.09 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 0.77 | -0.12 | 0.77 | -0.12 | 0.64 | 0.07 |
| 2013 | 0.06 | 0.09 | -0.73 | 0.09 | -0.73 | 0.40 | -0.16 |
| 2014 | 0.38 | 2.46 | 1.61 | 2.46 | 1.61 | 1.97 | 1.36 |
| 2015 | 0.17 | -0.11 | -0.74 | -0.11 | -0.74 | 0.04 | -0.40 |
| 2016 | 0.03 | -1.40 | -1.98 | -1.40 | -1.98 | -1.32 | -1.73 |
| 2017 | 0.05 | -1.14 | -1.89 | -1.14 | -1.89 | -1.50 | -2.00 |
| 2018 | 0.00 | 0.62 | -0.03 | 0.62 | -0.03 | 0.60 | 0.16 |
| 2019 | -0.15 | -0.56 | -1.37 | -0.56 | -1.37 | -0.64 | -1.20 |
| 2020 | 0.11 | -0.39 | -0.93 | -0.39 | -0.93 | -0.37 | -0.73 |
| 2021 | 0.21 | 1.58 | 0.96 | 1.58 | 0.96 | 1.20 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: -365% of the gross P&L (12% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.22% against 0.25%).
- Against the market: long side 0.49% a year (Sharpe 0.29), short side -0.26% (Sharpe -0.13; positive = its names lagged the market); long share 211%. Raw: long 8.36%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 102% | 0.25% | 0.21 | 0.34 |
| mid | 7% | 0.02% | 0.01 | 0.33 |
| high | -9% | -0.02% | -0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.136% | 54.3% | 1125 |
| NVAX@2004-01-02 | NVAX | -0.099% | -39.6% | 702 |
| BLNK@2018-02-14 | BLNK | 0.089% | 35.4% | 295 |
| PRTA@2012-12-21 | PRTA | -0.081% | -32.4% | 1010 |
| W@2014-10-02 | W | -0.075% | -30.1% | 1013 |
| YELL@2004-01-02 | YRCW | 0.069% | 27.5% | 538 |
| MOXC@2016-11-15 | MOXC | 0.062% | 24.8% | 8 |
| SIG@2004-11-16 | SIG | 0.061% | 24.3% | 824 |
| HEES@2006-01-31 | HEES | -0.060% | -24.1% | 911 |
| ARVN@2018-09-27 | ARVN | 0.059% | 23.5% | 415 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00180 | 295.4% | 0.5323% | 21.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00305 | 168.1% | 0.5131% | 20.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00402 | 120.1% | 0.4822% | 19.3% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00632 | 68.1% | -0.4302% | -17.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00264 | 151.2% | -0.3991% | -16.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00391 | 96.0% | -0.3757% | -15.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00319 | 112.2% | -0.3578% | -14.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00346 | 101.1% | 0.3499% | 14.0% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.00901 | -35.6% | 0.3210% | 12.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00180 | 172.2% | 0.3097% | 12.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.04 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **47,882**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
