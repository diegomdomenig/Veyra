# r2_nw4_overnight_news_gap_drift__ctrl_neg_all_h21

Control for __neg_h21: every name with g <= -1, news or not, held 21, against every other name at 0.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.14 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -742% / 15% / -62% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 30% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.72 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.59% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.09 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.08 |
| residual Sharpe after momentum and reversal | 0.30 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.01 |
| rank IC x 100 | 0.14 | 0.03 |
| IC t-stat | 2.41 | 0.41 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.25 |
| Sharpe, gross, best-net half-life | -0.06 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.18 | **0.30** | 0.05 | -0.08 | 0.07 |
| unsmoothed (h0) | 0.18 | 0.30 | 0.05 | -0.08 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | 0.13 | -0.05 | 0.06 | 0.01 | 0.51 | -0.03 | 0.17 | 0.05 | -0.22 | -0.23 | -0.19 | -0.19 | 0.12 | 0.30 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.72 | 0.18 | -2.39% | 2.39% | 19.0% |
| 2 | -1.56 | -0.20 | -2.16% | 1.64% | 13.0% |
| 5 | -1.28 | -0.16 | -1.79% | 1.31% | 10.4% |
| 10 | -1.05 | -0.12 | -1.49% | 1.07% | 8.5% |
| 20 | -0.85 | -0.11 | -1.26% | 0.85% | 6.7% |
| 40 | -0.65 | -0.07 | -1.03% | 0.67% | 5.3% |
| 60 | -0.56 | -0.06 | -0.94% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.11 | 0.11 | 0.13 | 0.15 | 0.16 | 0.19 | 0.22 | 0.21 | 0.22 | 0.25 | 0.21 | 0.23 | 0.21 | 0.21 | 0.22 | 0.20 | 0.20 | 0.18 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.21 | -2.00 | 0.21 | -2.00 | -0.28 | -0.86 |
| 2013 | 0.55 | 3.72 | 1.59 | 3.72 | 1.59 | 1.43 | 0.84 |
| 2014 | 0.09 | 0.92 | -1.27 | 0.92 | -1.27 | 0.40 | -0.14 |
| 2015 | 0.21 | -0.27 | -2.26 | -0.27 | -2.26 | 1.34 | 0.87 |
| 2016 | 0.06 | -1.58 | -3.67 | -1.58 | -3.67 | -1.52 | -2.00 |
| 2017 | 0.20 | 1.12 | -0.94 | 1.12 | -0.94 | 0.80 | 0.26 |
| 2018 | 0.11 | -0.93 | -2.80 | -0.93 | -2.80 | -0.71 | -1.22 |
| 2019 | 0.03 | -0.81 | -3.08 | -0.81 | -3.08 | -1.23 | -1.80 |
| 2020 | 0.15 | -0.27 | -1.60 | -0.27 | -1.60 | -1.18 | -1.56 |
| 2021 | 0.02 | 0.33 | -1.62 | 0.33 | -1.62 | 1.05 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.18

- Top 1% of name-days: -742% of the gross P&L (15% of the absolute contributions); top 10 names: -62%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.18% against 0.25%).
- Against the market: long side 0.23% a year (Sharpe 0.29), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 85%. Raw: long 8.08%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 204% | 0.50% | 0.59 | 0.33 |
| mid | -101% | -0.25% | -0.27 | 0.34 |
| high | -3% | -0.01% | -0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | -0.055% | -22.1% | 926 |
| CHEF@2011-07-28 | CHEF | -0.038% | -15.2% | 796 |
| AXSM@2015-11-19 | AXSM | -0.035% | -14.1% | 695 |
| BE@2018-07-25 | BE | -0.034% | -13.8% | 547 |
| ITCI@2014-01-31 | ITCI | 0.033% | 13.4% | 1595 |
| WVE@2015-11-11 | WVE | 0.032% | 13.1% | 632 |
| APA@2004-01-02 | APA | -0.031% | -12.4% | 2496 |
| CLVS@2011-11-16 | CLVS | 0.029% | 11.6% | 1913 |
| TMSTw@2014-06-19 | TMST | -0.029% | -11.6% | 1174 |
| MGNX@2013-10-10 | MGNX | -0.028% | -11.4% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00242 | 99.8% | -0.2411% | -9.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00120 | 172.2% | -0.2067% | -8.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00224 | 81.1% | -0.1817% | -7.4% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00225 | -73.5% | 0.1651% | 6.7% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00222 | 72.9% | -0.1617% | -6.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00053 | 295.4% | 0.1556% | 6.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00100 | 151.2% | 0.1506% | 6.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00119 | 124.5% | -0.1479% | -6.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00161 | -87.3% | 0.1405% | 5.7% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00073 | 193.5% | 0.1403% | 5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.12 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **44,452**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
