# r2_fq4_sbc_burden__cfo

-(TTM stock pay / TTM operating cash flow) for CFO > 0, clipped at -2: the share of cash flow that is the add-back (variant d).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.38** |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.26 / -0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.40 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -22% / 13% / -12% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.22 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.16 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -1.82% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.31% / -0.90% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.38 | -0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.38 | -0.25 |
| residual Sharpe after momentum and reversal | -0.26 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.40 | -0.22 |
| rank IC x 100 | -0.20 | 0.10 |
| IC t-stat | -1.22 | 0.52 |
| P&L t-stat, gross, unsmoothed | -1.16 | -0.76 |
| Sharpe, gross, best-net half-life | -0.38 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.41 |
| best-net half-life | 0 | 0 |
| style R² | 0.69 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.38 | **-0.26** | -0.36 | 0.04 | 0.28 |
| unsmoothed (h0) | -0.38 | -0.26 | -0.36 | 0.04 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.13 | -0.37 | -0.02 | 0.00 | -0.16 | -0.48 | -0.04 | -0.45 | 0.10 | 0.48 | 0.47 | 0.55 | 0.49 | -0.38 | 0.69 | -1.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | -0.38 | -1.82% | 0.39% | 3.1% |
| 2 | -0.63 | -0.45 | -1.95% | 0.32% | 2.5% |
| 5 | -0.67 | -0.49 | -2.06% | 0.30% | 2.4% |
| 10 | -0.70 | -0.53 | -2.16% | 0.29% | 2.3% |
| 20 | -0.71 | -0.54 | -2.19% | 0.28% | 2.2% |
| 40 | -0.72 | -0.55 | -2.22% | 0.28% | 2.2% |
| 60 | -0.74 | -0.57 | -2.28% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.23 | -0.24 | -0.25 | -0.26 | -0.27 | -0.27 | -0.27 | -0.28 | -0.28 | -0.27 | -0.27 | -0.28 | -0.28 | -0.27 | -0.29 | -0.29 | -0.30 | -0.30 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.35 | 0.93 | 1.35 | 0.93 | 1.35 | 0.93 |
| 2013 | 0.43 | 0.44 | 0.05 | 0.44 | 0.05 | 0.44 | 0.05 |
| 2014 | -0.07 | -1.46 | -1.74 | -1.46 | -1.74 | -1.46 | -1.74 |
| 2015 | -0.56 | -1.62 | -1.83 | -1.62 | -1.83 | -1.62 | -1.83 |
| 2016 | 0.82 | 2.03 | 1.82 | 2.03 | 1.82 | 2.03 | 1.82 |
| 2017 | -0.47 | -1.58 | -1.86 | -1.58 | -1.86 | -1.58 | -1.86 |
| 2018 | -0.81 | -1.61 | -1.86 | -1.61 | -1.86 | -1.61 | -1.86 |
| 2019 | -0.59 | -0.45 | -0.67 | -0.45 | -0.67 | -0.45 | -0.67 |
| 2020 | -1.76 | -1.76 | -1.89 | -1.76 | -1.89 | -1.76 | -1.89 |
| 2021 | 0.71 | 1.47 | 1.30 | 1.47 | 1.30 | 1.47 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.38

- Top 1% of name-days: -22% of the gross P&L (13% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -1.22% against -1.18%).
- Against the market: long side -0.31% a year (Sharpe -0.16), short side -0.90% (Sharpe -0.53; positive = its names lagged the market); long share 25%. Raw: long 7.57%, short -8.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | 0.06% | 0.05 | 0.33 |
| mid | 42% | -0.50% | -0.40 | 0.33 |
| high | 63% | -0.74% | -0.54 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.089% | 7.6% | 1808 |
| UBNT@2011-10-14 | UI | 0.084% | -7.1% | 2307 |
| BE@2018-07-25 | BE | 0.071% | -6.0% | 505 |
| HEES@2006-01-31 | HEES | 0.070% | -5.9% | 2412 |
| BLNK@2018-02-14 | BLNK | 0.066% | -5.6% | 336 |
| W@2014-10-02 | W | -0.062% | 5.2% | 1574 |
| AMZN@2004-01-02 | AMZN | -0.061% | 5.1% | 2517 |
| GME@2004-01-02 | GME | 0.060% | -5.0% | 2285 |
| ADPT@2014-06-25 | ADPT | -0.058% | 4.9% | 356 |
| URI@2004-01-02 | URI | 0.056% | -4.8% | 2491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00126 | 146.0% | 0.1835% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00160 | 112.4% | 0.1794% | -1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00131 | 134.8% | 0.1768% | -1.5% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00321 | 48.3% | 0.1551% | -1.3% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00267 | -57.4% | -0.1532% | 1.3% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00219 | -68.0% | -0.1491% | 1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00138 | 103.9% | 0.1437% | -1.2% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00229 | 62.4% | 0.1431% | -1.2% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00212 | -67.2% | -0.1428% | 1.2% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00302 | 47.2% | 0.1426% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.08 | -0.48 |

## Trials

Trials in this window, every evaluation counted: **19,168**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
