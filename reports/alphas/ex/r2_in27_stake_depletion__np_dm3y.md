# r2_in27_stake_depletion__np_dm3y

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; numerator: sales without a 10b5-1 flag only; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.76 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.34 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 175% / 12% / 12% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.78 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | -0.0014 / -2.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / -0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.46 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.28 | 0.45 |
| residual Sharpe after momentum and reversal | 0.76 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.48 |
| rank IC x 100 | -0.11 | -0.11 |
| IC t-stat | -1.78 | -1.50 |
| P&L t-stat, gross, unsmoothed | 0.95 | 1.51 |
| Sharpe, gross, best-net half-life | 0.32 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.12 |
| best-net half-life | 20 | 20 |
| style R² | 0.39 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.32 | **0.76** | -0.18 | -0.02 | 0.40 |
| unsmoothed (h0) | 0.28 | 0.78 | -0.19 | -0.02 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.05 | -0.15 | 0.02 | 0.03 | 0.03 | -0.61 | 0.06 | -0.25 | -0.07 | 0.22 | 0.22 | 0.18 | 0.20 | -0.22 | 0.39 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.28 | -0.32% | 0.42% | 3.4% |
| 2 | -0.17 | 0.28 | -0.22% | 0.33% | 2.7% |
| 5 | -0.14 | 0.29 | -0.17% | 0.30% | 2.4% |
| 10 | -0.11 | 0.31 | -0.14% | 0.29% | 2.3% |
| 20 | -0.09 | 0.32 | -0.12% | 0.27% | 2.2% |
| 40 | -0.15 | 0.25 | -0.19% | 0.26% | 2.1% |
| 60 | -0.20 | 0.20 | -0.26% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.12 | -0.12 | -0.11 | -0.11 | -0.11 | -0.10 | -0.11 | -0.10 | -0.11 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.07 | -0.43 | 0.51 | -0.14 | 0.07 | -0.43 |
| 2013 | -0.29 | -0.99 | -1.52 | -1.07 | -1.80 | -0.99 | -1.52 |
| 2014 | 0.02 | 0.73 | 0.19 | 0.45 | -0.28 | 0.73 | 0.19 |
| 2015 | -0.40 | 0.17 | -0.19 | -0.22 | -0.68 | 0.17 | -0.19 |
| 2016 | 0.24 | 1.85 | 1.46 | 1.95 | 1.42 | 1.85 | 1.46 |
| 2017 | -0.29 | -0.97 | -1.45 | -0.74 | -1.40 | -0.97 | -1.45 |
| 2018 | -0.19 | 0.57 | 0.10 | 0.36 | -0.24 | 0.57 | 0.10 |
| 2019 | 0.21 | 1.36 | 0.94 | 1.54 | 1.00 | 1.36 | 0.94 |
| 2020 | -0.21 | 0.29 | -0.03 | 0.16 | -0.19 | 0.29 | -0.03 |
| 2021 | -0.14 | -0.34 | -0.73 | -0.34 | -0.82 | -0.34 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.32

- Top 1% of name-days: 175% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.42% against 0.40%).
- Against the market: long side 0.54% a year (Sharpe 0.74), short side -0.13% (Sharpe -0.15; positive = its names lagged the market); long share 132%. Raw: long 8.40%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.26% | 0.41 | 0.31 |
| mid | 17% | 0.07% | 0.09 | 0.33 |
| high | 18% | 0.07% | 0.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.040% | -9.9% | 985 |
| GME@2004-01-02 | GME | -0.035% | -8.8% | 2285 |
| SOLR@2008-07-24 |  | 0.034% | 8.5% | 506 |
| UNFI@2004-01-02 | UNFI | 0.033% | 8.2% | 2517 |
| ITMN@2004-01-02 |  | 0.032% | 7.9% | 691 |
| TSLA@2010-06-29 | TSLA | -0.032% | -7.9% | 2416 |
| CRUS@2004-01-02 | CRUS | 0.030% | 7.5% | 2517 |
| OAS@2010-06-17 | OAS | -0.029% | -7.3% | 1814 |
| AMD@2004-01-02 | AMD | 0.028% | 7.0% | 1532 |
| VRX@2004-01-02 | BHC | 0.028% | 7.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00132 | 170.8% | 0.2260% | 5.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00134 | 146.0% | -0.1952% | -4.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00096 | 168.1% | -0.1614% | -4.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00109 | 145.0% | 0.1585% | 3.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00128 | 120.1% | 0.1540% | 3.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00094 | 134.8% | -0.1264% | -3.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00141 | -87.3% | 0.1231% | 3.1% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00101 | 119.6% | -0.1209% | -3.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00125 | 87.7% | -0.1093% | -2.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00105 | 97.6% | 0.1029% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: 166% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.38% against 0.36%).
- Against the market: long side 0.52% a year (Sharpe 0.72), short side -0.16% (Sharpe -0.18; positive = its names lagged the market); long share 144%. Raw: long 8.39%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.24% | 0.38 | 0.31 |
| mid | 36% | 0.13% | 0.18 | 0.33 |
| high | -3% | -0.01% | -0.02 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.048% | -13.3% | 2285 |
| NVAX@2004-01-02 | NVAX | -0.042% | -11.8% | 985 |
| UNFI@2004-01-02 | UNFI | 0.037% | 10.2% | 2517 |
| CRUS@2004-01-02 | CRUS | 0.035% | 9.6% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.031% | -8.6% | 2416 |
| MYGN@2004-01-02 | MYGN | 0.029% | 8.0% | 2517 |
| SOLR@2008-07-24 |  | 0.028% | 7.9% | 506 |
| ITMN@2004-01-02 |  | 0.028% | 7.8% | 691 |
| PAMT@2012-03-22 | HEAR | 0.027% | 7.5% | 882 |
| CONN@2004-01-02 | CONN | -0.026% | -7.3% | 1970 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00125 | 170.8% | 0.2139% | 6.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00130 | 146.0% | -0.1904% | -5.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00130 | 134.8% | -0.1760% | -4.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1481% | 4.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00116 | 120.1% | 0.1396% | 3.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00130 | 92.7% | -0.1206% | -3.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00068 | 168.1% | -0.1146% | -3.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00094 | 119.6% | -0.1128% | -3.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00096 | 114.4% | 0.1097% | 3.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00125 | -87.3% | 0.1094% | 3.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.19 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **65,354**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
