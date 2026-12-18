# r2_ow1_skill_trade_follow__tb_rk

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, robust skill (mean centred percentile of RT per quarter).

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.23 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.09 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 18% / -35% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.39 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 2.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / 0.18% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.13 |
| residual Sharpe after momentum and reversal | 0.23 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | -0.00 |
| rank IC x 100 | 0.11 | 0.10 |
| IC t-stat | 2.39 | 1.94 |
| P&L t-stat, gross, unsmoothed | 0.70 | 0.40 |
| Sharpe, gross, best-net half-life | 0.04 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.23** | -0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.21 | 0.23 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | -0.05 | 0.02 | 0.02 | 0.02 | 0.04 | -0.06 | -0.04 | 0.05 | -0.04 | 0.04 | 0.04 | 0.03 | -0.03 | 0.02 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.21 | -0.82% | 0.89% | 7.0% |
| 2 | -0.50 | 0.13 | -0.73% | 0.67% | 5.3% |
| 5 | -0.50 | 0.06 | -0.74% | 0.57% | 4.6% |
| 10 | -0.55 | -0.04 | -0.82% | 0.51% | 4.1% |
| 20 | -0.58 | -0.10 | -0.85% | 0.45% | 3.6% |
| 40 | -0.48 | -0.05 | -0.72% | 0.40% | 3.2% |
| 60 | -0.37 | 0.04 | -0.56% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.08 | 0.09 | 0.09 | 0.08 | 0.09 | 0.10 | 0.08 | 0.09 | 0.08 | 0.09 | 0.08 | 0.07 | 0.05 | 0.03 | 0.02 | 0.03 | 0.04 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.13 | -1.05 | -0.13 | -1.05 | 0.77 | 0.29 |
| 2013 | 0.18 | 2.00 | 1.08 | 2.00 | 1.08 | 1.64 | 1.21 |
| 2014 | 0.20 | -0.01 | -0.90 | -0.01 | -0.90 | -0.83 | -1.33 |
| 2015 | 0.15 | -0.98 | -1.80 | -0.98 | -1.80 | 0.26 | -0.19 |
| 2016 | 0.19 | -0.25 | -0.98 | -0.25 | -0.98 | 0.87 | 0.47 |
| 2017 | -0.06 | 0.24 | -0.60 | 0.24 | -0.60 | 0.43 | -0.01 |
| 2018 | 0.20 | 1.70 | 0.87 | 1.70 | 0.87 | -0.10 | -0.53 |
| 2019 | 0.19 | -0.24 | -0.92 | -0.24 | -0.92 | -0.24 | -0.62 |
| 2020 | 0.02 | 0.18 | -0.45 | 0.18 | -0.45 | -0.06 | -0.42 |
| 2021 | 0.30 | 0.03 | -0.65 | 0.03 | -0.65 | -1.83 | -2.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: -35% of the gross P&L (18% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.12% against 0.31%).
- Against the market: long side 0.07% a year (Sharpe 0.05), short side 0.22% (Sharpe 0.15; positive = its names lagged the market); long share 24%. Raw: long 7.93%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.07% | -0.07 | 0.33 |
| mid | 76% | 0.24% | 0.25 | 0.37 |
| high | 46% | 0.14% | 0.18 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSIQ@2006-11-09 | CSIQ | -0.056% | -18.0% | 2142 |
| IRTC@2016-10-20 | IRTC | -0.051% | -16.3% | 1048 |
| PRTA@2012-12-21 | PRTA | -0.047% | -14.9% | 1911 |
| GPAC@2015-10-29 | PRPL | -0.046% | -14.8% | 442 |
| HZNP@2011-07-28 | HZNP | 0.046% | 14.8% | 2016 |
| NNBR@2004-02-06 | NNBR | 0.046% | 14.8% | 1153 |
| LJPC@2004-01-02 | LJPC | -0.046% | -14.6% | 652 |
| INSM@2004-01-02 | INSM | 0.044% | 14.1% | 2055 |
| TROX@2012-06-18 | TROX | -0.044% | -14.0% | 1658 |
| ALLK@2018-07-19 | ALLK | 0.044% | 14.0% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00246 | 110.5% | 0.2721% | 8.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00241 | 112.4% | 0.2705% | 8.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00260 | 92.8% | 0.2415% | 7.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00259 | 92.5% | -0.2397% | -7.6% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00244 | -91.8% | -0.2236% | -7.1% | yes |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00255 | -87.3% | 0.2224% | 7.1% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00246 | 87.3% | 0.2147% | 6.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00251 | 85.3% | 0.2140% | 6.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00216 | 95.9% | 0.2075% | 6.6% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00275 | -74.4% | -0.2041% | -6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.14 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **17,684**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
