# r2_fc63_asset_growth_by_funding__ctrl_ag

Control: plain asset growth, -SD4(AX) / AX[4], every name, at the 10-Q; state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.19 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.26 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -364% / 13% / -15% |
| rank IC (1 session ahead), mean | -0.0040 |
| IC information ratio, annualised | -1.10 |
| IC t-stat (Newey-West, 10 lags) | -3.29 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0040 / -3.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / -0.63% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | 0.01 |
| residual Sharpe after momentum and reversal | 0.19 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.26 | -0.00 |
| rank IC x 100 | -0.40 | -0.31 |
| IC t-stat | -3.29 | -2.19 |
| P&L t-stat, gross, unsmoothed | -0.66 | 0.04 |
| Sharpe, gross, best-net half-life | -0.15 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.15 | **0.19** | -0.33 | -0.07 | 0.37 |
| unsmoothed (h0) | -0.22 | 0.14 | -0.35 | -0.07 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | -0.30 | -0.02 | 0.01 | -0.16 | -0.58 | 0.11 | -0.65 | 0.07 | 0.42 | 0.42 | 0.32 | 0.45 | -0.49 | 0.74 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | -0.22 | -1.19% | 0.41% | 3.3% |
| 2 | -0.49 | -0.24 | -1.18% | 0.35% | 2.8% |
| 5 | -0.49 | -0.25 | -1.18% | 0.33% | 2.6% |
| 10 | -0.49 | -0.26 | -1.18% | 0.32% | 2.5% |
| 20 | -0.47 | -0.24 | -1.13% | 0.30% | 2.4% |
| 40 | -0.41 | -0.19 | -1.00% | 0.29% | 2.3% |
| 60 | -0.37 | -0.15 | -0.91% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.40 | -0.41 | -0.42 | -0.42 | -0.42 | -0.42 | -0.42 | -0.42 | -0.41 | -0.41 | -0.40 | -0.40 | -0.40 | -0.39 | -0.40 | -0.41 | -0.42 | -0.42 | -0.42 | -0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.44 | 1.04 | 1.22 | 0.69 | 1.44 | 1.04 |
| 2013 | -0.13 | 0.63 | 0.24 | 0.35 | -0.15 | 0.63 | 0.24 |
| 2014 | -0.05 | 0.19 | -0.15 | -0.31 | -0.73 | 0.19 | -0.15 |
| 2015 | -1.02 | -1.44 | -1.65 | -1.27 | -1.52 | -1.44 | -1.65 |
| 2016 | 0.59 | 2.27 | 2.06 | 2.60 | 2.33 | 2.27 | 2.06 |
| 2017 | -0.91 | -1.38 | -1.66 | -1.12 | -1.45 | -1.38 | -1.66 |
| 2018 | -0.41 | -0.40 | -0.67 | -0.59 | -0.94 | -0.40 | -0.67 |
| 2019 | -0.90 | -0.89 | -1.13 | -0.90 | -1.19 | -0.89 | -1.13 |
| 2020 | -1.33 | -2.07 | -2.24 | -2.03 | -2.24 | -2.07 | -2.24 |
| 2021 | -0.01 | 1.05 | 0.91 | 0.78 | 0.59 | 1.05 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.15

- Top 1% of name-days: -364% of the gross P&L (13% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.63% against -0.38%).
- Against the market: long side 0.26% a year (Sharpe 0.21), short side -0.63% (Sharpe -0.38; positive = its names lagged the market); long share -70%. Raw: long 8.12%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -67% | 0.25% | 0.25 | 0.34 |
| mid | 170% | -0.64% | -0.52 | 0.34 |
| high | -3% | 0.01% | 0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.078% | -20.6% | 2285 |
| STRP@2013-08-01 |  | 0.062% | -16.4% | 565 |
| AVII@2004-01-02 | SRPT | 0.046% | -12.0% | 2328 |
| NFLX@2004-01-02 | NFLX | -0.044% | 11.6% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.043% | 11.4% | 989 |
| SEDG@2015-03-26 | SEDG | -0.041% | 10.8% | 1421 |
| ESPR@2013-06-26 | ESPR | 0.035% | -9.4% | 1762 |
| TSLA@2010-06-29 | TSLA | -0.035% | 9.2% | 2478 |
| CLF@2004-01-02 | CLF | -0.035% | 9.2% | 2223 |
| AMHC@2004-01-02 | TVTY | 0.034% | -9.0% | 2466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00188 | 199.7% | 0.3760% | -9.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00091 | 281.1% | -0.2564% | 6.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00128 | 193.5% | 0.2483% | -6.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2270% | -6.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00134 | 151.2% | 0.2020% | -5.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00205 | 95.2% | 0.1955% | -5.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00113 | 172.2% | 0.1939% | -5.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00105 | 168.1% | 0.1762% | -4.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00124 | 134.8% | 0.1670% | -4.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00166 | 95.9% | 0.1592% | -4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: -158% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -0.71% against -0.52%).
- Against the market: long side 0.07% a year (Sharpe 0.06), short side -0.59% (Sharpe -0.35; positive = its names lagged the market); long share -14%. Raw: long 7.93%, short -8.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | 0.22% | 0.21 | 0.34 |
| mid | 104% | -0.54% | -0.42 | 0.34 |
| high | 38% | -0.20% | -0.17 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.083% | -15.7% | 2285 |
| STRP@2013-08-01 |  | 0.050% | -9.5% | 565 |
| TSLA@2010-06-29 | TSLA | -0.041% | 7.9% | 2420 |
| CLF@2004-01-02 | CLF | -0.041% | 7.8% | 2223 |
| NFLX@2004-01-02 | NFLX | -0.038% | 7.2% | 2517 |
| AVII@2004-01-02 | SRPT | 0.036% | -6.8% | 2328 |
| ENPH@2012-03-30 | ENPH | -0.035% | 6.7% | 989 |
| SEDG@2015-03-26 | SEDG | -0.035% | 6.6% | 1421 |
| MNK@2013-07-01 | MNK | -0.034% | 6.5% | 1275 |
| ICPT@2012-10-11 | ICPT | -0.034% | 6.4% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00148 | 199.7% | 0.2964% | -5.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 230.9% | 0.2469% | -4.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00086 | 281.1% | -0.2424% | 4.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00106 | 193.5% | 0.2059% | -3.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00118 | 168.1% | 0.1988% | -3.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00105 | 172.2% | 0.1816% | -3.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00169 | 103.9% | 0.1754% | -3.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00181 | 95.2% | 0.1725% | -3.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00125 | 134.8% | 0.1680% | -3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00108 | 151.2% | 0.1633% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.32 | -0.49 |

## Trials

Trials in this window, every evaluation counted: **88,048**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
