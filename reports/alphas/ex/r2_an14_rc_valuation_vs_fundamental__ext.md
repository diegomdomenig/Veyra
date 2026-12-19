# r2_an14_rc_valuation_vs_fundamental__ext

As main on the extended classification: target direction from pt_dir, else the sign of dT (base chain), an unchanged target (|dT| < 0.01) counted as V.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.08 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -102% / 20% / 46% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.15 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 2.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.24 |
| residual Sharpe after momentum and reversal | 0.08 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.32 |
| rank IC x 100 | 0.19 | 0.24 |
| IC t-stat | 3.15 | 3.74 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.80 |
| Sharpe, gross, best-net half-life | 0.32 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.08** | 0.45 | -0.01 | 0.58 |
| unsmoothed (h0) | 0.24 | 0.21 | 0.35 | -0.13 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.18 | 0.10 | 0.07 | -0.04 | -0.05 | 0.72 | 0.01 | 0.30 | 0.19 | -0.33 | -0.30 | -0.25 | -0.21 | 0.23 | 0.58 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.24 | -1.17% | 1.90% | 15.1% |
| 2 | -0.27 | 0.14 | -1.04% | 1.32% | 10.5% |
| 5 | -0.15 | 0.22 | -0.54% | 1.04% | 8.2% |
| 10 | -0.10 | 0.24 | -0.31% | 0.82% | 6.5% |
| 20 | -0.10 | 0.20 | -0.28% | 0.62% | 4.9% |
| 40 | -0.02 | 0.24 | -0.07% | 0.47% | 3.8% |
| 60 | 0.07 | 0.32 | 0.20% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.20 | 0.20 | 0.21 | 0.19 | 0.17 | 0.18 | 0.15 | 0.14 | 0.13 | 0.12 | 0.12 | 0.11 | 0.10 | 0.10 | 0.11 | 0.11 | 0.12 | 0.12 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.15 | 0.86 | 1.40 | 0.62 | 1.15 | 0.86 |
| 2013 | 0.35 | 0.90 | 0.57 | 1.39 | 0.52 | 0.90 | 0.57 |
| 2014 | 0.22 | 0.87 | 0.52 | 1.64 | 0.79 | 0.87 | 0.52 |
| 2015 | 0.40 | 0.91 | 0.63 | 1.68 | 0.97 | 0.91 | 0.63 |
| 2016 | -0.08 | -1.62 | -1.89 | -0.61 | -1.19 | -1.62 | -1.89 |
| 2017 | -0.11 | 0.67 | 0.41 | -0.15 | -0.48 | 0.67 | 0.41 |
| 2018 | 0.28 | -0.85 | -1.10 | 0.07 | -0.38 | -0.85 | -1.10 |
| 2019 | 0.15 | -0.26 | -0.46 | -0.28 | -0.85 | -0.26 | -0.46 |
| 2020 | 0.14 | 0.69 | 0.51 | -0.44 | -0.92 | 0.69 | 0.51 |
| 2021 | 0.32 | 1.40 | 1.14 | 0.06 | -0.63 | 1.40 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: -102% of the gross P&L (20% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.93% against 0.86%).
- Against the market: long side 0.34% a year (Sharpe 0.19), short side 0.54% (Sharpe 0.28; positive = its names lagged the market); long share 39%. Raw: long 8.19%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.10% | -0.12 | 0.16 |
| mid | 50% | 0.43% | 0.37 | 0.30 |
| high | 62% | 0.54% | 0.27 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | 0.138% | 16.0% | 1247 |
| SM@2004-01-02 | SM | -0.135% | -15.6% | 2307 |
| NVAX@2004-01-02 | NVAX | 0.099% | 11.4% | 464 |
| AMD@2004-01-02 | AMD | 0.098% | 11.4% | 1532 |
| NFLX@2004-01-02 | NFLX | 0.095% | 10.9% | 2517 |
| SQ@2015-11-19 | SQ | 0.091% | 10.6% | 1279 |
| ADNT@2016-10-31 | ADNT | 0.089% | 10.3% | 994 |
| ESPR@2013-06-26 | ESPR | 0.081% | 9.3% | 1750 |
| PI@2016-07-21 | PI | -0.080% | -9.2% | 985 |
| AAPL@2004-01-02 | AAPL | -0.077% | -8.8% | 2438 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-06-18 | ARWR@2004-09-03 | ARWR | 0.02559 | 24.0% | 0.6149% | 7.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00371 | 97.6% | -0.3620% | -4.2% |  |
| 2018-05-08 | PI@2016-07-21 | PI | -0.01250 | 28.1% | -0.3516% | -4.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00465 | 74.6% | -0.3470% | -4.0% |  |
| 2018-04-02 | CNCE@2014-02-13 | CNCE | 0.02424 | -14.1% | -0.3429% | -4.0% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00443 | 74.6% | 0.3304% | 3.8% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.01148 | 28.7% | 0.3295% | 3.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00365 | 85.8% | -0.3130% | -3.6% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00867 | -35.5% | 0.3077% | 3.6% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.01152 | 26.0% | -0.2997% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -23% of the gross P&L (16% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.02% against 0.99%).
- Against the market: long side 0.81% a year (Sharpe 0.29), short side 0.19% (Sharpe 0.06; positive = its names lagged the market); long share 81%. Raw: long 8.46%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | -0.25% | -0.16 | 0.13 |
| mid | 110% | 1.08% | 0.47 | 0.29 |
| high | 16% | 0.16% | 0.05 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.516% | 52.3% | 624 |
| OPK@2007-06-13 | OPK | -0.280% | -28.4% | 42 |
| NLNK@2011-11-11 | NLNK | -0.248% | -25.2% | 57 |
| FSLR@2006-11-17 | FSLR | 0.247% | 25.0% | 1074 |
| SEDG@2015-03-26 | SEDG | 0.244% | 24.8% | 462 |
| ZYNE@2015-08-05 | ZYNE | 0.238% | 24.2% | 42 |
| CARA@2014-01-31 | CARA | 0.228% | 23.2% | 40 |
| MNK@2013-07-01 | MNK | 0.188% | 19.1% | 179 |
| TWTR@2013-11-07 | TWTR | -0.188% | -19.1% | 907 |
| WDC@2004-01-02 | WDC | -0.187% | -19.0% | 1015 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-13 | FNSR@2004-01-02 | FNSR | -0.10917 | 22.8% | -2.4887% | -25.3% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.10170 | 20.8% | 2.1142% | 21.5% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.05473 | -35.5% | 1.9431% | 19.7% |  |
| 2017-11-09 | OPK@2007-06-13 | OPK | 0.08578 | -16.0% | -1.3764% | -14.0% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.02532 | 52.5% | 1.3296% | 13.5% |  |
| 2018-03-23 | WDC@2004-01-02 | WDC | 0.14239 | -8.4% | -1.1989% | -12.2% |  |
| 2017-07-10 | CARA@2014-01-31 | CARA | -0.10930 | -10.4% | 1.1316% | 11.5% |  |
| 2017-08-24 | ZYNE@2015-08-05 | ZYNE | -0.14587 | 7.5% | -1.0947% | -11.1% |  |
| 2017-12-18 | TWTR@2013-11-07 | TWTR | -0.09526 | 11.0% | -1.0499% | -10.7% |  |
| 2017-07-07 | CARA@2014-01-31 | CARA | -0.10731 | -9.6% | 1.0261% | 10.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.26 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **89,651**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
