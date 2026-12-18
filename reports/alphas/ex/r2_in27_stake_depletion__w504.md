# r2_in27_stake_depletion__w504

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP, carried (0 where no counted owner sold; no score where none counts); W = 504 sessions (variant a).

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.31** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.07 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.49 / -0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -149% / 12% / -1% |
| rank IC (1 session ahead), mean | -0.0047 |
| IC information ratio, annualised | -1.65 |
| IC t-stat (Newey-West, 10 lags) | -5.08 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | -0.0033 / -3.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.01 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -1.07% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / -0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.31 | -0.02 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | -0.34 | -0.02 |
| residual Sharpe after momentum and reversal | -0.07 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | -0.49 | -0.16 |
| rank IC x 100 | -0.47 | -0.60 |
| IC t-stat | -5.08 | -4.82 |
| P&L t-stat, gross, unsmoothed | -1.01 | -0.08 |
| Sharpe, gross, best-net half-life | -0.31 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.23 |
| best-net half-life | 20 | 10 |
| style R² | 0.60 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.31 | **-0.07** | -0.23 | -0.03 | 0.32 |
| unsmoothed (h0) | -0.34 | -0.07 | -0.24 | -0.04 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.11 | -0.15 | -0.10 | 0.07 | -0.11 | -0.51 | 0.06 | -0.59 | -0.01 | 0.44 | 0.42 | 0.28 | 0.38 | -0.40 | 0.60 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | -0.34 | -1.21% | 0.33% | 2.6% |
| 2 | -0.63 | -0.35 | -1.17% | 0.28% | 2.2% |
| 5 | -0.62 | -0.33 | -1.13% | 0.27% | 2.1% |
| 10 | -0.59 | -0.32 | -1.09% | 0.26% | 2.1% |
| 20 | -0.59 | -0.31 | -1.07% | 0.25% | 2.0% |
| 40 | -0.60 | -0.32 | -1.08% | 0.25% | 2.0% |
| 60 | -0.62 | -0.35 | -1.11% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.47 | -0.47 | -0.46 | -0.46 | -0.46 | -0.46 | -0.46 | -0.45 | -0.45 | -0.45 | -0.45 | -0.44 | -0.44 | -0.44 | -0.44 | -0.44 | -0.44 | -0.44 | -0.44 | -0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.58 | 0.21 | 0.72 | 0.30 | 0.58 | 0.21 |
| 2013 | -0.15 | 0.70 | 0.23 | 0.60 | 0.05 | 0.70 | 0.23 |
| 2014 | -0.60 | -0.79 | -1.21 | -1.01 | -1.49 | -0.79 | -1.21 |
| 2015 | -0.79 | -1.69 | -2.03 | -1.83 | -2.21 | -1.69 | -2.03 |
| 2016 | 0.18 | 2.09 | 1.79 | 1.95 | 1.61 | 2.09 | 1.79 |
| 2017 | -0.68 | -1.53 | -1.90 | -1.63 | -2.05 | -1.53 | -1.90 |
| 2018 | -0.55 | -1.57 | -1.88 | -1.41 | -1.77 | -1.57 | -1.88 |
| 2019 | -0.48 | 0.77 | 0.48 | 0.94 | 0.62 | 0.77 | 0.48 |
| 2020 | -0.99 | -1.61 | -1.82 | -1.61 | -1.83 | -1.61 | -1.82 |
| 2021 | -0.40 | 0.23 | 0.04 | 0.14 | -0.08 | 0.23 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.31

- Top 1% of name-days: -149% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.49 (return a year -0.86% against -0.57%).
- Against the market: long side -0.12% a year (Sharpe -0.13), short side -0.45% (Sharpe -0.38; positive = its names lagged the market); long share 21%. Raw: long 7.75%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -93% | 0.52% | 0.50 | 0.33 |
| mid | 151% | -0.85% | -0.83 | 0.33 |
| high | 42% | -0.24% | -0.28 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.053% | -9.3% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.049% | -8.7% | 2517 |
| SCST@2004-01-02 | SAIA | -0.049% | 8.6% | 2517 |
| STMP@2004-01-02 |  | -0.042% | 7.4% | 2475 |
| BOOT@2014-10-30 | BOOT | -0.040% | 7.1% | 1471 |
| GME@2004-01-02 | GME | 0.039% | -6.8% | 2285 |
| MHO@2004-01-02 | MHO | -0.038% | 6.6% | 2517 |
| SIVB@2004-01-02 | SIVB | -0.036% | 6.4% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.036% | -6.3% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.034% | -6.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00132 | 295.4% | 0.3914% | -6.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00148 | 146.0% | -0.2159% | 3.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00092 | 172.2% | 0.1585% | -2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1533% | -2.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00168 | -87.3% | 0.1467% | -2.6% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00045 | 281.1% | 0.1266% | -2.2% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00146 | -82.8% | 0.1208% | -2.1% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00062 | 193.5% | 0.1194% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00069 | 171.6% | 0.1190% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00085 | 134.8% | 0.1152% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.34

- Top 1% of name-days: -119% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe -0.51 (return a year -0.91% against -0.63%).
- Against the market: long side -0.19% a year (Sharpe -0.21), short side -0.45% (Sharpe -0.38; positive = its names lagged the market); long share 29%. Raw: long 7.68%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -89% | 0.56% | 0.54 | 0.33 |
| mid | 138% | -0.87% | -0.84 | 0.33 |
| high | 51% | -0.32% | -0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.052% | -8.1% | 2517 |
| SCST@2004-01-02 | SAIA | -0.048% | 7.6% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.047% | -7.5% | 2517 |
| STMP@2004-01-02 |  | -0.041% | 6.4% | 2475 |
| MHO@2004-01-02 | MHO | -0.038% | 6.0% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.037% | 5.9% | 1471 |
| SGMS@2004-01-02 | SGMS | 0.035% | -5.5% | 2517 |
| SIVB@2004-01-02 | SIVB | -0.035% | 5.5% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.035% | -5.5% | 2517 |
| TTD@2016-09-21 | TTD | -0.033% | 5.2% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00131 | 295.4% | 0.3878% | -6.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00161 | 146.0% | -0.2344% | 3.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00104 | 145.0% | 0.1511% | -2.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00087 | 172.2% | 0.1501% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00062 | 230.9% | 0.1436% | -2.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00163 | -87.3% | 0.1419% | -2.2% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00047 | 281.1% | 0.1320% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00063 | 193.5% | 0.1223% | -1.9% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00144 | -82.8% | 0.1195% | -1.9% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00066 | 171.6% | 0.1140% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.47 | -0.45 |

## Trials

Trials in this window, every evaluation counted: **63,534**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
