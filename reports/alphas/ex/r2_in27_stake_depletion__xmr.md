# r2_in27_stake_depletion__xmr

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP's residual each session on the ranks of 12-1 momentum and 1-month reversal (insiders sell after run-ups), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.07 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.31 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -288% / 12% / -208% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -1.06 |
| IC t-stat (Newey-West, 10 lags) | -2.95 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0021 / -2.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.37 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / -0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | -0.04 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | -0.14 | -0.04 |
| residual Sharpe after momentum and reversal | -0.07 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | -0.19 |
| rank IC x 100 | -0.21 | -0.27 |
| IC t-stat | -2.95 | -3.11 |
| P&L t-stat, gross, unsmoothed | -0.37 | -0.10 |
| Sharpe, gross, best-net half-life | -0.14 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.48 |
| best-net half-life | 20 | 5 |
| style R² | 0.34 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.10 | **-0.07** | 0.06 | -0.05 | 0.07 |
| unsmoothed (h0) | -0.14 | -0.04 | 0.07 | -0.09 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | -0.04 | -0.10 | 0.07 | -0.14 | 0.18 | 0.07 | -0.36 | 0.18 | 0.17 | 0.12 | 0.09 | 0.17 | -0.16 | 0.34 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.14 | -1.29% | 0.86% | 6.8% |
| 2 | -0.63 | -0.10 | -0.84% | 0.45% | 3.6% |
| 5 | -0.56 | -0.10 | -0.73% | 0.35% | 2.8% |
| 10 | -0.55 | -0.12 | -0.71% | 0.30% | 2.4% |
| 20 | -0.55 | -0.14 | -0.70% | 0.27% | 2.2% |
| 40 | -0.57 | -0.17 | -0.72% | 0.26% | 2.0% |
| 60 | -0.59 | -0.19 | -0.74% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.22 | -0.21 | -0.21 | -0.20 | -0.21 | -0.20 | -0.20 | -0.20 | -0.21 | -0.20 | -0.20 | -0.20 | -0.21 | -0.21 | -0.20 | -0.20 | -0.21 | -0.21 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.31 | 0.81 | 1.27 | 0.35 | 1.29 | 0.85 |
| 2013 | -0.03 | 0.44 | -0.17 | 0.46 | -0.59 | 0.52 | -0.02 |
| 2014 | -0.41 | -1.13 | -1.69 | -0.98 | -1.92 | -1.07 | -1.55 |
| 2015 | -0.04 | 0.60 | 0.05 | 0.67 | -0.29 | 0.59 | 0.10 |
| 2016 | 0.26 | 2.38 | 1.91 | 2.25 | 1.33 | 2.23 | 1.81 |
| 2017 | -0.44 | -1.02 | -1.60 | -0.93 | -2.00 | -1.09 | -1.59 |
| 2018 | -0.14 | -0.67 | -1.16 | -0.44 | -1.29 | -1.01 | -1.45 |
| 2019 | -0.42 | 0.04 | -0.55 | 0.76 | -0.34 | 0.04 | -0.47 |
| 2020 | -0.67 | -2.68 | -3.03 | -2.92 | -3.45 | -2.63 | -2.97 |
| 2021 | -0.19 | 0.77 | 0.41 | 0.56 | -0.22 | 0.66 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.10

- Top 1% of name-days: -288% of the gross P&L (12% of the absolute contributions); top 10 names: -208%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.39% against -0.13%).
- Against the market: long side 0.13% a year (Sharpe 0.10), short side -0.26% (Sharpe -0.22; positive = its names lagged the market); long share -106%. Raw: long 8.00%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -240% | 0.32% | 0.37 | 0.31 |
| mid | 306% | -0.40% | -0.51 | 0.33 |
| high | 35% | -0.05% | -0.06 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.062% | -47.0% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.051% | -38.9% | 2517 |
| GME@2004-01-02 | GME | 0.049% | -37.0% | 2285 |
| BOOT@2014-10-30 | BOOT | -0.038% | 28.6% | 1471 |
| AMZN@2004-01-02 | AMZN | 0.038% | -28.6% | 2517 |
| MXB@2007-11-15 | MSCI | 0.036% | -27.4% | 2517 |
| PCYC@2004-01-02 |  | 0.036% | -27.4% | 857 |
| IMMU@2004-01-02 |  | 0.036% | -27.4% | 926 |
| FTNT@2009-11-18 | FTNT | 0.035% | -26.9% | 2517 |
| TTD@2016-09-21 | TTD | -0.032% | 24.3% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00103 | 295.4% | 0.3044% | -23.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00142 | 140.1% | 0.1988% | -15.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00067 | 281.1% | 0.1871% | -14.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00122 | 145.0% | 0.1770% | -13.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00087 | 172.2% | 0.1491% | -11.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00154 | -87.3% | 0.1344% | -10.2% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00088 | 146.0% | -0.1278% | 9.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00123 | 103.9% | 0.1277% | -9.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00120 | 101.1% | 0.1212% | -9.2% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00139 | -82.8% | 0.1152% | -8.8% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: -180% of the gross P&L (12% of the absolute contributions); top 10 names: -139%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.41% against -0.19%).
- Against the market: long side 0.12% a year (Sharpe 0.08), short side -0.31% (Sharpe -0.26; positive = its names lagged the market); long share -62%. Raw: long 8.00%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -154% | 0.29% | 0.34 | 0.32 |
| mid | 204% | -0.39% | -0.48 | 0.33 |
| high | 49% | -0.09% | -0.12 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.060% | -31.9% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.051% | -27.3% | 2517 |
| IMMU@2004-01-02 |  | 0.038% | -20.2% | 921 |
| AMZN@2004-01-02 | AMZN | 0.037% | -19.4% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.037% | -19.4% | 2517 |
| MXB@2007-11-15 | MSCI | 0.036% | -19.3% | 2517 |
| GME@2004-01-02 | GME | 0.036% | -18.9% | 2285 |
| PCYC@2004-01-02 |  | 0.035% | -18.4% | 854 |
| BOOT@2014-10-30 | BOOT | -0.035% | 18.3% | 1471 |
| SCST@2004-01-02 | SAIA | -0.033% | 17.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00099 | 295.4% | 0.2925% | -15.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00071 | 281.1% | 0.2001% | -10.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00138 | 140.1% | 0.1928% | -10.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00115 | 145.0% | 0.1670% | -8.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00153 | -87.3% | 0.1340% | -7.1% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00086 | 146.0% | -0.1254% | 6.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00121 | 101.1% | 0.1227% | -6.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00070 | 172.2% | 0.1213% | -6.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00098 | 121.7% | 0.1188% | -6.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00069 | 170.8% | -0.1173% | 6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.22 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **64,850**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
