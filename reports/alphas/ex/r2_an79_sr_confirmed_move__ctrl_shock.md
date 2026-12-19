# r2_an79_sr_confirmed_move__ctrl_shock

Control: x = s on every shock (|z[d]| >= 2.5), DECAY(x, d+3, 21), gated z: does a large move continue or revert without analysts?.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.37** |
| Sharpe, gross, unsmoothed | -0.57 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.66 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.40 / -0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 14% / -24% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.55 |
| IC t-stat (Newey-West, 10 lags) | -1.56 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -1.58% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.42% / -0.41% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.37 | -0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.57 | -0.39 |
| residual Sharpe after momentum and reversal | -0.66 | -0.43 |
| Sharpe, gross, returns clipped at ±30% | -0.40 | -0.37 |
| rank IC x 100 | -0.13 | -0.14 |
| IC t-stat | -1.56 | -1.44 |
| P&L t-stat, gross, unsmoothed | -1.62 | -1.21 |
| Sharpe, gross, best-net half-life | -0.37 | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.37 | **-0.66** | 0.33 | -0.11 | 0.48 |
| unsmoothed (h0) | -0.57 | -0.19 | 0.05 | -0.42 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.26 | 0.11 | 0.05 | -0.02 | -0.14 | 0.60 | 0.15 | 0.14 | 0.25 | -0.28 | -0.30 | -0.30 | -0.26 | 0.12 | 0.54 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.71 | -0.57 | -4.82% | 2.97% | 23.5% |
| 2 | -1.50 | -0.66 | -3.85% | 1.91% | 15.2% |
| 5 | -1.43 | -0.72 | -3.34% | 1.40% | 11.2% |
| 10 | -1.32 | -0.73 | -2.87% | 1.03% | 8.2% |
| 20 | -1.13 | -0.66 | -2.41% | 0.75% | 5.9% |
| 40 | -0.86 | -0.49 | -1.88% | 0.57% | 4.5% |
| 60 | -0.70 | -0.37 | -1.58% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.14 | -0.12 | -0.12 | -0.12 | -0.15 | -0.13 | -0.11 | -0.11 | -0.09 | -0.04 | -0.05 | -0.08 | -0.09 | -0.06 | -0.07 | -0.06 | -0.02 | 0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -1.42 | -1.83 | -1.52 | -3.24 | -1.42 | -1.83 |
| 2013 | 0.14 | 0.91 | 0.42 | 1.72 | -0.37 | 0.91 | 0.42 |
| 2014 | -0.08 | 0.33 | -0.03 | 0.13 | -1.20 | 0.33 | -0.03 |
| 2015 | 0.22 | 0.03 | -0.27 | 1.35 | -0.02 | 0.03 | -0.27 |
| 2016 | -0.33 | -1.67 | -2.08 | -0.89 | -2.30 | -1.67 | -2.08 |
| 2017 | 0.18 | 0.20 | -0.16 | 0.65 | -0.90 | 0.20 | -0.16 |
| 2018 | -0.16 | 0.52 | 0.12 | -1.42 | -3.23 | 0.52 | 0.12 |
| 2019 | -0.38 | -1.26 | -1.62 | -1.29 | -2.62 | -1.26 | -1.62 |
| 2020 | -0.15 | -0.68 | -0.89 | -0.45 | -1.04 | -0.68 | -0.89 |
| 2021 | -0.52 | -0.37 | -0.75 | -3.21 | -4.24 | -0.37 | -0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.37

- Top 1% of name-days: 67% of the gross P&L (14% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -0.89% against -0.83%).
- Against the market: long side -0.42% a year (Sharpe -0.36), short side -0.41% (Sharpe -0.32; positive = its names lagged the market); long share 51%. Raw: long 7.44%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | 0.05% | 0.06 | 0.33 |
| mid | 53% | -0.45% | -0.43 | 0.34 |
| high | 53% | -0.44% | -0.40 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.058% | 6.9% | 1883 |
| MSTR@2004-01-02 | MSTR | 0.054% | -6.5% | 2517 |
| GME@2004-01-02 | GME | 0.047% | -5.6% | 2247 |
| TROX@2012-06-18 | TROX | 0.035% | -4.2% | 1533 |
| XLRN@2013-09-19 |  | -0.033% | 4.0% | 1682 |
| BTE@2006-03-27 | BTE | 0.033% | -4.0% | 943 |
| SOLR@2008-07-24 |  | 0.033% | -3.9% | 470 |
| ESPR@2013-06-26 | ESPR | 0.032% | -3.8% | 1738 |
| IRTC@2016-10-20 | IRTC | 0.029% | -3.5% | 1043 |
| ANF@2004-01-02 | ANF | 0.029% | -3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00169 | 295.4% | -0.4994% | 6.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00223 | 95.9% | -0.2138% | 2.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00207 | -82.8% | -0.1710% | 2.1% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00170 | -92.8% | 0.1576% | -1.9% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00090 | 172.2% | 0.1557% | -1.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00090 | 168.1% | 0.1519% | -1.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00117 | 119.6% | -0.1403% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00086 | 151.2% | 0.1296% | -1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00159 | -81.2% | 0.1289% | -1.5% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00123 | 103.9% | 0.1283% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.57

- Top 1% of name-days: 32% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe -0.66 (return a year -1.79% against -1.60%).
- Against the market: long side -0.53% a year (Sharpe -0.30), short side -1.08% (Sharpe -0.58; positive = its names lagged the market); long share 33%. Raw: long 7.33%, short -8.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.48% | -0.37 | 0.33 |
| mid | 11% | -0.17% | -0.12 | 0.34 |
| high | 59% | -0.95% | -0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.084% | -5.2% | 987 |
| CCXI@2012-02-08 | CCXI | -0.069% | 4.3% | 159 |
| CARA@2014-01-31 | CARA | -0.064% | 4.0% | 609 |
| SGMO@2004-01-02 | SGMO | -0.060% | 3.7% | 754 |
| X@2004-01-02 | X | 0.058% | -3.6% | 1184 |
| LTHM@2018-10-11 | LTHM | -0.051% | 3.2% | 235 |
| BE@2018-07-25 | BE | 0.046% | -2.9% | 157 |
| VVUS@2004-01-02 | VVUS | -0.046% | 2.9% | 334 |
| OSTK@2004-01-02 | OSTK | 0.045% | -2.8% | 834 |
| SPWRA@2008-09-30 | SPWR | -0.044% | 2.7% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00362 | 172.2% | 0.6229% | -3.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00195 | 230.9% | 0.4498% | -2.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00433 | -84.5% | -0.3658% | 2.3% | yes |
| 2012-10-22 | OSG@2004-01-02 | OSG | -0.00578 | -62.2% | 0.3590% | -2.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00440 | 74.6% | -0.3282% | 2.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00329 | 92.6% | 0.3046% | -1.9% |  |
| 2020-07-01 | GEB@2004-01-02 | INO | 0.01127 | -26.8% | -0.3019% | 1.9% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00424 | -68.8% | -0.2914% | 1.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00452 | -61.9% | -0.2798% | 1.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00303 | 87.0% | -0.2635% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.11 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **94,649**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
