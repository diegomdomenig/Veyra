# r2_nw7_large_move_no_news_reversal__listonly_vsall_h21

Variant b against the market: LIST-only no-news moves (|z[k]| >= 2.5), minus z[k] decayed over 21 sessions, every other name at 0.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.72 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.81 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 32% / 7% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0060 / 1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.23 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 1.28% |
| daily turnover | 5.4% |
| cost-model cost a year | 2.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.44% / 2.61% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.77 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.38 | 0.26 |
| residual Sharpe after momentum and reversal | 0.72 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.81 |
| rank IC x 100 | -0.06 | 0.24 |
| IC t-stat | -0.30 | 1.47 |
| P&L t-stat, gross, unsmoothed | 1.23 | 0.91 |
| Sharpe, gross, best-net half-life | 0.78 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.51 |
| best-net half-life | 20 | 20 |
| style R² | 0.06 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.78 | **0.72** | -0.08 | 0.12 | 0.04 |
| unsmoothed (h0) | 0.38 | 0.15 | 0.00 | 0.31 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.08 | -0.05 | -0.02 | 0.01 | 0.03 | -0.13 | -0.16 | -0.02 | -0.10 | 0.05 | 0.11 | 0.13 | 0.08 | -0.01 | 0.06 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.38 | -0.78% | 2.05% | 16.3% |
| 2 | -0.05 | 0.37 | -0.19% | 1.41% | 11.2% |
| 5 | 0.12 | 0.49 | 0.42% | 1.12% | 8.9% |
| 10 | 0.40 | 0.75 | 1.29% | 0.90% | 7.1% |
| 20 | 0.46 | 0.78 | 1.28% | 0.68% | 5.4% |
| 40 | 0.18 | 0.49 | 0.42% | 0.50% | 4.0% |
| 60 | -0.04 | 0.27 | -0.08% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.19 | -0.13 | -0.15 | -0.04 | -0.11 | -0.16 | -0.16 | -0.22 | -0.24 | -0.22 | -0.15 | -0.17 | -0.22 | -0.08 | -0.09 | -0.09 | -0.10 | -0.07 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.47 | 1.05 | 0.70 | 0.16 | -0.79 | 1.05 | 0.70 |
| 2013 | -1.41 | 0.44 | 0.19 | 1.10 | 0.37 | 0.44 | 0.19 |
| 2014 | -1.49 | 0.39 | 0.07 | 0.47 | -0.05 | 0.39 | 0.07 |
| 2015 | -0.19 | 0.62 | 0.32 | -0.70 | -1.22 | 0.62 | 0.32 |
| 2016 | -0.28 | 1.03 | 0.65 | 0.35 | -0.24 | 1.03 | 0.65 |
| 2017 | 0.46 | 0.01 | -0.37 | -1.29 | -1.91 | 0.01 | -0.37 |
| 2018 | 0.46 | 0.68 | 0.28 | 1.62 | 0.85 | 0.68 | 0.28 |
| 2019 | 0.43 | 1.85 | 1.54 | 1.27 | 0.76 | 1.85 | 1.54 |
| 2020 | 0.95 | 1.61 | 1.28 | 0.75 | 0.24 | 1.61 | 1.28 |
| 2021 | -0.31 | 0.18 | -0.11 | 0.16 | -0.33 | 0.18 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.78

- Top 1% of name-days: 16% of the gross P&L (32% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.14% against 2.19%).
- Against the market: long side -0.44% a year (Sharpe -0.18), short side 2.61% (Sharpe 1.09; positive = its names lagged the market); long share -20%. Raw: long 6.83%, short -4.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.95% | 0.57 | 0.29 |
| mid | 42% | 0.92% | 0.49 | 0.31 |
| high | 15% | 0.32% | 0.21 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.149% | 6.8% | 1577 |
| NLNK@2011-11-11 | NLNK | -0.145% | -6.6% | 962 |
| X@2004-01-02 | X | -0.131% | -6.0% | 2388 |
| GERN@2004-01-02 | GERN | 0.115% | 5.2% | 80 |
| GME@2004-01-02 | GME | -0.110% | -5.0% | 2156 |
| SA@2004-04-20 | SA | 0.103% | 4.7% | 2263 |
| CDIS@2004-01-02 | HLX | 0.083% | 3.8% | 1832 |
| OCZ@2010-04-23 | OCZ | 0.082% | 3.7% | 158 |
| ESPR@2013-06-26 | ESPR | -0.082% | -3.7% | 1699 |
| ARIA@2004-01-02 |  | 0.081% | 3.7% | 1116 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00764 | 193.5% | 1.4774% | 6.7% |  |
| 2015-07-23 | FTK@2005-07-27 | FTK | -0.02128 | 37.9% | -0.8068% | -3.7% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01125 | -62.9% | 0.7079% | 3.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00712 | 95.9% | 0.6828% | 3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00384 | 170.8% | 0.6554% | 3.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00727 | -85.4% | -0.6204% | -2.8% | yes |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00517 | 109.7% | -0.5676% | -2.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00603 | 92.4% | -0.5574% | -2.5% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.01141 | -48.4% | 0.5526% | 2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00404 | 134.8% | -0.5448% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: -6% of the gross P&L (48% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.53% against 1.46%).
- Against the market: long side -1.04% a year (Sharpe -0.33), short side 2.49% (Sharpe 0.80; positive = its names lagged the market); long share -72%. Raw: long 3.92%, short -2.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.16% | 0.07 | 0.23 |
| mid | 57% | 0.83% | 0.34 | 0.24 |
| high | 32% | 0.47% | 0.23 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.255% | 17.5% | 1394 |
| VNDA@2006-04-12 | VNDA | 0.215% | 14.7% | 1657 |
| AMC@2013-12-18 | AMC | -0.205% | -14.1% | 1291 |
| MVIS@2004-01-02 | MVIS | -0.154% | -10.5% | 227 |
| I@2013-04-18 | I | -0.154% | -10.5% | 372 |
| CRC@2014-12-01 | CRC | 0.145% | 9.9% | 869 |
| BETR@2015-08-05 |  | -0.133% | -9.1% | 340 |
| KOS@2011-05-11 | KOS | 0.132% | 9.0% | 1367 |
| ASPS@2009-08-10 | ASPS | 0.130% | 8.9% | 1574 |
| OMER@2009-10-08 | OMER | 0.126% | 8.6% | 1457 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00889 | 193.5% | 1.7208% | 11.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01488 | 95.9% | 1.4276% | 9.8% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.01596 | 71.6% | -1.1425% | -7.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01137 | 95.2% | -1.0828% | -7.4% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.02090 | 50.6% | 1.0568% | 7.3% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.02001 | 47.1% | -0.9432% | -6.5% |  |
| 2016-01-22 | GLNG@2004-01-02 | GLNG | 0.01645 | 50.7% | 0.8336% | 5.7% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.01311 | -60.9% | -0.7981% | -5.5% |  |
| 2016-01-07 | DVAX@2004-02-19 | DVAX | 0.01938 | 40.2% | 0.7797% | 5.4% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.01546 | -50.2% | -0.7758% | -5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.04 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **54,924**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
