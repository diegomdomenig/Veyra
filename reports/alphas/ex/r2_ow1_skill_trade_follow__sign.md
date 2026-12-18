# r2_ow1_skill_trade_follow__sign

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled buyers minus sellers: sum (sk - 0.5) x sign.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.18 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 168% / 13% / 46% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / -0.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | -0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.17 | -0.45 |
| residual Sharpe after momentum and reversal | 0.13 | -0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | -0.23 |
| rank IC x 100 | 0.05 | 0.04 |
| IC t-stat | 1.21 | 0.74 |
| P&L t-stat, gross, unsmoothed | 0.58 | -1.45 |
| Sharpe, gross, best-net half-life | 0.22 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **0.13** | 0.00 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.17 | 0.16 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.03 | -0.05 | -0.01 | 0.09 | 0.02 | 0.01 | -0.10 | -0.06 | -0.04 | 0.02 | 0.03 | 0.09 | -0.01 | -0.05 | 0.04 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.52 | 0.17 | -1.49% | 1.41% | 11.2% |
| 2 | -0.86 | 0.18 | -0.84% | 0.77% | 6.1% |
| 5 | -0.69 | 0.17 | -0.67% | 0.59% | 4.7% |
| 10 | -0.59 | 0.16 | -0.58% | 0.49% | 3.9% |
| 20 | -0.52 | 0.14 | -0.53% | 0.42% | 3.3% |
| 40 | -0.41 | 0.16 | -0.43% | 0.35% | 2.8% |
| 60 | -0.32 | 0.22 | -0.34% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.05 | 0.06 | 0.05 | 0.05 | 0.06 | 0.06 | 0.05 | 0.06 | 0.07 | 0.05 | 0.07 | 0.07 | 0.06 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.94 | -1.51 | 0.52 | -1.26 | -0.94 | -1.51 |
| 2013 | -0.22 | 0.38 | -0.28 | -1.16 | -3.14 | 0.38 | -0.28 |
| 2014 | 0.38 | 1.08 | 0.48 | 0.89 | -1.02 | 1.08 | 0.48 |
| 2015 | 0.37 | 0.96 | 0.46 | 1.73 | -0.00 | 0.96 | 0.46 |
| 2016 | 0.07 | 0.13 | -0.45 | -0.05 | -1.92 | 0.13 | -0.45 |
| 2017 | 0.01 | 0.62 | -0.07 | -1.03 | -2.96 | 0.62 | -0.07 |
| 2018 | -0.02 | 0.20 | -0.44 | 0.03 | -1.85 | 0.20 | -0.44 |
| 2019 | 0.02 | -0.16 | -0.74 | -0.73 | -2.55 | -0.16 | -0.74 |
| 2020 | 0.03 | -0.71 | -1.15 | 0.72 | -0.53 | -0.71 | -1.15 |
| 2021 | -0.07 | 0.98 | 0.54 | 0.17 | -1.29 | 0.98 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: 168% of the gross P&L (13% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.18% against 0.23%).
- Against the market: long side 0.22% a year (Sharpe 0.21), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 106%. Raw: long 8.10%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 201% | 0.46% | 0.69 | 0.21 |
| mid | -68% | -0.16% | -0.18 | 0.29 |
| high | -33% | -0.08% | -0.08 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSFT@2004-01-02 | MSFT | 0.062% | 26.7% | 2517 |
| TMO@2004-01-02 | TMO | 0.051% | 22.0% | 2517 |
| SQ@2015-11-19 | SQ | -0.044% | -19.2% | 1279 |
| AAPL@2004-01-02 | AAPL | 0.037% | 16.2% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.036% | -15.6% | 2517 |
| MU@2004-01-02 | MU | 0.033% | 14.5% | 2517 |
| FCX@2004-01-02 | FCX | 0.033% | 14.2% | 2497 |
| SHOP@2015-05-21 | SHOP | -0.032% | -13.9% | 1407 |
| BR.Tw@2007-03-22 | BR | 0.032% | 13.7% | 2517 |
| CAT@2004-01-02 | CAT | -0.030% | -13.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00132 | 199.7% | 0.2646% | 11.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00109 | 112.4% | -0.1227% | -5.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00066 | 168.1% | 0.1113% | 4.8% |  |
| 2021-12-03 | DOCU@2018-04-27 | DOCU | 0.00246 | -42.2% | -0.1039% | -4.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00072 | 140.1% | -0.1008% | -4.4% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.00339 | 29.6% | 0.1004% | 4.4% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | 0.00258 | 38.3% | 0.0989% | 4.3% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00132 | 72.4% | 0.0958% | 4.2% |  |
| 2020-07-31 | PINS@2019-04-18 | PINS | -0.00246 | 36.1% | -0.0890% | -3.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00085 | 103.9% | 0.0879% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 59% of the gross P&L (13% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.15% against 0.17%).
- Against the market: long side 0.07% a year (Sharpe 0.06), short side 0.09% (Sharpe 0.09; positive = its names lagged the market); long share 42%. Raw: long 7.94%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | 0.19% | 0.29 | 0.20 |
| mid | -76% | -0.13% | -0.19 | 0.28 |
| high | 60% | 0.10% | 0.11 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCX@2004-01-02 | FCX | 0.074% | 44.2% | 2497 |
| MSFT@2004-01-02 | MSFT | 0.034% | 20.6% | 2517 |
| SQ@2015-11-19 | SQ | -0.034% | -20.3% | 1279 |
| VRX@2004-01-02 | BHC | 0.032% | 19.1% | 2517 |
| MU@2004-01-02 | MU | 0.031% | 18.4% | 2517 |
| EXPE@2005-08-09 | EXPE | -0.027% | -16.1% | 2517 |
| CMI@2004-01-02 | CMI | -0.026% | -15.7% | 2517 |
| AMAT@2004-01-02 | AMAT | 0.025% | 15.0% | 2517 |
| NBR@2004-01-02 | NBR | -0.025% | -14.9% | 2078 |
| TWTR@2013-11-07 | TWTR | -0.024% | -14.5% | 1803 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00082 | 193.5% | 0.1578% | 9.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00071 | 199.7% | 0.1426% | 8.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00111 | 112.4% | -0.1246% | -7.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00122 | 98.0% | 0.1195% | 7.1% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00212 | -50.5% | 0.1072% | 6.4% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.00218 | -48.7% | 0.1061% | 6.3% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | 0.00206 | 47.5% | 0.0981% | 5.9% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.00205 | 46.6% | -0.0955% | -5.7% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | 0.00195 | -47.8% | -0.0932% | -5.6% |  |
| 2021-12-03 | DOCU@2018-04-27 | DOCU | 0.00219 | -42.2% | -0.0924% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.06 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **16,060**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
