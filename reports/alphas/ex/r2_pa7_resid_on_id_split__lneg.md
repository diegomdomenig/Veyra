# r2_pa7_resid_on_id_split__lneg

PA7 with lambda -0.5: fade the overnight residual too.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.94 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.14 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 12% / 6% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 13.2% |
| cost-model cost a year | 4.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 1.01% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.96 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.00 | 0.94 |
| residual Sharpe after momentum and reversal | 0.94 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.99 |
| rank IC x 100 | -0.01 | 0.02 |
| IC t-stat | -0.08 | 0.13 |
| P&L t-stat, gross, unsmoothed | 2.26 | 2.05 |
| Sharpe, gross, best-net half-life | 0.83 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.23 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.11 | **0.94** | -0.12 | 0.56 | 0.61 |
| unsmoothed (h0) | 1.00 | 0.67 | -0.00 | 0.63 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.35 | -0.02 | -0.11 | 0.08 | 0.26 | -0.46 | -0.48 | -0.12 | -0.33 | 0.21 | 0.31 | 0.20 | 0.23 | -0.08 | 0.60 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.92 | 1.00 | -5.05% | 7.44% | 59.1% |
| 2 | -0.56 | 1.10 | -1.49% | 4.15% | 32.9% |
| 5 | -0.06 | 1.11 | -0.16% | 2.97% | 23.6% |
| 10 | 0.18 | 1.04 | 0.53% | 2.23% | 17.7% |
| 20 | 0.20 | 0.83 | 0.59% | 1.66% | 13.2% |
| 40 | 0.09 | 0.55 | 0.31% | 1.25% | 9.9% |
| 60 | 0.01 | 0.40 | 0.03% | 1.08% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.02 | 0.06 | -0.00 | -0.03 | -0.06 | 0.00 | 0.03 | 0.08 | 0.06 | 0.06 | -0.01 | -0.02 | -0.07 | -0.08 | -0.05 | -0.14 | -0.22 | -0.16 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 2.00 | 0.01 | 2.95 | -2.81 | 2.20 | 1.33 |
| 2013 | 0.14 | 1.04 | -1.26 | 2.22 | -4.20 | 0.34 | -0.70 |
| 2014 | -0.11 | 1.61 | -0.24 | 0.39 | -4.25 | 0.86 | -0.16 |
| 2015 | -0.04 | 0.46 | -1.24 | 0.86 | -4.00 | -0.51 | -1.28 |
| 2016 | -0.46 | 1.80 | -0.02 | -0.19 | -4.65 | 2.20 | 1.30 |
| 2017 | 0.46 | 0.90 | -1.37 | 2.00 | -4.27 | 0.43 | -0.59 |
| 2018 | 0.10 | 0.36 | -1.53 | 1.66 | -3.40 | -0.90 | -1.72 |
| 2019 | -0.62 | 0.91 | -0.90 | -0.95 | -6.05 | 1.42 | 0.61 |
| 2020 | 0.15 | 1.45 | 0.95 | 1.73 | 0.52 | 1.16 | 0.87 |
| 2021 | -0.06 | 1.94 | 0.89 | 1.11 | -1.55 | 1.39 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.11

- Top 1% of name-days: 73% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 3.09% against 3.06%).
- Against the market: long side 1.69% a year (Sharpe 1.15), short side 1.38% (Sharpe 0.97; positive = its names lagged the market); long share 55%. Raw: long 9.56%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.37% | 0.35 | 0.33 |
| mid | 47% | 1.43% | 1.27 | 0.33 |
| high | 41% | 1.26% | 0.99 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.037% | 1.2% | 1994 |
| GME@2004-01-02 | GME | 0.036% | 1.2% | 2199 |
| TGI@2004-01-02 | TGI | 0.029% | 1.0% | 2517 |
| BTE@2006-03-27 | BTE | -0.027% | -0.9% | 943 |
| PTCT@2013-06-20 | PTCT | 0.027% | 0.9% | 1784 |
| INSP@2004-01-02 | BCOR | -0.026% | -0.8% | 2517 |
| MTW@2004-01-02 | MTW | 0.026% | 0.8% | 2328 |
| GLNG@2004-01-02 | GLNG | 0.025% | 0.8% | 2517 |
| NAV@2004-01-02 | NAV | 0.024% | 0.8% | 2234 |
| PCG@2004-01-02 | PCG | 0.024% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00122 | 171.6% | 0.2088% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1945% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00156 | 112.4% | -0.1753% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00149 | 109.7% | 0.1637% | 0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00176 | -75.9% | 0.1337% | 0.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00133 | 95.9% | 0.1276% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00042 | 295.4% | -0.1247% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00131 | 95.1% | -0.1241% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00095 | 130.4% | 0.1241% | 0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00115 | 103.9% | 0.1194% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: 69% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 2.63% against 2.64%).
- Against the market: long side 1.41% a year (Sharpe 1.01), short side 1.23% (Sharpe 0.92; positive = its names lagged the market); long share 53%. Raw: long 9.29%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.43% | 0.42 | 0.33 |
| mid | 45% | 1.20% | 1.03 | 0.33 |
| high | 38% | 1.01% | 0.89 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.035% | -1.3% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.028% | 1.0% | 1448 |
| INSM@2004-01-02 | INSM | 0.027% | 1.0% | 1989 |
| TEX@2004-01-02 | TEX | 0.027% | 1.0% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.026% | -1.0% | 901 |
| GCO@2004-01-02 | GCO | 0.026% | 1.0% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.026% | 1.0% | 2390 |
| BAS@2005-12-09 | BAS | 0.026% | 1.0% | 1341 |
| CWEI@2004-01-02 |  | -0.025% | -1.0% | 1338 |
| W@2014-10-02 | W | -0.024% | -0.9% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00091 | 170.8% | 0.1558% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1482% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00111 | 109.7% | 0.1214% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00085 | 134.8% | -0.1140% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1138% | 0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00063 | 168.1% | 0.1055% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00110 | 95.1% | -0.1045% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00091 | 112.4% | -0.1023% | -0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00083 | 121.7% | 0.1009% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00069 | 145.0% | 0.1006% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.01 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **20,484**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
