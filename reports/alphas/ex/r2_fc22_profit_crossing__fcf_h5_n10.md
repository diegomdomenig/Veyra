# r2_fc22_profit_crossing__fcf_h5_n10

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 5 sessions; other universe names 0; no position on sessions with fewer than 10 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.35** |
| Sharpe, gross, unsmoothed | 1.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.37 / 1.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.37 / 1.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 99% / 56% / 5% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 0.74 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0534 / 5.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.41 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -4.24 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 13.8% |
| cost-model cost a year | 14.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 1.70% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.35 | 1.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.35 | 1.25 |
| residual Sharpe after momentum and reversal | 1.37 | 1.26 |
| Sharpe, gross, returns clipped at ±30% | 1.37 | 1.26 |
| rank IC x 100 | 0.32 | 0.19 |
| IC t-stat | 0.74 | 0.58 |
| P&L t-stat, gross, unsmoothed | 3.41 | 3.27 |
| Sharpe, gross, best-net half-life | 1.35 | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.42 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.35 | **1.37** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 1.35 | 1.37 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.02 | -0.02 | -0.03 | -0.01 | 0.02 | 0.01 | 0.01 | 0.07 | 0.04 | -0.00 | -0.01 | 0.00 | 0.02 | 0.01 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.45 | 1.35 | 0.88% | 1.74% | 13.8% |
| 2 | 0.30 | 0.95 | 0.58% | 1.19% | 9.4% |
| 5 | 0.35 | 0.87 | 0.79% | 1.08% | 8.6% |
| 10 | 0.24 | 0.72 | 0.58% | 1.05% | 8.3% |
| 20 | 0.28 | 0.71 | 0.76% | 0.92% | 7.3% |
| 40 | 0.29 | 0.58 | 0.76% | 0.47% | 3.7% |
| 60 | 0.31 | 0.57 | 0.81% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.24 | 0.30 | 0.65 | 0.38 | 0.09 | 0.21 | 0.38 | 0.47 | 0.01 | -0.23 | -0.34 | -0.53 | -0.67 | -0.87 | -1.00 | -0.16 | 0.14 | 0.58 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.48 | 4.25 | 3.11 | 4.25 | 3.11 | 4.25 | 3.11 |
| 2013 | -0.66 | 3.27 | 2.04 | 3.27 | 2.04 | 3.27 | 2.04 |
| 2014 | -0.59 | -0.12 | -1.35 | -0.12 | -1.35 | -0.12 | -1.35 |
| 2015 | -0.93 | 3.12 | 2.16 | 3.12 | 2.16 | 3.12 | 2.16 |
| 2016 | 2.55 | 3.12 | 2.20 | 3.12 | 2.20 | 3.12 | 2.20 |
| 2017 | 0.34 | 3.92 | 2.79 | 3.92 | 2.79 | 3.92 | 2.79 |
| 2018 | 0.39 | 0.35 | -0.49 | 0.35 | -0.49 | 0.35 | -0.49 |
| 2019 | 1.34 | 1.47 | 0.45 | 1.47 | 0.45 | 1.47 | 0.45 |
| 2020 | -0.28 | -0.86 | -1.32 | -0.86 | -1.32 | -0.86 | -1.32 |
| 2021 | -2.03 | -0.77 | -1.50 | -0.77 | -1.50 | -0.77 | -1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.35

- Top 1% of name-days: 99% of the gross P&L (56% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.37 (return a year 2.69% against 2.67%).
- Against the market: long side 0.97% a year (Sharpe 0.64), short side 1.70% (Sharpe 0.96; positive = its names lagged the market); long share 36%. Raw: long 1.93%, short 0.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 2.14% | 1.45 | 0.08 |
| mid | 11% | 0.30% | 0.23 | 0.07 |
| high | 9% | 0.24% | 0.24 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRAY@2004-01-02 | CRAY | 0.150% | 5.6% | 355 |
| REGI@2012-01-19 | REGI | 0.134% | 5.0% | 427 |
| CDLX@2018-02-09 | CDLX | -0.112% | -4.2% | 104 |
| PRO@2007-06-28 | PRO | 0.099% | 3.7% | 147 |
| UMPQ@2004-01-02 | UMPQ | 0.092% | 3.4% | 527 |
| MDCA@2004-01-02 | MDCA | 0.082% | 3.1% | 139 |
| DK@2006-05-04 | DK | -0.082% | -3.1% | 527 |
| GRPN@2011-11-04 | GRPN | -0.081% | -3.0% | 201 |
| CLF@2004-01-02 | CLF | -0.076% | -2.8% | 470 |
| ATI@2004-01-02 | ATI | -0.074% | -2.8% | 527 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-18 | EB@2018-09-20 | EB | -0.03642 | 24.6% | -0.8950% | -3.4% |  |
| 2016-02-19 | LPI@2011-12-15 | LPI | -0.05813 | -13.5% | 0.7849% | 2.9% |  |
| 2021-03-01 | GRPN@2011-11-04 | GRPN | -0.02397 | 32.6% | -0.7804% | -2.9% |  |
| 2020-02-25 | ASIXw@2016-09-15 | ASIX | -0.05572 | -14.0% | 0.7796% | 2.9% |  |
| 2016-02-22 | LPI@2011-12-15 | LPI | -0.05394 | 13.9% | -0.7499% | -2.8% |  |
| 2020-05-18 | DK@2006-05-04 | DK | -0.03399 | 21.5% | -0.7314% | -2.7% |  |
| 2020-03-09 | FTI@2004-01-02 | FTI | 0.02596 | -26.3% | -0.6819% | -2.6% |  |
| 2020-03-10 | GKOS@2015-06-25 | GKOS | -0.04175 | 15.8% | -0.6612% | -2.5% |  |
| 2020-02-25 | CCw@2015-06-19 | CC | 0.05591 | -11.6% | -0.6512% | -2.4% |  |
| 2020-11-09 | CHGO@2004-01-02 | BJRI | 0.02461 | 21.7% | 0.5338% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.12 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **68,980**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
