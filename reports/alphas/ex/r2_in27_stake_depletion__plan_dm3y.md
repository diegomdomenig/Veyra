# r2_in27_stake_depletion__plan_dm3y

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; numerator: 10b5-1 plan sales only; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.45 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.00 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 564% / 13% / 10% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.81 |
| IC t-stat (Newey-West, 10 lags) | -2.62 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 40% |
| event IC (scored names only), mean / t-stat | -0.0019 / -2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -0.67% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.28 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.10 | 0.26 |
| residual Sharpe after momentum and reversal | 0.45 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | -0.00 | 0.20 |
| rank IC x 100 | -0.16 | -0.11 |
| IC t-stat | -2.62 | -1.64 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.84 |
| Sharpe, gross, best-net half-life | 0.12 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.00 |
| best-net half-life | 40 | 40 |
| style R² | 0.44 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.12 | **0.45** | -0.20 | -0.01 | 0.36 |
| unsmoothed (h0) | 0.10 | 0.48 | -0.21 | -0.01 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.02 | -0.23 | 0.07 | -0.03 | -0.05 | -0.60 | 0.03 | -0.42 | 0.03 | 0.25 | 0.29 | 0.25 | 0.28 | -0.27 | 0.44 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.10 | -0.50% | 0.40% | 3.2% |
| 2 | -0.27 | 0.12 | -0.40% | 0.33% | 2.6% |
| 5 | -0.26 | 0.11 | -0.38% | 0.30% | 2.4% |
| 10 | -0.25 | 0.11 | -0.38% | 0.29% | 2.3% |
| 20 | -0.24 | 0.12 | -0.35% | 0.28% | 2.2% |
| 40 | -0.22 | 0.12 | -0.34% | 0.27% | 2.1% |
| 60 | -0.25 | 0.09 | -0.37% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.16 | -0.15 | -0.16 | -0.16 | -0.16 | -0.16 | -0.16 | -0.16 | -0.16 | -0.16 | -0.15 | -0.16 | -0.16 | -0.16 | -0.16 | -0.15 | -0.15 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 1.44 | 0.97 | 1.01 | 0.45 | 1.44 | 0.97 |
| 2013 | 0.10 | -0.59 | -1.04 | 0.05 | -0.54 | -0.59 | -1.04 |
| 2014 | -0.39 | -1.64 | -2.08 | -2.01 | -2.61 | -1.64 | -2.08 |
| 2015 | -0.28 | -0.68 | -0.98 | -0.64 | -1.03 | -0.68 | -0.98 |
| 2016 | 0.06 | 1.39 | 1.03 | 1.58 | 1.06 | 1.39 | 1.03 |
| 2017 | -0.36 | -0.60 | -0.98 | -0.67 | -1.17 | -0.60 | -0.98 |
| 2018 | -0.15 | 0.11 | -0.21 | 0.34 | -0.09 | 0.11 | -0.21 |
| 2019 | -0.15 | 0.34 | 0.03 | 0.26 | -0.13 | 0.34 | 0.03 |
| 2020 | -0.18 | 0.05 | -0.26 | 0.50 | 0.15 | 0.05 | -0.26 |
| 2021 | -0.13 | 1.05 | 0.74 | 0.23 | -0.19 | 1.05 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.12

- Top 1% of name-days: 564% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.00% against 0.18%).
- Against the market: long side 0.85% a year (Sharpe 0.92), short side -0.67% (Sharpe -0.46; positive = its names lagged the market); long share 456%. Raw: long 8.71%, short -8.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.13% | 0.16 | 0.30 |
| mid | -194% | -0.35% | -0.37 | 0.33 |
| high | 222% | 0.40% | 0.50 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.049% | 27.3% | 2285 |
| EHTH@2006-10-13 | EHTH | -0.041% | -22.7% | 1824 |
| WLL@2004-01-02 | WLL | 0.041% | 22.5% | 2077 |
| CVNA@2017-04-28 | CVNA | -0.040% | -22.2% | 695 |
| RH@2012-11-02 | RH | 0.039% | 21.7% | 1823 |
| PTCT@2013-06-20 | PTCT | 0.039% | 21.3% | 1666 |
| UARM@2005-11-18 | UA | -0.035% | -19.3% | 1490 |
| CHGG@2013-11-13 | CHGG | -0.035% | -19.2% | 1133 |
| EXAS@2004-01-02 | EXAS | 0.033% | 18.4% | 2517 |
| EXEL@2004-01-02 | EXEL | -0.033% | -18.2% | 1659 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00095 | 230.9% | 0.2192% | 12.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00117 | 168.1% | -0.1975% | -11.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00099 | 171.6% | 0.1696% | 9.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00141 | 120.1% | 0.1692% | 9.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00111 | 130.0% | 0.1443% | 8.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00095 | 140.1% | -0.1335% | -7.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00138 | 96.0% | 0.1324% | 7.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00151 | 84.4% | 0.1271% | 7.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00144 | -86.4% | 0.1243% | 6.9% | yes |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00142 | -82.8% | 0.1177% | 6.5% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: 526% of the gross P&L (12% of the absolute contributions); top 10 names: 103%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.00% against 0.15%).
- Against the market: long side 0.72% a year (Sharpe 0.76), short side -0.56% (Sharpe -0.38; positive = its names lagged the market); long share 441%. Raw: long 8.59%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 102% | 0.16% | 0.21 | 0.30 |
| mid | -267% | -0.41% | -0.45 | 0.33 |
| high | 266% | 0.41% | 0.52 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | -0.051% | -33.3% | 1824 |
| GME@2004-01-02 | GME | 0.048% | 31.2% | 2285 |
| AVM@2004-01-02 |  | 0.044% | 28.8% | 2244 |
| MGNX@2013-10-10 | MGNX | 0.041% | 27.1% | 1588 |
| PTCT@2013-06-20 | PTCT | 0.039% | 25.3% | 1666 |
| CVNA@2017-04-28 | CVNA | -0.038% | -24.9% | 695 |
| RH@2012-11-02 | RH | 0.036% | 23.7% | 1823 |
| EXAS@2004-01-02 | EXAS | 0.034% | 22.3% | 2517 |
| WLL@2004-01-02 | WLL | 0.033% | 21.6% | 2077 |
| DXCM@2005-04-14 | DXCM | -0.029% | -19.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00115 | 168.1% | -0.1934% | -12.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 230.9% | 0.1841% | 12.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00096 | 170.8% | -0.1636% | -10.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00134 | 120.1% | 0.1614% | 10.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00118 | 130.4% | 0.1537% | 10.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1447% | 9.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00102 | 130.0% | 0.1328% | 8.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00089 | 140.1% | -0.1245% | -8.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00125 | 97.6% | 0.1222% | 8.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00137 | -86.4% | 0.1185% | 7.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.41 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **64,668**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
