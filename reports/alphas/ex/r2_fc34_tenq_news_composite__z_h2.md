# r2_fc34_tenq_news_composite__z_h2

__h2 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.80** |
| Sharpe, gross, unsmoothed | 1.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.82 / 1.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.90 / 1.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 14% / 6% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 3.47 |
| IC t-stat (Newey-West, 10 lags) | 5.02 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0227 / 6.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / -0.00% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 20% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.80 | 1.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.80 | 1.73 |
| residual Sharpe after momentum and reversal | 1.82 | 1.75 |
| Sharpe, gross, returns clipped at ±30% | 1.90 | 1.85 |
| rank IC x 100 | 0.49 | 0.53 |
| IC t-stat | 5.02 | 5.32 |
| P&L t-stat, gross, unsmoothed | 5.17 | 4.98 |
| Sharpe, gross, best-net half-life | 0.80 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.80 | **1.82** | -0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.80 | 1.82 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.09 | 0.02 | -0.00 | -0.02 | -0.03 | 0.07 | -0.19 | 0.01 | 0.08 | 0.01 | 0.07 | 0.08 | 0.06 | 0.07 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 1.80 | -0.49% | 3.70% | 29.4% |
| 2 | 0.10 | 1.45 | 0.14% | 1.93% | 15.4% |
| 5 | -0.07 | 1.12 | -0.10% | 1.60% | 12.7% |
| 10 | -0.10 | 1.00 | -0.15% | 1.52% | 12.1% |
| 20 | -0.00 | 0.88 | -0.00% | 1.30% | 10.3% |
| 40 | 0.42 | 0.78 | 0.78% | 0.41% | 3.3% |
| 60 | 0.47 | 0.80 | 0.90% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.26 | 0.25 | 0.15 | 0.05 | 0.05 | -0.05 | 0.00 | 0.15 | 0.14 | 0.06 | -0.01 | -0.05 | -0.08 | 0.07 | 0.09 | -0.02 | -0.06 | -0.10 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.08 | -1.31 | 1.08 | -1.31 | 2.40 | 2.12 |
| 2013 | 0.26 | 0.84 | -0.96 | 0.84 | -0.96 | 1.17 | 0.73 |
| 2014 | 0.28 | 1.38 | -1.14 | 1.38 | -1.14 | 1.49 | 1.02 |
| 2015 | 0.48 | 2.12 | -0.36 | 2.12 | -0.36 | 1.99 | 1.62 |
| 2016 | 0.56 | 1.40 | -0.60 | 1.40 | -0.60 | 0.18 | -0.22 |
| 2017 | 1.50 | 3.84 | 1.97 | 3.84 | 1.97 | 0.38 | 0.03 |
| 2018 | 0.69 | 2.69 | 0.69 | 2.69 | 0.69 | 1.64 | 1.28 |
| 2019 | 0.31 | 1.78 | -0.29 | 1.78 | -0.29 | -0.24 | -0.61 |
| 2020 | 0.25 | 1.51 | -0.60 | 1.51 | -0.60 | -2.16 | -2.46 |
| 2021 | 0.29 | 1.33 | -0.55 | 1.33 | -0.55 | 1.70 | 1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.80

- Top 1% of name-days: 24% of the gross P&L (14% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.90 (return a year 3.36% against 3.26%).
- Against the market: long side 1.97% a year (Sharpe 1.36), short side 1.31% (Sharpe 0.86; positive = its names lagged the market); long share 60%. Raw: long 2.46%, short 0.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.39% | 1.06 | 0.06 |
| mid | 40% | 1.31% | 1.13 | 0.07 |
| high | 17% | 0.56% | 0.56 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VNDA@2006-04-12 | VNDA | -0.185% | -5.7% | 64 |
| ASPS@2009-08-10 | ASPS | 0.100% | 3.1% | 52 |
| ACXM@2004-01-02 | RAMP | -0.098% | -3.0% | 55 |
| MXL@2010-03-24 | MXL | 0.084% | 2.6% | 46 |
| CRAY@2004-01-02 | CRAY | 0.081% | 2.5% | 44 |
| CCMP@2004-01-02 | CCMP | 0.078% | 2.4% | 52 |
| TRTN@2016-07-13 | TRTN | 0.071% | 2.2% | 16 |
| SPWRA@2008-09-30 | SPWR | 0.067% | 2.1% | 68 |
| LRCX@2004-01-02 | LRCX | 0.065% | 2.0% | 34 |
| RIG@2004-01-02 | RIG | -0.064% | -2.0% | 58 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.01639 | 95.9% | -1.5719% | -4.8% |  |
| 2016-02-16 | VSAT@2004-01-02 | VSAT | -0.07002 | 11.8% | -0.8252% | -2.5% |  |
| 2019-10-28 | ASPS@2009-08-10 | ASPS | -0.08289 | -7.5% | 0.6198% | 1.9% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.02936 | -18.3% | -0.5387% | -1.7% |  |
| 2016-02-09 | RDEN@2004-01-02 | RDEN | 0.05310 | -9.9% | -0.5247% | -1.6% |  |
| 2020-04-30 | LRCX@2004-01-02 | LRCX | -0.05766 | -8.8% | 0.5089% | 1.6% |  |
| 2016-08-04 | RYAM@2014-06-30 | RYAM | 0.02648 | -18.4% | -0.4884% | -1.5% |  |
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.02881 | 16.5% | 0.4761% | 1.5% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.01524 | 31.1% | 0.4732% | 1.5% |  |
| 2019-02-12 | COTY@2013-06-13 | COTY | 0.03533 | 12.5% | 0.4426% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 0.42 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **83,911**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
