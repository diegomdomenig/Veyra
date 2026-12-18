# r2_in27_stake_depletion__ds_dm3y

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; numerator: XS21's discretionary sales only; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 12% / -7% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.17 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | -0.0010 / -1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.48 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.40 |
| residual Sharpe after momentum and reversal | 0.51 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.53 |
| rank IC x 100 | -0.07 | -0.08 |
| IC t-stat | -1.17 | -1.24 |
| P&L t-stat, gross, unsmoothed | 0.64 | 1.35 |
| Sharpe, gross, best-net half-life | 0.32 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.51** | -0.12 | 0.01 | 0.20 |
| unsmoothed (h0) | 0.19 | 0.48 | -0.14 | -0.00 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.05 | -0.12 | 0.03 | 0.00 | 0.09 | -0.43 | -0.04 | -0.23 | -0.02 | 0.16 | 0.17 | 0.11 | 0.19 | -0.16 | 0.22 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.19 | -0.44% | 0.41% | 3.3% |
| 2 | -0.29 | 0.19 | -0.35% | 0.33% | 2.6% |
| 5 | -0.26 | 0.21 | -0.31% | 0.30% | 2.4% |
| 10 | -0.21 | 0.24 | -0.26% | 0.29% | 2.3% |
| 20 | -0.16 | 0.28 | -0.19% | 0.27% | 2.2% |
| 40 | -0.13 | 0.30 | -0.16% | 0.27% | 2.1% |
| 60 | -0.11 | 0.32 | -0.13% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.07 | -0.07 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | -1.24 | -1.73 | -0.68 | -1.36 | -1.24 | -1.73 |
| 2013 | -0.09 | -0.48 | -1.00 | -0.38 | -1.11 | -0.48 | -1.00 |
| 2014 | -0.08 | 0.08 | -0.41 | -0.77 | -1.49 | 0.08 | -0.41 |
| 2015 | -0.17 | 0.57 | 0.17 | 0.11 | -0.39 | 0.57 | 0.17 |
| 2016 | 0.14 | 0.77 | 0.40 | 0.98 | 0.45 | 0.77 | 0.40 |
| 2017 | -0.25 | -0.34 | -0.78 | -0.55 | -1.15 | -0.34 | -0.78 |
| 2018 | -0.14 | 1.33 | 0.86 | 1.29 | 0.66 | 1.33 | 0.86 |
| 2019 | 0.27 | 1.86 | 1.39 | 1.82 | 1.21 | 1.86 | 1.39 |
| 2020 | -0.02 | 0.70 | 0.32 | 0.42 | 0.00 | 0.70 | 0.32 |
| 2021 | -0.15 | -0.48 | -0.91 | -0.68 | -1.19 | -0.48 | -0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: 80% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.46% against 0.38%).
- Against the market: long side 0.56% a year (Sharpe 0.75), short side -0.17% (Sharpe -0.21; positive = its names lagged the market); long share 143%. Raw: long 8.42%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 0.43% | 0.59 | 0.33 |
| mid | -26% | -0.10% | -0.14 | 0.34 |
| high | 15% | 0.06% | 0.10 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.047% | -12.3% | 2285 |
| CONN@2004-01-02 | CONN | -0.039% | -10.1% | 1970 |
| OAS@2010-06-17 | OAS | -0.034% | -8.9% | 1814 |
| RNG@2013-09-27 | RNG | 0.034% | 8.9% | 1597 |
| OYOG@2004-01-02 | GEOS | -0.032% | -8.5% | 1298 |
| SIG@2004-11-16 | SIG | -0.032% | -8.3% | 2517 |
| AMD@2004-01-02 | AMD | 0.032% | 8.2% | 1532 |
| BLUE@2013-06-19 | BLUE | 0.031% | 8.1% | 1667 |
| UNFI@2004-01-02 | UNFI | 0.031% | 8.1% | 2517 |
| VRX@2004-01-02 | BHC | 0.031% | 8.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00161 | 199.7% | -0.3207% | -8.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00128 | 168.1% | -0.2143% | -5.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00137 | 145.0% | 0.1991% | 5.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00143 | 120.1% | 0.1722% | 4.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00105 | 146.0% | -0.1540% | -4.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00168 | -87.3% | 0.1466% | 3.8% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00103 | 134.8% | -0.1388% | -3.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00137 | 87.7% | -0.1199% | -3.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00084 | 140.1% | -0.1172% | -3.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00126 | -92.8% | -0.1170% | -3.1% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 40% of the gross P&L (11% of the absolute contributions); top 10 names: -83%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.28% against 0.23%).
- Against the market: long side 0.39% a year (Sharpe 0.55), short side -0.15% (Sharpe -0.18; positive = its names lagged the market); long share 162%. Raw: long 8.25%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 141% | 0.32% | 0.46 | 0.33 |
| mid | -5% | -0.01% | -0.02 | 0.34 |
| high | -36% | -0.08% | -0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -24.3% | 2285 |
| CONN@2004-01-02 | CONN | -0.036% | -15.8% | 1970 |
| UNFI@2004-01-02 | UNFI | 0.034% | 14.9% | 2517 |
| OYOG@2004-01-02 | GEOS | -0.033% | -14.5% | 1298 |
| AMD@2004-01-02 | AMD | 0.032% | 14.0% | 1532 |
| OAS@2010-06-17 | OAS | -0.028% | -12.3% | 1814 |
| URI@2004-01-02 | URI | -0.027% | -12.1% | 2517 |
| GPAC@2015-10-29 | PRPL | -0.026% | -11.6% | 442 |
| SIG@2004-11-16 | SIG | -0.025% | -11.0% | 2517 |
| WAL@2005-06-30 | WAL | -0.025% | -10.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00132 | 199.7% | -0.2640% | -11.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00147 | 146.0% | -0.2148% | -9.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00137 | 134.8% | -0.1850% | -8.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00112 | 145.0% | 0.1621% | 7.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00094 | 168.1% | -0.1573% | -7.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00127 | 120.1% | 0.1521% | 6.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00137 | 92.7% | -0.1273% | -5.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00134 | -87.3% | 0.1169% | 5.2% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00130 | 87.7% | -0.1137% | -5.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00107 | 103.9% | -0.1113% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.21 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **64,612**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
