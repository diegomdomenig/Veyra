# r2_pa7_resid_on_id_split__tri_lneg

Minus the 60-session kernel of the intraday residual minus 0.5 x that of the overnight residual (fade both).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.02 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.38 / 1.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.07 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 1.13% |
| daily turnover | 10.2% |
| cost-model cost a year | 2.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 1.35% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 0.80 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.26 | 0.80 |
| residual Sharpe after momentum and reversal | 1.02 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 1.38 | 0.85 |
| rank IC x 100 | 0.24 | 0.23 |
| IC t-stat | 2.40 | 2.04 |
| P&L t-stat, gross, unsmoothed | 3.07 | 2.26 |
| Sharpe, gross, best-net half-life | 1.28 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.28 |
| best-net half-life | 5 | 60 |
| style R² | 0.38 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.32 | **1.02** | 0.05 | 0.39 | 0.42 |
| unsmoothed (h0) | 1.26 | 0.95 | 0.07 | 0.50 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.29 | 0.03 | -0.10 | 0.07 | 0.23 | 0.10 | -0.53 | 0.12 | -0.15 | -0.01 | 0.12 | 0.05 | 0.09 | 0.08 | 0.38 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 1.26 | -0.65% | 3.65% | 28.9% |
| 2 | 0.45 | 1.32 | 1.02% | 1.72% | 13.7% |
| 5 | 0.54 | 1.28 | 1.13% | 1.28% | 10.2% |
| 10 | 0.49 | 1.16 | 0.99% | 1.09% | 8.7% |
| 20 | 0.43 | 1.03 | 0.87% | 0.97% | 7.7% |
| 40 | 0.37 | 0.90 | 0.78% | 0.90% | 7.1% |
| 60 | 0.36 | 0.87 | 0.79% | 0.86% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.23 | 0.26 | 0.24 | 0.22 | 0.20 | 0.17 | 0.15 | 0.14 | 0.13 | 0.14 | 0.10 | 0.11 | 0.07 | 0.08 | 0.09 | 0.07 | 0.03 | 0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.57 | -0.11 | 1.74 | -1.54 | 1.78 | 0.50 |
| 2013 | 0.35 | 1.81 | 0.00 | 2.03 | -1.51 | 1.54 | 0.11 |
| 2014 | 0.45 | 1.19 | -0.23 | 1.18 | -1.49 | 0.52 | -0.62 |
| 2015 | 0.22 | 1.16 | -0.35 | 1.49 | -1.42 | 0.47 | -0.68 |
| 2016 | 0.28 | 1.85 | 0.60 | 1.51 | -0.94 | 1.63 | 0.67 |
| 2017 | 0.23 | 0.69 | -0.94 | 0.75 | -2.48 | 1.00 | -0.26 |
| 2018 | 0.41 | 2.26 | 0.83 | 2.92 | 0.14 | 1.67 | 0.57 |
| 2019 | -0.51 | -0.42 | -1.79 | -1.05 | -3.74 | 0.08 | -1.00 |
| 2020 | 0.50 | 2.01 | 1.63 | 1.99 | 1.36 | 2.06 | 1.73 |
| 2021 | 0.36 | 2.41 | 1.52 | 2.09 | 0.51 | 2.43 | 1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.32

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 3.05% against 3.00%).
- Against the market: long side 1.54% a year (Sharpe 1.31), short side 1.46% (Sharpe 1.22; positive = its names lagged the market); long share 51%. Raw: long 9.42%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.82% | 0.90 | 0.33 |
| mid | 39% | 1.18% | 1.12 | 0.33 |
| high | 33% | 1.00% | 0.98 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.042% | 1.4% | 1985 |
| TGI@2004-01-02 | TGI | 0.036% | 1.2% | 2517 |
| GBX@2004-01-02 | GBX | 0.032% | 1.1% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.032% | 1.1% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.030% | 1.0% | 1775 |
| GKOS@2015-06-25 | GKOS | 0.028% | 1.0% | 1293 |
| GME@2004-01-02 | GME | 0.028% | 0.9% | 2183 |
| KMRT@2004-01-02 | SHLD | -0.028% | -0.9% | 1490 |
| ASF@2004-01-02 | NSP | -0.027% | -0.9% | 2517 |
| LL@2007-11-09 | LL | 0.027% | 0.9% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00112 | 170.8% | 0.1908% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1672% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1533% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00075 | 193.5% | -0.1458% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00078 | 168.1% | -0.1316% | -0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00113 | 112.2% | -0.1270% | -0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00121 | 103.9% | 0.1259% | 0.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00066 | 172.2% | -0.1135% | -0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00072 | 151.2% | -0.1083% | -0.4% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00202 | 52.8% | -0.1064% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.26

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.32 (return a year 3.28% against 3.24%).
- Against the market: long side 1.69% a year (Sharpe 1.27), short side 1.55% (Sharpe 1.17; positive = its names lagged the market); long share 52%. Raw: long 9.57%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.87% | 0.92 | 0.33 |
| mid | 38% | 1.25% | 1.05 | 0.33 |
| high | 35% | 1.12% | 1.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.048% | 1.5% | 1981 |
| GBX@2004-01-02 | GBX | 0.034% | 1.1% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.034% | 1.0% | 2517 |
| TGI@2004-01-02 | TGI | 0.030% | 0.9% | 2517 |
| ASF@2004-01-02 | NSP | -0.029% | -0.9% | 2517 |
| KMRT@2004-01-02 | SHLD | -0.029% | -0.9% | 1490 |
| CSTM@2013-05-23 | CSTM | 0.029% | 0.9% | 1551 |
| TK@2004-01-02 | TK | -0.028% | -0.9% | 1742 |
| LL@2007-11-09 | LL | 0.028% | 0.9% | 2075 |
| GKOS@2015-06-25 | GKOS | 0.028% | 0.9% | 1293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00109 | 170.8% | 0.1857% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1628% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00124 | 103.9% | 0.1289% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00043 | 295.4% | -0.1280% | -0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00075 | 168.1% | -0.1260% | -0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00107 | 112.2% | -0.1200% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1158% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1150% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00119 | 95.1% | -0.1132% | -0.3% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00192 | 52.8% | -0.1016% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.22 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **21,548**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
