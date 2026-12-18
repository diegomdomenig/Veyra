# r2_ow46_press_levered_hf__g1_pos_w21

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; __g1_pos, w = 21.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 17% / 5% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 3.04 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.33 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.76 |
| residual Sharpe after momentum and reversal | 0.92 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.73 |
| rank IC x 100 | 0.29 | 0.26 |
| IC t-stat | 3.04 | 2.25 |
| P&L t-stat, gross, unsmoothed | 3.01 | 2.46 |
| Sharpe, gross, best-net half-life | 0.62 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.92** | 0.09 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.94 | 0.92 | 0.09 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.02 | 0.24 | 0.02 | -0.05 | 0.20 | 0.46 | -0.08 | 0.35 | 0.03 | -0.38 | -0.31 | -0.43 | -0.31 | 0.34 | 0.46 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | 0.94 | -3.36% | 5.47% | 43.4% |
| 2 | -0.32 | 0.63 | -0.86% | 2.31% | 18.3% |
| 5 | -0.29 | 0.40 | -0.72% | 1.48% | 11.8% |
| 10 | -0.17 | 0.38 | -0.41% | 1.07% | 8.5% |
| 20 | 0.03 | 0.47 | 0.08% | 0.79% | 6.3% |
| 40 | 0.23 | 0.57 | 0.56% | 0.60% | 4.8% |
| 60 | 0.31 | 0.62 | 0.79% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.19 | 0.13 | 0.12 | 0.04 | 0.02 | 0.04 | 0.01 | 0.02 | -0.03 | -0.12 | -0.01 | -0.01 | 0.01 | -0.06 | -0.01 | 0.10 | 0.13 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 2.38 | -2.00 | 2.38 | -2.00 | 1.15 | 0.57 |
| 2013 | -0.33 | -0.42 | -4.30 | -0.42 | -4.30 | 0.11 | -0.41 |
| 2014 | 0.60 | 2.97 | -0.17 | 2.97 | -0.17 | 1.86 | 1.45 |
| 2015 | 0.62 | 0.87 | -1.27 | 0.87 | -1.27 | 0.93 | 0.71 |
| 2016 | 0.22 | -0.19 | -2.72 | -0.19 | -2.72 | -1.73 | -2.06 |
| 2017 | 0.15 | 1.46 | -1.16 | 1.46 | -1.16 | 0.95 | 0.56 |
| 2018 | 0.43 | 1.14 | -2.08 | 1.14 | -2.08 | 0.92 | 0.60 |
| 2019 | 0.38 | 0.63 | -2.12 | 0.63 | -2.12 | 0.81 | 0.42 |
| 2020 | 0.06 | 0.28 | -0.77 | 0.28 | -0.77 | 1.19 | 1.00 |
| 2021 | 0.52 | 2.59 | 0.09 | 2.59 | 0.09 | 0.18 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 73% of the gross P&L (17% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.22% against 2.36%).
- Against the market: long side 1.63% a year (Sharpe 0.68), short side 0.73% (Sharpe 0.50; positive = its names lagged the market); long share 69%. Raw: long 8.69%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.52% | 0.39 | 0.36 |
| mid | 59% | 1.40% | 1.06 | 0.34 |
| high | 19% | 0.44% | 0.38 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPET@2004-01-02 | TELL | -0.079% | -3.3% | 511 |
| SOLR@2008-07-24 |  | -0.076% | -3.2% | 495 |
| AXSM@2015-11-19 | AXSM | 0.073% | 3.1% | 672 |
| TRGP@2010-12-07 | TRGP | 0.071% | 3.0% | 2498 |
| OMER@2009-10-08 | OMER | -0.070% | -3.0% | 1713 |
| RUN@2015-08-05 | RUN | 0.069% | 2.9% | 1276 |
| SNTA@2007-02-06 | MDGL | 0.066% | 2.8% | 1295 |
| AVM@2004-01-02 |  | 0.060% | 2.5% | 2213 |
| PCG@2004-01-02 | PCG | -0.058% | -2.5% | 2498 |
| INSM@2004-01-02 | INSM | 0.058% | 2.5% | 2023 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00607 | 108.0% | 0.6555% | 2.8% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.01100 | -55.0% | -0.6052% | -2.6% |  |
| 2020-03-19 | NTRA@2015-07-02 | NTRA | 0.01065 | 40.0% | 0.4256% | 1.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00419 | 84.2% | 0.3529% | 1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00197 | 172.2% | 0.3385% | 1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00219 | 151.2% | 0.3307% | 1.4% |  |
| 2013-06-24 | KEYN@2004-01-02 | KEYN | 0.00629 | 46.7% | 0.2940% | 1.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00368 | 71.9% | 0.2645% | 1.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00249 | 101.1% | 0.2515% | 1.1% |  |
| 2021-12-21 | CTMX@2015-10-08 | CTMX | 0.00616 | -40.0% | -0.2464% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.32 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **42,884**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
