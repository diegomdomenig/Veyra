# r2_pa60_ll_dimson_multilag__agg_cl

PA60 with the cluster aggregate alone (lags 2-4 of the leave-one-out cluster mean net of market).

Family PX-A, catalogue idea PA60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.24** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.22 / -0.42 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.06 / -0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 149% / 16% / 66% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.60 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.89 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.26 |
| Sharpe, net, traded one session later | -1.71 |
| Sharpe, net of the cost model ($100M) | -4.70 |
| annual return, net of 5 bps | -3.14% |
| daily turnover | 19.3% |
| cost-model cost a year | 7.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / -0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.24 | -0.25 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.37 | -0.33 |
| residual Sharpe after momentum and reversal | -0.22 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.09 |
| rank IC x 100 | -0.03 | -0.03 |
| IC t-stat | -0.60 | -0.53 |
| P&L t-stat, gross, unsmoothed | -1.22 | -1.09 |
| Sharpe, gross, best-net half-life | -0.27 | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.89 | -1.80 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.24 | **-0.22** | 0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.37 | -0.42 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | -0.03 | -0.01 | 0.01 | -0.10 | 0.03 | 0.02 | 0.01 | 0.03 | -0.02 | -0.05 | -0.01 | -0.06 | 0.01 | 0.02 | -1.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -16.79 | -0.37 | -16.89% | 16.27% | 129.1% |
| 2 | -9.97 | -0.56 | -11.35% | 10.47% | 83.1% |
| 5 | -6.69 | -0.52 | -8.24% | 7.36% | 58.4% |
| 10 | -4.80 | -0.46 | -6.27% | 5.42% | 43.0% |
| 20 | -3.31 | -0.33 | -4.63% | 3.91% | 31.1% |
| 40 | -2.26 | -0.24 | -3.48% | 2.87% | 22.8% |
| 60 | -1.89 | -0.27 | -3.14% | 2.44% | 19.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | 0.06 | 0.03 | 0.01 | -0.02 | 0.08 | 0.03 | 0.01 | 0.00 | 0.01 | 0.02 | 0.01 | -0.10 | -0.01 | 0.02 | 0.04 | 0.02 | 0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.86 | -1.03 | -0.18 | -20.64 | 1.77 | -0.50 |
| 2013 | 0.05 | -0.64 | -3.76 | -0.51 | -21.44 | -0.65 | -3.13 |
| 2014 | -0.09 | -0.64 | -1.83 | 0.06 | -19.39 | -0.55 | -1.44 |
| 2015 | -0.10 | 0.04 | -2.02 | -0.65 | -18.90 | 0.02 | -1.70 |
| 2016 | 0.25 | -0.54 | -2.64 | 0.63 | -14.34 | -0.56 | -2.30 |
| 2017 | -0.03 | -2.02 | -4.63 | -0.29 | -20.20 | -2.05 | -4.20 |
| 2018 | -0.06 | 0.54 | -2.11 | -0.51 | -17.15 | 0.19 | -2.04 |
| 2019 | -0.16 | 1.16 | -1.07 | -1.38 | -17.86 | 1.05 | -0.72 |
| 2020 | -0.05 | -1.67 | -3.23 | -0.43 | -11.55 | -1.77 | -3.12 |
| 2021 | -0.20 | 0.63 | -1.81 | -0.56 | -15.71 | 0.55 | -1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.24

- Top 1% of name-days: 149% of the gross P&L (16% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.08% against -0.36%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side -0.36% (Sharpe -0.30; positive = its names lagged the market); long share -3%. Raw: long 7.87%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.09% | -0.10 | 0.33 |
| mid | 107% | -0.39% | -0.35 | 0.33 |
| high | -32% | 0.11% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.225% | 61.9% | 1816 |
| SPWRA@2008-09-30 | SPWR | -0.090% | 24.9% | 2282 |
| CVT@2013-08-09 |  | -0.056% | 15.5% | 160 |
| RAD@2004-01-02 | RAD | 0.049% | -13.5% | 1199 |
| INSM@2004-01-02 | INSM | 0.047% | -12.9% | 1904 |
| OSG@2004-01-02 | OSG | -0.044% | 12.2% | 210 |
| BTE@2006-03-27 | BTE | 0.043% | -11.7% | 943 |
| ENPH@2012-03-30 | ENPH | 0.039% | -10.8% | 713 |
| SIG@2004-11-16 | SIG | 0.038% | -10.6% | 2517 |
| SM@2004-01-02 | SM | -0.038% | 10.5% | 2169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00792 | 295.4% | -2.3396% | 64.6% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00988 | 65.4% | -0.6464% | 17.8% |  |
| 2014-06-18 | INSM@2004-01-02 | INSM | 0.01071 | 42.6% | 0.4567% | -12.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00266 | 168.1% | 0.4466% | -12.3% |  |
| 2019-12-19 | RAD@2004-01-02 | RAD | 0.00993 | 42.3% | 0.4200% | -11.6% |  |
| 2021-04-27 | NABI@2004-01-02 | VXRT | 0.00830 | 37.5% | 0.3110% | -8.6% |  |
| 2016-04-19 | AAOI@2013-09-26 | AAOI | 0.01057 | -27.3% | -0.2880% | 7.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00210 | 130.0% | -0.2731% | 7.5% |  |
| 2020-03-17 | OR@2016-07-06 | OR | 0.00872 | 27.1% | 0.2365% | -6.5% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.00591 | 37.6% | -0.2222% | 6.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 60% of the gross P&L (11% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -0.35% against -0.37%).
- Against the market: long side -0.21% a year (Sharpe -0.30), short side -0.16% (Sharpe -0.23; positive = its names lagged the market); long share 56%. Raw: long 7.67%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | 0.14% | 0.21 | 0.33 |
| mid | 53% | -0.20% | -0.30 | 0.33 |
| high | 84% | -0.31% | -0.52 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LRCX@2004-01-02 | LRCX | 0.029% | -7.7% | 2517 |
| AL@2011-04-19 | AL | -0.029% | 7.7% | 2276 |
| PENN@2004-01-02 | PENN | 0.028% | -7.5% | 2496 |
| ANF@2004-01-02 | ANF | 0.026% | -7.0% | 2517 |
| TEN@2004-01-02 | TEN | 0.026% | -6.9% | 2075 |
| SGMS@2004-01-02 | SGMS | 0.026% | -6.9% | 2517 |
| LITE@2015-08-04 | LITE | 0.026% | -6.8% | 1229 |
| SPWRA@2008-09-30 | SPWR | -0.025% | 6.8% | 2194 |
| GLNG@2004-01-02 | GLNG | 0.024% | -6.5% | 2494 |
| WRLD@2004-01-02 | WRLD | -0.024% | 6.3% | 2489 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00117 | 170.8% | -0.1990% | 5.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00109 | 120.1% | -0.1315% | 3.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00103 | 121.7% | -0.1249% | 3.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00079 | 146.0% | -0.1155% | 3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00067 | 151.2% | -0.1016% | 2.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00106 | 96.0% | 0.1015% | -2.7% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00121 | 78.7% | -0.0956% | 2.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00081 | 108.0% | -0.0880% | 2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00045 | 193.5% | 0.0875% | -2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00030 | 295.4% | -0.0872% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.01 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **90,561**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
