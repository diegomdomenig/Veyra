# r2_ow67_13d_first_fast__small_h10

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; less liquid half, H = 10.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.31** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.31 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.39 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -291% / 41% / -40% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -2.05% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.01% / -0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.31 | -0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.35 | -0.37 |
| residual Sharpe after momentum and reversal | -0.31 | -0.35 |
| Sharpe, gross, returns clipped at ±30% | -0.39 | -0.36 |
| rank IC x 100 | 0.33 | -0.18 |
| IC t-stat | 1.22 | -1.06 |
| P&L t-stat, gross, unsmoothed | -1.10 | -1.15 |
| Sharpe, gross, best-net half-life | -0.31 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.31 | **-0.31** | -0.11 | 0.06 | 0.02 |
| unsmoothed (h0) | -0.35 | -0.30 | -0.05 | -0.13 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.01 | -0.04 | -0.00 | 0.02 | 0.02 | -0.11 | -0.05 | -0.06 | -0.01 | 0.05 | 0.04 | 0.00 | 0.07 | -0.00 | 0.02 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | -0.35 | -6.28% | 2.87% | 22.8% |
| 2 | -0.68 | -0.44 | -6.37% | 2.05% | 16.3% |
| 5 | -0.68 | -0.47 | -5.49% | 1.42% | 11.3% |
| 10 | -0.63 | -0.44 | -4.01% | 0.99% | 7.8% |
| 20 | -0.60 | -0.41 | -3.08% | 0.70% | 5.5% |
| 40 | -0.52 | -0.34 | -2.33% | 0.54% | 4.3% |
| 60 | -0.48 | -0.31 | -2.05% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.24 | 0.27 | 0.47 | 0.41 | 0.38 | 0.32 | 0.39 | 0.71 | 0.66 | 0.71 | 0.82 | 0.92 | 0.87 | 0.85 | 0.93 | 0.75 | 0.84 | 0.94 | 0.89 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.69 | -1.02 | -1.23 | -2.52 | -2.86 | -1.02 | -1.23 |
| 2013 | 0.43 | -1.40 | -1.64 | -0.20 | -0.71 | -1.40 | -1.64 |
| 2014 | 1.63 | 1.23 | 0.98 | -0.02 | -0.50 | 1.23 | 0.98 |
| 2015 | 0.06 | -0.79 | -0.97 | -0.20 | -0.57 | -0.79 | -0.97 |
| 2016 | -1.13 | 1.59 | 1.41 | 1.16 | 0.80 | 1.59 | 1.41 |
| 2017 | 0.38 | -0.03 | -0.19 | 0.17 | -0.08 | -0.03 | -0.19 |
| 2018 | -0.87 | 0.35 | 0.14 | 0.33 | -0.12 | 0.35 | 0.14 |
| 2019 | 0.35 | -1.03 | -1.20 | -1.65 | -2.02 | -1.03 | -1.20 |
| 2020 | 0.17 | -1.65 | -1.79 | -1.21 | -1.44 | -1.65 | -1.79 |
| 2021 | 2.88 | -0.05 | -0.18 | 0.37 | 0.08 | -0.05 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.31

