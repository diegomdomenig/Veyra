# r2_nw2_news_day_continuation__1530_nonews_z2_h5

Contrast: as __1530_news_z2_h5 on names with no article of any kind known by 15:30 of t.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.26 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 109% / 15% / -2% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.65 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.75 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -1.76% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.54% / -0.30% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.25 |
| residual Sharpe after momentum and reversal | 0.77 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.25 |
| rank IC x 100 | -0.05 | -0.13 |
| IC t-stat | -0.65 | -1.46 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.80 |
| Sharpe, gross, best-net half-life | -0.36 | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 | -0.63 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.77** | -0.08 | -0.65 | 0.24 |
| unsmoothed (h0) | 0.26 | 0.77 | -0.08 | -0.65 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.36 | -0.28 | -0.04 | 0.11 | -0.08 | -0.19 | 0.18 | 0.55 | -0.05 | 0.21 | -0.14 | -0.21 | -0.20 | -0.18 | -0.06 | 0.47 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.75 | 0.26 | -8.71% | 9.77% | 77.6% |
| 2 | -1.42 | -0.13 | -5.36% | 4.62% | 36.7% |
| 5 | -1.27 | -0.32 | -3.98% | 2.72% | 21.6% |
| 10 | -1.17 | -0.44 | -3.18% | 1.74% | 13.8% |
| 20 | -1.04 | -0.49 | -2.59% | 1.12% | 8.9% |
| 40 | -0.87 | -0.43 | -2.05% | 0.79% | 6.3% |
| 60 | -0.76 | -0.36 | -1.76% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.08 | -0.17 | -0.14 | -0.11 | -0.07 | -0.03 | -0.10 | -0.07 | -0.03 | -0.15 | -0.13 | -0.12 | -0.09 | -0.08 | -0.08 | -0.15 | -0.11 | -0.08 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.55 | -2.08 | 0.55 | -2.08 | -0.80 | -1.42 |
| 2013 | -0.17 | 0.85 | -2.60 | 0.85 | -2.60 | -0.26 | -0.91 |
| 2014 | 0.14 | 1.68 | -0.87 | 1.68 | -0.87 | 0.98 | 0.52 |
| 2015 | 0.16 | 0.83 | -1.44 | 0.83 | -1.44 | -0.54 | -0.99 |
| 2016 | -0.04 | -0.24 | -2.19 | -0.24 | -2.19 | -1.41 | -1.98 |
| 2017 | -0.03 | 1.38 | -1.41 | 1.38 | -1.41 | 0.50 | -0.13 |
| 2018 | -0.38 | -1.09 | -4.03 | -1.09 | -4.03 | -0.34 | -0.94 |
| 2019 | 0.07 | 1.96 | -0.34 | 1.96 | -0.34 | -0.71 | -1.25 |
| 2020 | -0.16 | -1.08 | -2.22 | -1.08 | -2.22 | -0.48 | -0.68 |
| 2021 | -0.06 | -0.07 | -1.67 | -0.07 | -1.67 | -0.87 | -1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 109% of the gross P&L (15% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 1.26% against 1.31%).
- Against the market: long side -1.09% a year (Sharpe -0.32), short side 2.38% (Sharpe 0.68; positive = its names lagged the market); long share -84%. Raw: long 6.63%, short -5.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -113% | -1.48% | -0.51 | 0.38 |
| mid | 124% | 1.62% | 0.58 | 0.35 |
| high | 89% | 1.17% | 0.59 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITEK@2015-02-18 | RCKT | -0.182% | -13.9% | 37 |
| BLUE@2013-06-19 | BLUE | 0.148% | 11.3% | 177 |
| WVE@2015-11-11 | WVE | 0.133% | 10.2% | 94 |
| NYLD@2013-07-17 | CWEN | 0.132% | 10.1% | 317 |
| BCO@2004-01-02 | BCO | -0.126% | -9.6% | 267 |
| TGTX@2013-05-30 | TGTX | -0.126% | -9.6% | 166 |
| ANAC@2010-11-24 | ANAC | -0.114% | -8.7% | 92 |
| GEVA@2011-11-04 | GEVA | 0.112% | 8.6% | 130 |
| AUPH@2014-09-02 | AUPH | -0.109% | -8.4% | 51 |
| TGH@2007-10-10 | TGH | 0.108% | 8.3% | 318 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.01746 | 83.4% | -1.4557% | -11.1% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.01738 | -72.0% | 1.2509% | 9.6% |  |
| 2012-01-03 | XRTX@2004-06-24 | XRTX | -0.23879 | 4.4% | -1.0577% | -8.1% |  |
| 2020-06-17 | KRYS@2017-09-20 | KRYS | 0.09520 | -9.5% | -0.9031% | -6.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00936 | 92.6% | -0.8669% | -6.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00911 | -87.3% | 0.7956% | 6.1% | yes |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | 0.02241 | 33.8% | 0.7575% | 5.8% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | 0.01927 | 38.3% | 0.7387% | 5.6% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | -0.01553 | -46.8% | 0.7273% | 5.6% |  |
| 2020-06-02 | ARNA@2004-01-02 | ARNA | 0.04370 | 16.2% | 0.7087% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.07 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **25,650**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
