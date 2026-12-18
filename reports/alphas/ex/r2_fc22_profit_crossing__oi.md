# r2_fc22_profit_crossing__oi

op_income_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|op_income_ttm| / assets[1] / 0.04, 1); held 120 sessions; other universe names 0; no position on sessions with fewer than 30 live events (FC22 c).

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.09** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.21 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.09 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 394% / 37% / 162% |
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.61 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.28 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -1.27% |
| daily turnover | 5.7% |
| cost-model cost a year | 3.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / -0.99% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.09 | -0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.09 | -0.22 |
| residual Sharpe after momentum and reversal | -0.21 | -0.27 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | -0.22 |
| rank IC x 100 | -0.28 | -0.11 |
| IC t-stat | -1.61 | -0.83 |
| P&L t-stat, gross, unsmoothed | -0.28 | -0.67 |
| Sharpe, gross, best-net half-life | -0.09 | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.45 |
| best-net half-life | 0 | 0 |
| style R² | 0.19 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.09 | **-0.21** | 0.26 | -0.05 | 0.15 |
| unsmoothed (h0) | -0.09 | -0.21 | 0.26 | -0.05 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.17 | -0.03 | 0.01 | -0.03 | -0.05 | 0.33 | 0.05 | 0.03 | 0.15 | -0.12 | -0.18 | 0.04 | -0.08 | 0.17 | 0.19 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.09 | -1.27% | 0.72% | 5.7% |
| 2 | -0.42 | -0.15 | -1.31% | 0.58% | 4.6% |
| 5 | -0.46 | -0.22 | -1.45% | 0.52% | 4.1% |
| 10 | -0.48 | -0.24 | -1.48% | 0.48% | 3.8% |
| 20 | -0.52 | -0.29 | -1.57% | 0.44% | 3.5% |
| 40 | -0.57 | -0.34 | -1.67% | 0.41% | 3.2% |
| 60 | -0.59 | -0.37 | -1.70% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.27 | -0.23 | -0.26 | -0.25 | -0.22 | -0.23 | -0.22 | -0.22 | -0.26 | -0.23 | -0.20 | -0.22 | -0.19 | -0.18 | -0.21 | -0.19 | -0.21 | -0.18 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.65 | 0.20 | -0.07 | 0.20 | -0.07 | 0.20 | -0.07 |
| 2013 | -0.55 | -0.91 | -1.33 | -0.91 | -1.33 | -0.91 | -1.33 |
| 2014 | -0.38 | -0.75 | -1.11 | -0.75 | -1.11 | -0.75 | -1.11 |
| 2015 | -0.91 | -0.06 | -0.39 | -0.06 | -0.39 | -0.06 | -0.39 |
| 2016 | 0.12 | -0.67 | -0.96 | -0.67 | -0.96 | -0.67 | -0.96 |
| 2017 | -1.07 | 0.87 | 0.53 | 0.87 | 0.53 | 0.87 | 0.53 |
| 2018 | -0.06 | -0.64 | -0.99 | -0.64 | -0.99 | -0.64 | -0.99 |
| 2019 | -0.53 | -0.24 | -0.53 | -0.24 | -0.53 | -0.24 | -0.53 |
| 2020 | -0.40 | -0.15 | -0.39 | -0.15 | -0.39 | -0.15 | -0.39 |
| 2021 | 1.58 | 1.34 | 0.97 | 1.34 | 0.97 | 1.34 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.09

- Top 1% of name-days: 394% of the gross P&L (37% of the absolute contributions); top 10 names: 162%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.29% against -0.29%).
- Against the market: long side 0.69% a year (Sharpe 0.24), short side -0.99% (Sharpe -0.29; positive = its names lagged the market); long share -227%. Raw: long 8.38%, short -8.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 234% | -0.69% | -0.34 | 0.37 |
| mid | -112% | 0.33% | 0.17 | 0.34 |
| high | -22% | 0.07% | 0.04 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDC@2004-01-05 | PES | -0.136% | 46.2% | 800 |
| SYNA@2004-01-02 | SYNA | -0.133% | 45.0% | 2500 |
| LOCK@2012-10-03 |  | 0.127% | -43.0% | 859 |
| OMI@2004-01-02 | OMI | 0.127% | -42.9% | 2350 |
| ELX@2004-01-02 | ELX | -0.121% | 41.2% | 674 |
| RGS@2004-01-02 | RGS | -0.119% | 40.4% | 2373 |
| DEPO@2004-01-02 | ASRT | -0.113% | 38.5% | 1116 |
| ATI@2004-01-02 | ATI | -0.113% | 38.2% | 2500 |
| RMBS@2004-01-02 | RMBS | 0.110% | -37.4% | 2250 |
| TMSTw@2014-06-19 | TMST | -0.107% | 36.4% | 1174 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01202 | 55.4% | 0.6652% | -22.6% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00936 | 70.5% | -0.6599% | 22.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00671 | 87.0% | -0.5837% | 19.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00505 | 114.4% | -0.5779% | 19.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00660 | 83.0% | -0.5476% | 18.6% |  |
| 2012-01-18 | UEPS@2005-08-03 | UEPS | 0.01606 | 32.7% | 0.5257% | -17.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00584 | 84.2% | -0.4919% | 16.7% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00652 | 75.0% | -0.4889% | 16.6% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.01091 | 43.3% | 0.4728% | -16.1% |  |
| 2016-10-27 | CYH@2004-01-02 | CYH | -0.00934 | -49.7% | 0.4635% | -15.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.23 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **68,021**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