- Top 1% of name-days: -291% of the gross P&L (41% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -1.52% against -1.31%).
- Against the market: long side -1.01% a year (Sharpe -0.23), short side -0.26% (Sharpe -0.15; positive = its names lagged the market); long share 80%. Raw: long 6.80%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | -0.67% | -0.20 | 0.50 |
| mid | 49% | -0.64% | -0.23 | 0.33 |
| high | 1% | -0.01% | -0.01 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.487% | -37.0% | 1340 |
| SIEN@2014-10-29 | SIEN | -0.348% | 26.5% | 292 |
| AXON@2015-06-11 | AXON | -0.314% | 23.9% | 191 |
| IPOA@2017-09-29 | SPCE | 0.267% | -20.3% | 545 |
| DESP@2017-09-20 | DESP | 0.230% | -17.5% | 442 |
| APXT@2019-11-05 | AVPT | -0.227% | 17.3% | 213 |
| FPTB@2004-01-02 | BANC | 0.226% | -17.2% | 1428 |
| VVI@2004-01-02 | VVI | 0.210% | -16.0% | 2517 |
| WGO@2004-01-02 | WGO | 0.206% | -15.6% | 2014 |
| REZI@2018-10-29 | REZI | -0.205% | 15.6% | 103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.03338 | 109.7% | 3.6618% | -27.9% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.02464 | -73.9% | -1.8208% | 13.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00793 | 168.1% | 1.3329% | -10.1% |  |
| 2019-03-13 | SIEN@2014-10-29 | SIEN | 0.04388 | -28.6% | -1.2571% | 9.6% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.01665 | -72.3% | -1.2037% | 9.2% |  |
| 2015-11-11 | EROS@2013-11-13 | EROS | 0.03774 | -31.4% | -1.1859% | 9.0% |  |
| 2021-07-28 | DNJR@2018-03-20 | BTBT | 0.03180 | 35.8% | 1.1392% | -8.7% |  |
| 2020-04-07 | GLNG@2004-01-02 | GLNG | 0.04630 | -24.1% | -1.1156% | 8.5% |  |
| 2015-02-06 | RENT@2004-01-02 | RENT | 0.03753 | -29.7% | -1.1140% | 8.5% |  |
| 2019-12-09 | IPOA@2017-09-29 | SPCE | 0.06971 | 16.0% | 1.1138% | -8.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: 11% of the gross P&L (53% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -2.41% against -3.21%).
- Against the market: long side -2.47% a year (Sharpe -0.26), short side -0.71% (Sharpe -0.24; positive = its names lagged the market); long share 78%. Raw: long 4.79%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | 0.00 | 0.35 |
| mid | 105% | -3.35% | -0.52 | 0.27 |
| high | -5% | 0.15% | 0.09 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 1.184% | -36.9% | 1071 |
| GLNG@2004-01-02 | GLNG | -0.939% | 29.3% | 2041 |
| CRSP@2016-10-19 | CRSP | 0.688% | -21.5% | 784 |
| PDX@2004-01-02 | MD | -0.633% | 19.7% | 2041 |
| SWIR@2004-01-02 | SWIR | 0.626% | -19.5% | 1572 |
| ATRO@2004-01-02 | ATRO | -0.586% | 18.3% | 1578 |
| EROS@2013-11-13 | EROS | -0.563% | 17.6% | 832 |
| AXON@2015-06-11 | AXON | -0.552% | 17.2% | 167 |
| BSFT@2010-06-16 |  | 0.540% | -16.9% | 1257 |
| HTWR@2009-02-25 |  | 0.453% | -14.1% | 919 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.12306 | -73.9% | -9.0935% | 28.4% |  |
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.29357 | -19.4% | -5.6906% | 17.8% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.32374 | 17.3% | 5.5942% | -17.5% |  |
| 2015-11-11 | EROS@2013-11-13 | EROS | 0.11820 | -31.4% | -3.7139% | 11.6% |  |
| 2020-04-17 | SWIR@2004-01-02 | SWIR | 0.15302 | 22.6% | 3.4632% | -10.8% |  |
| 2016-04-06 | CWEI@2004-01-02 | CWEI | 0.15094 | 22.5% | 3.3998% | -10.6% |  |
| 2018-12-04 | NCS@2004-01-02 | NCS | 0.34022 | -9.9% | -3.3703% | 10.5% |  |
| 2020-04-07 | GLNG@2004-01-02 | GLNG | 0.13918 | -24.1% | -3.3539% | 10.5% |  |
| 2017-05-03 | STRP@2013-08-01 | STRP | 0.13982 | 23.4% | 3.2649% | -10.2% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.20042 | -15.5% | -3.1114% | 9.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.02 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **54,392**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
