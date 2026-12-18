# r2_nw3_bad_news_drift_asymmetry__ctrl_1530_sym

[1530] symmetric control for __1530: x = z on both signs, gated.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 15% / 10% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.68 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.39% / 0.50% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.24.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.45 |
| residual Sharpe after momentum and reversal | 0.65 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.46 |
| rank IC x 100 | 0.03 | 0.02 |
| IC t-stat | 0.68 | 0.36 |
| P&L t-stat, gross, unsmoothed | 1.23 | 1.39 |
| Sharpe, gross, best-net half-life | 0.03 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.37 |
| best-net half-life | 60 | 0 |
| style R² | 0.24 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.65** | 0.08 | -0.49 | 0.11 |
| unsmoothed (h0) | 0.38 | 0.65 | 0.08 | -0.49 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.27 | -0.09 | 0.14 | -0.06 | -0.08 | 0.36 | 0.07 | 0.14 | 0.22 | -0.14 | -0.14 | -0.04 | -0.09 | 0.11 | 0.24 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.38 | -3.16% | 5.06% | 40.1% |
| 2 | -0.54 | 0.21 | -2.36% | 3.03% | 24.0% |
| 5 | -0.66 | 0.00 | -2.33% | 2.08% | 16.5% |
| 10 | -0.72 | -0.15 | -2.08% | 1.40% | 11.1% |
| 20 | -0.62 | -0.15 | -1.53% | 0.91% | 7.2% |
| 40 | -0.42 | -0.02 | -0.92% | 0.63% | 5.0% |
| 60 | -0.34 | 0.03 | -0.73% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.02 | 0.02 | -0.01 | -0.01 | -0.01 | 0.05 | 0.02 | 0.02 | 0.01 | -0.01 | 0.02 | 0.01 | 0.01 | 0.02 | -0.00 | 0.00 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | -0.05 | -1.10 | -0.05 | -1.10 | 0.55 | 0.12 |
| 2013 | 0.19 | 1.35 | -0.05 | 1.35 | -0.05 | -0.01 | -0.51 |
| 2014 | -0.56 | -1.39 | -2.70 | -1.39 | -2.70 | -1.05 | -1.43 |
| 2015 | 0.13 | 0.75 | -0.42 | 0.75 | -0.42 | 0.17 | -0.21 |
| 2016 | -0.06 | -1.81 | -2.72 | -1.81 | -2.72 | -1.51 | -1.90 |
| 2017 | -0.04 | 1.66 | 0.63 | 1.66 | 0.63 | 2.04 | 1.66 |
| 2018 | 0.04 | -0.48 | -1.58 | -0.48 | -1.58 | 0.95 | 0.58 |
| 2019 | 0.03 | 0.78 | -0.11 | 0.78 | -0.11 | -0.03 | -0.41 |
| 2020 | 0.40 | 1.39 | 0.78 | 1.39 | 0.78 | -0.82 | -1.12 |
| 2021 | 0.11 | 0.96 | 0.13 | 0.96 | 0.13 | 0.42 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 76% of the gross P&L (15% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 2.32% against 2.14%).
- Against the market: long side -0.60% a year (Sharpe -0.14), short side 2.75% (Sharpe 0.58; positive = its names lagged the market); long share -28%. Raw: long 7.24%, short -5.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.33% | 0.43 | 0.22 |
| mid | 97% | 2.08% | 0.56 | 0.31 |
| high | -59% | -1.27% | -0.41 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.492% | 23.0% | 76 |
| NVAX@2004-01-02 | NVAX | -0.266% | -12.4% | 256 |
| MNK@2013-07-01 | MNK | 0.244% | 11.4% | 355 |
| AVII@2004-01-02 | SRPT | -0.219% | -10.2% | 461 |
| SLDB@2018-01-26 | SLDB | -0.204% | -9.5% | 10 |
| CCXI@2012-02-08 | CCXI | 0.186% | 8.7% | 33 |
| TCDA@2018-06-28 | TCDA | -0.177% | -8.3% | 50 |
| MMR@2004-01-02 |  | -0.173% | -8.1% | 64 |
| ARIA@2004-01-02 | ARIA | 0.163% | 7.6% | 363 |
| KPTI@2013-11-06 | KPTI | 0.159% | 7.4% | 257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.02365 | 87.0% | -2.0579% | -9.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.02832 | -61.9% | 1.7541% | 8.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01954 | 77.5% | -1.5150% | -7.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02653 | 57.0% | 1.5120% | 7.1% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.03662 | 35.7% | -1.3060% | -6.1% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.02822 | 45.5% | 1.2853% | 6.0% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | -0.04502 | 28.3% | -1.2752% | -6.0% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.01712 | 72.0% | 1.2328% | 5.8% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01967 | 61.6% | 1.2121% | 5.7% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.02206 | 51.7% | -1.1404% | -5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.16 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **33,798**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
