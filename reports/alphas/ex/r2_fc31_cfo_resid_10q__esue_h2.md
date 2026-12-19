# r2_fc31_cfo_resid_10q__esue_h2

__esue (c residualised on the release's EPS and revenue surprises) at DECAY 2.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.23** |
| Sharpe, gross, unsmoothed | 2.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.23 / 2.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.26 / 2.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 13% / 10% |
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 5.44 |
| IC t-stat (Newey-West, 10 lags) | 6.53 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0330 / 8.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.23 | 2.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.23 | 2.21 |
| residual Sharpe after momentum and reversal | 2.23 | 2.22 |
| Sharpe, gross, returns clipped at ±30% | 2.26 | 2.25 |
| rank IC x 100 | 0.75 | 0.71 |
| IC t-stat | 6.53 | 5.84 |
| P&L t-stat, gross, unsmoothed | 5.45 | 5.49 |
| Sharpe, gross, best-net half-life | 0.80 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.23 | **2.23** | 0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 2.23 | 2.23 | 0.03 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | 0.03 | 0.02 | -0.00 | -0.04 | 0.34 | 0.08 | 0.14 | 0.06 | -0.14 | -0.18 | -0.06 | -0.15 | 0.20 | 0.16 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 2.23 | 0.20% | 3.63% | 28.8% |
| 2 | 0.31 | 1.75 | 0.43% | 1.97% | 15.6% |
| 5 | 0.05 | 1.35 | 0.07% | 1.64% | 13.0% |
| 10 | 0.01 | 1.20 | 0.01% | 1.55% | 12.3% |
| 20 | -0.10 | 0.89 | -0.16% | 1.32% | 10.5% |
| 40 | 0.30 | 0.71 | 0.51% | 0.44% | 3.5% |
| 60 | 0.42 | 0.80 | 0.74% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.41 | 0.25 | 0.13 | 0.21 | 0.13 | 0.13 | 0.15 | -0.04 | 0.36 | 0.16 | 0.05 | 0.05 | 0.04 | 0.07 | 0.10 | 0.19 | 0.04 | 0.04 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.94 | -1.74 | 0.94 | -1.74 | 0.34 | -0.06 |
| 2013 | 0.54 | 2.58 | -0.03 | 2.58 | -0.03 | 1.03 | 0.48 |
| 2014 | 0.41 | 2.23 | 0.06 | 2.23 | 0.06 | 0.66 | 0.18 |
| 2015 | 0.74 | 3.19 | 0.93 | 3.19 | 0.93 | 2.64 | 2.26 |
| 2016 | 1.41 | 2.28 | 0.67 | 2.28 | 0.67 | -0.39 | -0.81 |
| 2017 | 1.90 | 4.51 | 2.71 | 4.51 | 2.71 | 1.28 | 0.95 |
| 2018 | 1.16 | 3.27 | 1.06 | 3.27 | 1.06 | 2.81 | 2.43 |
| 2019 | 0.33 | 0.66 | -1.65 | 0.66 | -1.65 | -0.39 | -0.76 |
| 2020 | 0.55 | 1.61 | -0.26 | 1.61 | -0.26 | -0.97 | -1.30 |
| 2021 | 0.14 | 0.99 | -1.12 | 0.99 | -1.12 | 1.74 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.23

- Top 1% of name-days: 7% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 2.26 (return a year 3.88% against 3.88%).
- Against the market: long side 2.02% a year (Sharpe 1.48), short side 1.87% (Sharpe 1.34; positive = its names lagged the market); long share 52%. Raw: long 2.26%, short 1.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.64% | 1.49 | 0.06 |
| mid | 31% | 1.19% | 1.20 | 0.07 |
| high | 27% | 1.04% | 1.11 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OLG@2004-01-02 | BRS | 0.106% | 2.7% | 26 |
| VNDA@2006-04-12 | VNDA | -0.090% | -2.3% | 64 |
| ENTA@2013-03-21 | ENTA | 0.086% | 2.2% | 38 |
| CLSK@2020-01-24 | CLSK | -0.072% | -1.9% | 4 |
| ONE@2010-06-17 | ONE | 0.068% | 1.8% | 6 |
| DBD@2004-01-02 | DBD | 0.065% | 1.7% | 54 |
| MXL@2010-03-24 | MXL | 0.062% | 1.6% | 47 |
| CRAY@2004-01-02 | CRAY | 0.061% | 1.6% | 46 |
| UIS@2004-01-02 | UIS | 0.061% | 1.6% | 72 |
| OYOG@2004-01-02 | GEOS | 0.056% | 1.4% | 22 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-02-10 | OLG@2004-01-02 | BRS | -0.05086 | -14.2% | 0.7207% | 1.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00682 | 95.9% | -0.6541% | -1.7% |  |
| 2014-05-15 | ONE@2010-06-17 | ONE | -0.02470 | -24.9% | 0.6137% | 1.6% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.02372 | 25.9% | -0.6137% | -1.6% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.05509 | -8.3% | 0.4596% | 1.2% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.02488 | -18.3% | -0.4564% | -1.2% |  |
| 2019-10-28 | ASPS@2009-08-10 | ASPS | -0.05743 | -7.5% | 0.4294% | 1.1% |  |
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.02523 | 16.5% | 0.4169% | 1.1% |  |
| 2016-04-28 | FE@2004-01-02 | FE | 0.03993 | -9.9% | -0.3966% | -1.0% |  |
| 2020-04-30 | ALLY@2014-04-10 | ALLY | -0.04641 | -8.0% | 0.3709% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.11 | 0.48 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **75,308**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
