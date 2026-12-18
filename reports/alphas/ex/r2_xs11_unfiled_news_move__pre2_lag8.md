# r2_xs11_unfiled_news_move__pre2_lag8

As __pre2 but decided at k+8: no 8-K from k-2 through k+7, held 10 from k+8.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 13% / 13% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.74 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 1.70% |
| daily turnover | 10.0% |
| cost-model cost a year | 5.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.06% / 4.27% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.71 |
| residual Sharpe after momentum and reversal | 0.79 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.66 |
| rank IC x 100 | 0.09 | 0.05 |
| IC t-stat | 1.76 | 0.87 |
| P&L t-stat, gross, unsmoothed | 2.74 | 2.36 |
| Sharpe, gross, best-net half-life | 0.60 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.35 |
| best-net half-life | 10 | 20 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.79** | -0.13 | 0.08 | 0.01 |
| unsmoothed (h0) | 0.79 | 0.79 | -0.13 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | 0.03 | -0.04 | 0.00 | 0.01 | -0.10 | 0.00 | -0.05 | -0.06 | 0.06 | 0.06 | 0.02 | 0.05 | -0.01 | 0.02 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.79 | 0.77% | 5.12% | 40.7% |
| 2 | 0.25 | 0.63 | 1.91% | 2.82% | 22.4% |
| 5 | 0.15 | 0.47 | 0.98% | 1.91% | 15.2% |
| 10 | 0.32 | 0.60 | 1.70% | 1.26% | 10.0% |
| 20 | 0.25 | 0.51 | 1.03% | 0.82% | 6.5% |
| 40 | 0.12 | 0.36 | 0.42% | 0.59% | 4.7% |
| 60 | 0.08 | 0.31 | 0.25% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.07 | 0.03 | 0.07 | -0.01 | 0.01 | 0.03 | 0.04 | 0.08 | 0.00 | 0.07 | 0.10 | 0.04 | 0.05 | 0.02 | -0.00 | -0.01 | 0.03 | 0.00 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.14 | -0.77 | 0.14 | -0.77 | -0.05 | -0.37 |
| 2013 | -0.15 | 0.43 | -0.57 | 0.43 | -0.57 | 0.20 | -0.18 |
| 2014 | 0.19 | 0.57 | -0.33 | 0.57 | -0.33 | 0.52 | 0.13 |
| 2015 | -0.08 | 0.08 | -0.75 | 0.08 | -0.75 | 0.56 | 0.20 |
| 2016 | 0.25 | 1.29 | 0.71 | 1.29 | 0.71 | 1.97 | 1.72 |
| 2017 | 0.00 | -0.33 | -1.06 | -0.33 | -1.06 | -0.60 | -0.87 |
| 2018 | 0.20 | 0.96 | 0.33 | 0.96 | 0.33 | 1.97 | 1.72 |
| 2019 | 0.34 | 1.84 | 1.37 | 1.84 | 1.37 | 0.24 | -0.00 |
| 2020 | 0.14 | 1.77 | 1.34 | 1.77 | 1.34 | 0.66 | 0.47 |
| 2021 | 0.16 | 1.06 | 0.44 | 1.06 | 0.44 | 0.25 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 56% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 5.51% against 6.07%).
- Against the market: long side 1.82% a year (Sharpe 0.29), short side 4.17% (Sharpe 0.70; positive = its names lagged the market); long share 30%. Raw: long 6.10%, short -0.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 2.30% | 0.52 | 0.12 |
| mid | 6% | 0.38% | 0.08 | 0.20 |
| high | 56% | 3.38% | 0.66 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RIMM@2004-01-02 | BB | -0.656% | -10.8% | 242 |
| ALNY@2004-05-28 | ALNY | 0.495% | 8.2% | 182 |
| EBIX@2004-01-02 | EBIX | 0.461% | 7.6% | 60 |
| DISH@2004-01-02 | DISH | 0.420% | 6.9% | 157 |
| MYL@2004-01-02 | MYL | 0.409% | 6.7% | 167 |
| SSYS@2004-01-02 | SSYS | -0.365% | -6.0% | 116 |
| SNCR@2006-06-15 | SNCR | 0.360% | 5.9% | 20 |
| SDRL@2010-04-15 | SDRL | -0.347% | -5.7% | 39 |
| MDRX@2004-01-02 | MDRX | -0.339% | -5.6% | 43 |
| IPXL@2004-01-02 | IPXL | 0.331% | 5.5% | 60 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-02 | XENT@2014-07-24 | XENT | -0.08013 | -43.2% | 3.4613% | 5.7% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.05759 | 58.5% | 3.3676% | 5.6% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | -0.07847 | -39.9% | 3.1300% | 5.2% |  |
| 2016-11-03 | PTCT@2013-06-20 | PTCT | 0.08339 | -33.0% | -2.7486% | -4.5% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.06297 | 43.1% | 2.7121% | 4.5% |  |
| 2014-11-26 | SDRL@2010-04-15 | SDRL | 0.11547 | -22.8% | -2.6316% | -4.3% |  |
| 2020-09-23 | ACB@2018-10-23 | ACB | 0.08351 | -29.4% | -2.4528% | -4.0% |  |
| 2017-10-06 | SNCR@2006-06-15 | SNCR | 0.07659 | 32.0% | 2.4504% | 4.0% |  |
| 2016-11-04 | PTCT@2013-06-20 | PTCT | 0.12418 | 19.3% | 2.4007% | 4.0% |  |
| 2015-04-30 | GEB@2004-01-02 | INO | 0.12728 | -17.2% | -2.1839% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.07 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **17,488**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
