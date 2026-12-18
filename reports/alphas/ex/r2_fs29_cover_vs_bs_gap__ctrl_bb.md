# r2_fs29_cover_vs_bs_gap__ctrl_bb

Control: the quarter's cash buybacks (untagged = 0) / previous-close market cap, among filers in the 42-session hold (what the same 10-Q's cash-flow statement shows).

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.77 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.42 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 147% / 11% / 48% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.91 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 57% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / -0.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.25 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.36 | 0.18 |
| residual Sharpe after momentum and reversal | 0.77 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.33 |
| rank IC x 100 | 0.11 | 0.46 |
| IC t-stat | 0.91 | 2.94 |
| P&L t-stat, gross, unsmoothed | 1.08 | 0.52 |
| Sharpe, gross, best-net half-life | 0.30 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.43 | **0.77** | -0.19 | -0.06 | 0.21 |
| unsmoothed (h0) | 0.36 | 0.60 | -0.19 | -0.05 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.03 | -0.30 | 0.01 | -0.01 | -0.12 | -0.38 | 0.12 | -0.38 | 0.00 | 0.34 | 0.32 | 0.48 | 0.29 | -0.36 | 0.46 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.36 | -1.30% | 1.91% | 15.2% |
| 2 | -0.48 | 0.35 | -1.08% | 1.62% | 12.8% |
| 5 | -0.33 | 0.43 | -0.71% | 1.37% | 10.9% |
| 10 | -0.13 | 0.43 | -0.25% | 0.84% | 6.6% |
| 20 | -0.06 | 0.25 | -0.12% | 0.34% | 2.7% |
| 40 | -0.03 | 0.27 | -0.05% | 0.31% | 2.5% |
| 60 | 0.01 | 0.30 | 0.01% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.13 | 0.11 | 0.09 | 0.06 | 0.07 | 0.08 | -0.00 | 0.02 | 0.01 | 0.01 | -0.01 | -0.06 | -0.07 | -0.03 | -0.01 | -0.01 | -0.03 | -0.06 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.83 | 0.10 | 0.56 | -0.54 | 0.62 | 0.21 |
| 2013 | 0.62 | 0.60 | -0.32 | 0.90 | -0.40 | 1.57 | 1.08 |
| 2014 | 0.31 | 0.98 | 0.15 | 0.16 | -1.10 | 1.43 | 1.00 |
| 2015 | -0.22 | -0.38 | -0.91 | 0.65 | -0.26 | 0.10 | -0.21 |
| 2016 | 0.89 | 2.54 | 2.02 | 2.88 | 2.05 | 2.45 | 2.16 |
| 2017 | 0.37 | 0.45 | -0.25 | 1.21 | -0.02 | -0.52 | -0.86 |
| 2018 | -0.17 | -0.95 | -1.56 | 0.38 | -0.59 | -1.65 | -1.99 |
| 2019 | -0.50 | 0.18 | -0.35 | -1.28 | -2.23 | 0.00 | -0.28 |
| 2020 | -0.62 | -0.86 | -1.22 | -1.50 | -2.12 | -1.10 | -1.30 |
| 2021 | 0.24 | 2.00 | 1.48 | 0.85 | 0.07 | 1.73 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.43

- Top 1% of name-days: 147% of the gross P&L (11% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.80% against 0.84%).
- Against the market: long side 0.96% a year (Sharpe 0.62), short side -0.14% (Sharpe -0.12; positive = its names lagged the market); long share 117%. Raw: long 8.83%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.25% | 0.27 | 0.33 |
| mid | 47% | 0.39% | 0.36 | 0.35 |
| high | 24% | 0.20% | 0.20 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SYNA@2004-01-02 | SYNA | 0.096% | 11.5% | 2359 |
| AMZN@2004-01-02 | AMZN | -0.078% | -9.3% | 2447 |
| STMP@2004-01-02 |  | 0.073% | 8.7% | 1633 |
| PLCE@2004-01-02 | PLCE | 0.067% | 8.0% | 2266 |
| MANH@2004-01-02 | MANH | 0.064% | 7.6% | 2389 |
| ASPS@2009-08-10 | ASPS | 0.061% | 7.3% | 1935 |
| TSLA@2010-06-29 | TSLA | -0.060% | -7.2% | 2374 |
| LNG@2004-01-02 | LNG | 0.060% | 7.2% | 2129 |
| STX@2004-01-02 | STX | 0.060% | 7.2% | 2314 |
| URI@2004-01-02 | URI | 0.059% | 7.0% | 2388 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00335 | 75.0% | 0.2508% | 3.0% |  |
| 2016-02-12 | COUP@2014-03-07 | QUOT | 0.00636 | 35.4% | 0.2251% | 2.7% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00291 | -72.0% | -0.2094% | -2.5% |  |
| 2013-02-21 | PAY@2005-04-29 | PAY | -0.00446 | -42.8% | 0.1907% | 2.3% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00237 | 74.6% | 0.1764% | 2.1% |  |
| 2016-11-02 | DYN@2012-10-03 | DYN | 0.00523 | -31.5% | -0.1650% | -2.0% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | 0.00340 | 47.5% | 0.1614% | 1.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00284 | 55.7% | 0.1581% | 1.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00138 | 114.4% | -0.1573% | -1.9% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00254 | 59.8% | 0.1520% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 146% of the gross P&L (15% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.93% against 0.86%).
- Against the market: long side 0.84% a year (Sharpe 0.40), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 100%. Raw: long 8.73%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.30% | 0.25 | 0.32 |
| mid | 5% | 0.04% | 0.03 | 0.34 |
| high | 60% | 0.52% | 0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLI@2004-01-02 | BIG | 0.140% | 16.4% | 1680 |
| SYNA@2004-01-02 | SYNA | 0.125% | 14.6% | 1678 |
| URI@2004-01-02 | URI | 0.112% | 13.1% | 1638 |
| MIK@2014-06-27 |  | -0.104% | -12.2% | 868 |
| CREE@2004-01-02 | WOLF | -0.103% | -12.0% | 1497 |
| DBRN@2004-01-02 | ASNA | 0.102% | 11.9% | 854 |
| RH@2012-11-02 | RH | 0.080% | 9.3% | 1355 |
| VRA@2010-10-21 | VRA | -0.079% | -9.2% | 1016 |
| FLEX@2004-01-02 | FLEX | 0.074% | 8.6% | 1677 |
| CTRN@2005-05-18 | CTRN | 0.073% | 8.5% | 1609 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-07-17 | APPY@2007-08-28 | RIOT | 0.01123 | 37.6% | 0.4225% | 4.9% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.01690 | 24.9% | 0.4213% | 4.9% |  |
| 2020-07-29 | LTD@2004-01-02 | LB | -0.01151 | 35.4% | -0.4070% | -4.8% |  |
| 2021-01-27 | BLI@2004-01-02 | BIG | 0.02030 | 19.9% | 0.4033% | 4.7% |  |
| 2014-10-22 | CREE@2004-01-02 | CREE | 0.02274 | -17.7% | -0.4026% | -4.7% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | -0.00909 | 40.2% | -0.3655% | -4.3% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.01088 | -32.9% | 0.3577% | 4.2% |  |
| 2016-01-29 | COHR@2004-01-02 | COHR | 0.01496 | 23.6% | 0.3523% | 4.1% |  |
| 2015-01-14 | XON@2013-08-08 | XON | -0.01037 | 31.5% | -0.3265% | -3.8% |  |
| 2016-01-11 | TMSTw@2014-06-19 | TMST | 0.00753 | -41.2% | -0.3097% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.03 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **12,140**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
