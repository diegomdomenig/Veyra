# r2_fq4_sbc_burden__rev

-(TTM stock pay / TTM revenue), clipped at -2 (variant b).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.40** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.23 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.40 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 13% / -17% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -1.34 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.20 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -2.18% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.47% / -1.20% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.40 | -0.23 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | -0.40 | -0.24 |
| residual Sharpe after momentum and reversal | -0.23 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | -0.40 | -0.19 |
| rank IC x 100 | -0.27 | 0.00 |
| IC t-stat | -1.34 | 0.02 |
| P&L t-stat, gross, unsmoothed | -1.20 | -0.74 |
| Sharpe, gross, best-net half-life | -0.42 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.33 |
| best-net half-life | 5 | 40 |
| style R² | 0.77 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.40 | **-0.23** | -0.48 | 0.00 | 0.29 |
| unsmoothed (h0) | -0.40 | -0.23 | -0.48 | 0.00 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.09 | -0.43 | -0.03 | 0.02 | -0.21 | -0.49 | 0.00 | -0.47 | 0.10 | 0.47 | 0.49 | 0.56 | 0.54 | -0.44 | 0.77 | -1.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | -0.40 | -2.21% | 0.37% | 2.9% |
| 2 | -0.55 | -0.41 | -2.20% | 0.31% | 2.5% |
| 5 | -0.55 | -0.42 | -2.18% | 0.29% | 2.3% |
| 10 | -0.56 | -0.42 | -2.19% | 0.28% | 2.2% |
| 20 | -0.57 | -0.43 | -2.21% | 0.28% | 2.2% |
| 40 | -0.58 | -0.44 | -2.22% | 0.28% | 2.2% |
| 60 | -0.59 | -0.45 | -2.26% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.27 | -0.27 | -0.27 | -0.27 | -0.27 | -0.27 | -0.26 | -0.27 | -0.26 | -0.26 | -0.26 | -0.26 | -0.26 | -0.25 | -0.26 | -0.26 | -0.26 | -0.26 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.07 | 0.74 | 1.07 | 0.74 | 1.03 | 0.76 |
| 2013 | 0.44 | -0.07 | -0.41 | -0.07 | -0.41 | -0.12 | -0.41 |
| 2014 | -0.28 | -1.24 | -1.47 | -1.24 | -1.47 | -1.27 | -1.47 |
| 2015 | -0.84 | -1.62 | -1.78 | -1.62 | -1.78 | -1.62 | -1.77 |
| 2016 | 0.91 | 2.07 | 1.92 | 2.07 | 1.92 | 2.00 | 1.86 |
| 2017 | -0.73 | -1.35 | -1.54 | -1.35 | -1.54 | -1.34 | -1.51 |
| 2018 | -1.22 | -2.15 | -2.34 | -2.15 | -2.34 | -2.15 | -2.31 |
| 2019 | -0.26 | -0.20 | -0.36 | -0.20 | -0.36 | -0.24 | -0.39 |
| 2020 | -1.58 | -1.54 | -1.64 | -1.54 | -1.64 | -1.54 | -1.63 |
| 2021 | 0.72 | 1.16 | 1.03 | 1.16 | 1.03 | 1.17 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.40

- Top 1% of name-days: 6% of the gross P&L (13% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -1.57% against -1.59%).
- Against the market: long side -0.41% a year (Sharpe -0.22), short side -1.20% (Sharpe -0.48; positive = its names lagged the market); long share 25%. Raw: long 7.46%, short -9.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | 0.25% | 0.16 | 0.33 |
| mid | 45% | -0.72% | -0.46 | 0.33 |
| high | 70% | -1.11% | -0.73 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.110% | 6.9% | 2478 |
| STRP@2013-08-01 |  | 0.101% | -6.3% | 565 |
| GME@2004-01-02 | GME | 0.100% | -6.3% | 2285 |
| HEES@2006-01-31 | HEES | 0.065% | -4.1% | 2412 |
| BLNK@2018-02-14 | BLNK | 0.060% | -3.8% | 336 |
| ASF@2004-01-02 | NSP | 0.058% | -3.7% | 2517 |
| ADPT@2014-06-25 | ADPT | -0.057% | 3.6% | 442 |
| WHR@2004-01-02 | WHR | 0.056% | -3.5% | 2517 |
| UBNT@2011-10-14 | UI | 0.056% | -3.5% | 2307 |
| BBG@2004-12-10 | HPR | -0.054% | 3.4% | 1364 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00251 | 151.2% | 0.3798% | -2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00193 | 134.8% | 0.2606% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00231 | 103.9% | 0.2403% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 230.9% | -0.2235% | 1.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00188 | 112.4% | 0.2109% | -1.3% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.00264 | -71.8% | -0.1896% | 1.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00192 | 92.7% | 0.1780% | -1.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00332 | 47.2% | 0.1567% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00091 | 170.8% | -0.1558% | 1.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00185 | 83.0% | 0.1539% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.16 | -0.70 |

## Trials

Trials in this window, every evaluation counted: **19,084**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
