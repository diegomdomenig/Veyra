# r2_pa3_voltime_resid_s__etf_tri0

Minus the centred linear 60-session kernel of PA1's out-of-sample ETF residual over sd (control, no volume).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.58 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.98 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.15 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 9.8% |
| cost-model cost a year | 2.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.91% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.68 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.88 | 0.66 |
| residual Sharpe after momentum and reversal | 0.58 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.70 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 1.36 | 1.38 |
| P&L t-stat, gross, unsmoothed | 2.15 | 1.81 |
| Sharpe, gross, best-net half-life | 0.95 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.22 |
| best-net half-life | 5 | 60 |
| style R² | 0.32 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.95 | **0.58** | 0.05 | 0.35 | 0.39 |
| unsmoothed (h0) | 0.88 | 0.44 | 0.06 | 0.47 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.26 | 0.04 | -0.11 | 0.07 | 0.18 | 0.09 | -0.49 | 0.13 | -0.08 | -0.02 | 0.10 | 0.00 | -0.02 | 0.07 | 0.32 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.88 | -1.44% | 3.35% | 26.6% |
| 2 | 0.07 | 0.95 | 0.15% | 1.62% | 12.8% |
| 5 | 0.18 | 0.95 | 0.34% | 1.23% | 9.8% |
| 10 | 0.14 | 0.86 | 0.25% | 1.08% | 8.6% |
| 20 | 0.10 | 0.78 | 0.18% | 1.00% | 7.9% |
| 40 | 0.13 | 0.77 | 0.25% | 0.95% | 7.5% |
| 60 | 0.16 | 0.77 | 0.31% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.14 | 0.16 | 0.17 | 0.17 | 0.16 | 0.14 | 0.11 | 0.08 | 0.09 | 0.11 | 0.09 | 0.09 | 0.07 | 0.08 | 0.09 | 0.06 | 0.03 | 0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.78 | -0.93 | 1.25 | -2.02 | 0.74 | -0.61 |
| 2013 | 0.06 | 0.22 | -1.54 | 0.51 | -2.90 | 0.07 | -1.32 |
| 2014 | 0.27 | 1.27 | -0.21 | 1.12 | -1.58 | 0.55 | -0.64 |
| 2015 | 0.15 | 0.75 | -0.65 | 1.01 | -1.73 | 0.06 | -1.01 |
| 2016 | 0.03 | 0.95 | -0.24 | 0.56 | -1.73 | 0.78 | -0.17 |
| 2017 | 0.13 | 0.36 | -1.20 | 0.44 | -2.46 | 0.51 | -0.75 |
| 2018 | 0.22 | 1.70 | 0.32 | 2.07 | -0.57 | 1.36 | 0.26 |
| 2019 | -0.52 | -0.54 | -1.79 | -1.23 | -3.58 | 0.11 | -0.92 |
| 2020 | 0.43 | 1.66 | 1.27 | 1.67 | 1.04 | 1.79 | 1.42 |
| 2021 | 0.42 | 2.05 | 1.20 | 1.62 | 0.13 | 2.41 | 1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.95

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.03% against 2.02%).
- Against the market: long side 1.04% a year (Sharpe 0.98), short side 0.98% (Sharpe 0.83; positive = its names lagged the market); long share 51%. Raw: long 8.89%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.47% | 0.52 | 0.33 |
| mid | 38% | 0.76% | 0.78 | 0.33 |
| high | 39% | 0.79% | 0.80 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.035% | 1.8% | 2517 |
| LL@2007-11-09 | LL | 0.031% | 1.5% | 2075 |
| INSM@2004-01-02 | INSM | 0.031% | 1.5% | 2006 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.5% | 1558 |
| TK@2004-01-02 | TK | -0.028% | -1.4% | 1742 |
| PTCT@2013-06-20 | PTCT | 0.027% | 1.4% | 1777 |
| HP@2004-01-02 | HP | 0.026% | 1.3% | 2517 |
| GBX@2004-01-02 | GBX | 0.025% | 1.2% | 2517 |
| GME@2004-01-02 | GME | 0.025% | 1.2% | 2189 |
| KRB@2004-01-02 | VIAC | -0.024% | -1.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00098 | 170.8% | 0.1667% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00075 | 193.5% | -0.1457% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00124 | 112.2% | -0.1393% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00112 | 108.0% | -0.1214% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00070 | 171.6% | 0.1204% | 0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00133 | 74.6% | 0.0989% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00033 | 295.4% | -0.0972% | -0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00041 | 230.9% | -0.0940% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00070 | 130.4% | 0.0907% | 0.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00105 | 84.4% | -0.0885% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.88

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.16% against 2.16%).
- Against the market: long side 1.12% a year (Sharpe 0.92), short side 1.04% (Sharpe 0.78; positive = its names lagged the market); long share 52%. Raw: long 8.97%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.56% | 0.58 | 0.33 |
| mid | 35% | 0.75% | 0.70 | 0.33 |
| high | 39% | 0.84% | 0.79 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSTM@2013-05-23 | CSTM | 0.038% | 1.7% | 1558 |
| GLNG@2004-01-02 | GLNG | 0.037% | 1.7% | 2517 |
| INSM@2004-01-02 | INSM | 0.037% | 1.7% | 2002 |
| LL@2007-11-09 | LL | 0.034% | 1.6% | 2075 |
| TK@2004-01-02 | TK | -0.030% | -1.4% | 1742 |
| GBX@2004-01-02 | GBX | 0.028% | 1.3% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.025% | -1.2% | 1423 |
| UIS@2004-01-02 | UIS | -0.024% | -1.1% | 2517 |
| DERM@2014-10-03 | DERM | -0.023% | -1.1% | 786 |
| KRB@2004-01-02 | VIAC | -0.023% | -1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00095 | 170.8% | 0.1624% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00114 | 112.2% | -0.1277% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00067 | 171.6% | 0.1142% | 0.5% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00060 | 188.8% | 0.1137% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 130.4% | 0.1091% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00096 | 108.0% | -0.1036% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00103 | 95.1% | -0.0978% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00031 | 295.4% | -0.0912% | -0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00053 | 168.1% | -0.0895% | -0.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00120 | 74.6% | 0.0892% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.06 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **2,928**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
