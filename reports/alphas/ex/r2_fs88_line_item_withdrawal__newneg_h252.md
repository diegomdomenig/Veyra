# r2_fs88_line_item_withdrawal__newneg_h252

As __newneg, new lines of the last 252 sessions (10-Ks after two absent 10-Ks, for the look-back cap).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.79 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -73% / 17% / -16% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -1.94 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / 1.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.82 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.77 | 0.79 |
| residual Sharpe after momentum and reversal | 0.79 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 1.00 |
| rank IC x 100 | -0.31 | -0.12 |
| IC t-stat | -1.94 | -0.83 |
| P&L t-stat, gross, unsmoothed | 2.31 | 2.39 |
| Sharpe, gross, best-net half-life | 0.78 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.78 | **0.79** | 0.02 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.77 | 0.81 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.03 | -0.05 | 0.03 | -0.00 | -0.11 | 0.10 | 0.01 | 0.08 | 0.06 | -0.05 | -0.05 | 0.03 | -0.06 | -0.10 | 0.05 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.40 | 0.77 | 0.53% | 0.29% | 2.3% |
| 2 | 0.39 | 0.74 | 0.52% | 0.26% | 2.1% |
| 5 | 0.41 | 0.75 | 0.55% | 0.25% | 2.0% |
| 10 | 0.42 | 0.75 | 0.56% | 0.25% | 2.0% |
| 20 | 0.44 | 0.77 | 0.58% | 0.24% | 1.9% |
| 40 | 0.46 | 0.78 | 0.60% | 0.23% | 1.9% |
| 60 | 0.46 | 0.78 | 0.60% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.33 | -0.32 | -0.34 | -0.34 | -0.33 | -0.32 | -0.31 | -0.31 | -0.32 | -0.32 | -0.30 | -0.29 | -0.28 | -0.28 | -0.27 | -0.24 | -0.24 | -0.25 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.30 | 1.73 | 1.28 | 2.02 | 1.41 | 1.73 | 1.28 |
| 2015 | -0.42 | 1.87 | 1.47 | 1.84 | 1.37 | 1.96 | 1.57 |
| 2016 | -0.55 | 0.08 | -0.32 | 0.55 | 0.11 | -0.08 | -0.48 |
| 2017 | 0.10 | 0.20 | -0.12 | 0.05 | -0.35 | 0.10 | -0.22 |
| 2018 | -0.05 | 1.85 | 1.48 | 1.43 | 1.04 | 2.01 | 1.64 |
| 2019 | -0.14 | -0.46 | -0.83 | -0.99 | -1.40 | -0.35 | -0.72 |
| 2020 | -0.19 | 0.89 | 0.54 | 0.83 | 0.47 | 0.83 | 0.47 |
| 2021 | -0.96 | 1.07 | 0.75 | 1.51 | 1.13 | 1.03 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.78

- Top 1% of name-days: -73% of the gross P&L (17% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.18% against 1.03%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side 1.05% (Sharpe 0.77; positive = its names lagged the market); long share -1%. Raw: long 5.61%, short -4.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 0.72% | 0.78 | 0.25 |
| mid | 12% | 0.13% | 0.13 | 0.27 |
| high | 18% | 0.19% | 0.27 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRX@2004-01-02 |  | -0.071% | -6.8% | 124 |
| PTCT@2013-06-20 | PTCT | -0.070% | -6.8% | 1826 |
| STRP@2013-08-01 |  | -0.068% | -6.5% | 565 |
| TSRO@2012-06-28 |  | -0.064% | -6.2% | 1257 |
| AEGR@2010-10-22 | AEGR | 0.055% | 5.3% | 543 |
| ENPH@2012-03-30 | ENPH | -0.054% | -5.2% | 989 |
| KERX@2004-01-02 | KERX | 0.054% | 5.2% | 757 |
| ESPR@2013-06-26 | ESPR | 0.049% | 4.8% | 1762 |
| SNX@2004-01-02 | SNX | -0.045% | -4.4% | 1992 |
| AGS@2018-01-26 | AGS | 0.045% | 4.4% | 253 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-18 | FRX@2004-01-02 | FRX | -0.01904 | 27.5% | -0.5240% | -5.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00266 | 151.2% | -0.4018% | -3.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00209 | 168.1% | -0.3517% | -3.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00257 | 130.0% | -0.3342% | -3.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00266 | 120.1% | -0.3199% | -3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00185 | 171.6% | -0.3178% | -3.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00310 | 92.5% | -0.2867% | -2.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00265 | 108.0% | -0.2866% | -2.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00285 | 84.4% | -0.2406% | -2.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00202 | 112.2% | -0.2269% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: -85% of the gross P&L (18% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.17% against 1.02%).
- Against the market: long side -0.09% a year (Sharpe -0.11), short side 1.11% (Sharpe 0.78; positive = its names lagged the market); long share -9%. Raw: long 5.53%, short -4.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.79% | 0.87 | 0.25 |
| mid | -2% | -0.02% | -0.02 | 0.27 |
| high | 24% | 0.25% | 0.36 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.080% | -7.8% | 1826 |
| TSRO@2012-06-28 |  | -0.079% | -7.8% | 1257 |
| FRX@2004-01-02 |  | -0.072% | -7.1% | 124 |
| KERX@2004-01-02 | KERX | 0.062% | 6.1% | 757 |
| BWS@2004-01-02 | CAL | -0.055% | -5.4% | 1992 |
| STRP@2013-08-01 |  | -0.053% | -5.2% | 565 |
| ESPR@2013-06-26 | ESPR | 0.047% | 4.6% | 1762 |
| AEGR@2010-10-22 | AEGR | 0.046% | 4.5% | 543 |
| GTLS@2006-07-26 | GTLS | -0.043% | -4.3% | 1992 |
| ENPH@2012-03-30 | ENPH | -0.043% | -4.2% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-18 | FRX@2004-01-02 | FRX | -0.01909 | 27.5% | -0.5253% | -5.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00245 | 171.6% | -0.4197% | -4.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00199 | 168.1% | -0.3349% | -3.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00216 | 151.2% | -0.3263% | -3.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00268 | 120.1% | -0.3222% | -3.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00284 | 108.0% | -0.3069% | -3.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00231 | 130.0% | -0.3005% | -3.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00246 | 114.4% | -0.2819% | -2.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00329 | 84.4% | -0.2772% | -2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00181 | 146.0% | -0.2637% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.20 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **49,800**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
