# r2_in1_buy_scaled__bps1_h120

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases of at least 1 bp of market cap; size LB, decayed over 120 sessions.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 362% / 18% / 94% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0047 / 2.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.20% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.27 |
| residual Sharpe after momentum and reversal | 0.48 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.24 |
| rank IC x 100 | 0.60 | 0.03 |
| IC t-stat | 3.24 | 0.28 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.77 |
| Sharpe, gross, best-net half-life | 0.32 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.48** | -0.14 | 0.00 | 0.12 |
| unsmoothed (h0) | 0.27 | 0.47 | -0.16 | -0.02 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.17 | -0.05 | -0.14 | 0.07 | 0.02 | -0.32 | -0.03 | -0.24 | -0.06 | 0.20 | 0.25 | 0.12 | 0.28 | -0.14 | 0.20 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.27 | -0.26% | 0.52% | 4.1% |
| 2 | -0.16 | 0.19 | -0.30% | 0.43% | 3.4% |
| 5 | -0.15 | 0.19 | -0.28% | 0.40% | 3.1% |
| 10 | -0.12 | 0.20 | -0.24% | 0.37% | 3.0% |
| 20 | -0.06 | 0.25 | -0.12% | 0.35% | 2.8% |
| 40 | -0.00 | 0.31 | -0.01% | 0.33% | 2.6% |
| 60 | 0.01 | 0.32 | 0.03% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.60 | 0.60 | 0.60 | 0.60 | 0.60 | 0.61 | 0.60 | 0.59 | 0.59 | 0.60 | 0.61 | 0.62 | 0.62 | 0.64 | 0.62 | 0.61 | 0.61 | 0.62 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 0.37 | 0.00 | -0.21 | -0.68 | 0.37 | 0.00 |
| 2013 | 0.58 | 1.38 | 1.04 | 0.98 | 0.55 | 1.38 | 1.04 |
| 2014 | 1.24 | -0.19 | -0.53 | -1.37 | -1.80 | -0.19 | -0.53 |
| 2015 | 0.67 | -0.65 | -0.93 | -0.52 | -0.88 | -0.65 | -0.93 |
| 2016 | -0.05 | 1.85 | 1.56 | 1.69 | 1.29 | 1.85 | 1.56 |
| 2017 | 0.74 | 0.34 | 0.01 | 0.43 | 0.00 | 0.34 | 0.01 |
| 2018 | 0.30 | -0.32 | -0.65 | 0.26 | -0.19 | -0.32 | -0.65 |
| 2019 | 0.86 | 2.12 | 1.84 | 1.93 | 1.57 | 2.12 | 1.84 |
| 2020 | 0.51 | -1.00 | -1.29 | -0.21 | -0.60 | -1.00 | -1.29 |
| 2021 | 0.74 | -0.20 | -0.53 | -0.29 | -0.65 | -0.20 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: 362% of the gross P&L (18% of the absolute contributions); top 10 names: 94%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.66% against 0.59%).
- Against the market: long side 0.36% a year (Sharpe 0.16), short side 0.20% (Sharpe 0.13; positive = its names lagged the market); long share 65%. Raw: long 8.25%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.51% | 0.34 | 0.46 |
| mid | 25% | 0.15% | 0.12 | 0.34 |
| high | -11% | -0.07% | -0.09 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.104% | 17.6% | 2328 |
| ESPR@2013-06-26 | ESPR | 0.090% | 15.2% | 1762 |
| TSLA@2010-06-29 | TSLA | 0.066% | 11.1% | 2517 |
| TDG@2006-03-15 | TDG | 0.065% | 11.1% | 2517 |
| CD@2004-01-02 | CAR | 0.062% | 10.5% | 2517 |
| AMHC@2004-01-02 | TVTY | 0.060% | 10.2% | 2517 |
| RCAP@2013-06-05 | RCAP | -0.060% | -10.1% | 252 |
| AXSM@2015-11-19 | AXSM | 0.057% | 9.6% | 695 |
| BLUE@2013-06-19 | BLUE | 0.056% | 9.6% | 1868 |
| BLNK@2018-02-14 | BLNK | 0.056% | 9.6% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00258 | 199.7% | 0.5162% | 8.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00214 | 193.5% | 0.4133% | 7.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00279 | 119.6% | 0.3337% | 5.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00339 | 96.0% | 0.3250% | 5.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00164 | 172.2% | 0.2832% | 4.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00246 | 112.2% | 0.2763% | 4.7% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00371 | -73.9% | -0.2743% | -4.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00293 | 87.3% | 0.2562% | 4.3% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00345 | 72.4% | 0.2496% | 4.2% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00333 | -72.3% | -0.2408% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 595% of the gross P&L (20% of the absolute contributions); top 10 names: 138%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.64% against 0.51%).
- Against the market: long side 0.30% a year (Sharpe 0.11), short side 0.20% (Sharpe 0.11; positive = its names lagged the market); long share 60%. Raw: long 8.18%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 0.45% | 0.31 | 0.46 |
| mid | 54% | 0.28% | 0.22 | 0.33 |
| high | -42% | -0.22% | -0.28 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.095% | 18.5% | 2328 |
| ESPR@2013-06-26 | ESPR | 0.090% | 17.6% | 1762 |
| CCXI@2012-02-08 | CCXI | 0.075% | 14.5% | 483 |
| CWEI@2004-01-02 |  | 0.070% | 13.6% | 1340 |
| BLNK@2018-02-14 | BLNK | 0.068% | 13.2% | 336 |
| ARVN@2018-09-27 | ARVN | 0.066% | 12.8% | 525 |
| BZH@2004-01-02 | BZH | 0.063% | 12.3% | 2307 |
| RGS@2004-01-02 | RGS | 0.063% | 12.3% | 2390 |
| UPWK@2018-10-03 | UPWK | 0.061% | 11.9% | 568 |
| AMHC@2004-01-02 | TVTY | 0.060% | 11.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00238 | 193.5% | 0.4596% | 9.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00444 | 96.0% | 0.4263% | 8.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00209 | 199.7% | 0.4181% | 8.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00304 | 112.2% | 0.3415% | 6.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00345 | 95.1% | 0.3277% | 6.4% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00496 | -62.3% | -0.3091% | -6.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00324 | 87.7% | 0.2838% | 5.5% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00455 | 62.1% | 0.2824% | 5.5% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00438 | -64.0% | -0.2801% | -5.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00226 | 119.6% | 0.2699% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.58 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **14,044**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
