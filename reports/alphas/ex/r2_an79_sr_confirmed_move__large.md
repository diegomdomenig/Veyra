# r2_an79_sr_confirmed_move__large

As main, ranks 1-1,000 only (market cap at t-1).

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.42 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.64 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -16% / 17% / 25% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.67 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.17 |
| residual Sharpe after momentum and reversal | 0.42 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.69 |
| rank IC x 100 | 0.08 | 0.08 |
| IC t-stat | 1.66 | 1.50 |
| P&L t-stat, gross, unsmoothed | 1.10 | 0.57 |
| Sharpe, gross, best-net half-life | 0.61 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.62 | **0.42** | 0.17 | 0.06 | 0.18 |
| unsmoothed (h0) | 0.34 | 0.06 | 0.20 | 0.19 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.02 | 0.14 | -0.01 | -0.02 | 0.05 | 0.40 | -0.12 | 0.25 | 0.06 | -0.21 | -0.15 | -0.10 | -0.12 | 0.21 | 0.21 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.34 | -2.52% | 3.35% | 26.6% |
| 2 | -0.55 | 0.22 | -1.63% | 2.04% | 16.2% |
| 5 | -0.38 | 0.28 | -0.97% | 1.45% | 11.5% |
| 10 | -0.14 | 0.43 | -0.32% | 1.04% | 8.3% |
| 20 | 0.09 | 0.57 | 0.19% | 0.72% | 5.7% |
| 40 | 0.22 | 0.62 | 0.43% | 0.52% | 4.1% |
| 60 | 0.25 | 0.61 | 0.46% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.07 | 0.06 | 0.04 | 0.06 | 0.07 | 0.08 | 0.10 | 0.10 | 0.11 | 0.11 | 0.13 | 0.13 | 0.14 | 0.15 | 0.14 | 0.14 | 0.13 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.43 | 0.01 | -0.24 | -1.48 | 0.24 | -0.13 |
| 2013 | 0.02 | 1.34 | 0.74 | 0.09 | -1.64 | 1.26 | 0.73 |
| 2014 | -0.10 | 1.35 | 0.86 | -0.01 | -1.31 | 1.70 | 1.24 |
| 2015 | -0.00 | 0.85 | 0.40 | -0.85 | -2.12 | 0.66 | 0.24 |
| 2016 | 0.25 | 0.74 | 0.32 | 1.43 | 0.45 | 0.63 | 0.23 |
| 2017 | -0.05 | -0.18 | -0.70 | 0.36 | -1.06 | -0.01 | -0.52 |
| 2018 | 0.06 | 1.43 | 0.97 | 0.83 | -0.81 | 1.29 | 0.86 |
| 2019 | 0.21 | -1.03 | -1.39 | 0.61 | -0.59 | -1.13 | -1.46 |
| 2020 | -0.01 | 0.23 | -0.11 | 0.07 | -0.68 | 0.33 | 0.01 |
| 2021 | 0.37 | 1.42 | 1.14 | 0.91 | -0.02 | 1.47 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.62

- Top 1% of name-days: -16% of the gross P&L (17% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.22% against 1.19%).
- Against the market: long side 0.81% a year (Sharpe 0.33), short side 0.40% (Sharpe 0.19; positive = its names lagged the market); long share 67%. Raw: long 8.67%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.12% | 0.45 | 0.03 |
| mid | 1% | 0.01% | 0.01 | 0.25 |
| high | 89% | 1.06% | 0.65 | 0.72 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.125% | 10.5% | 2517 |
| FB@2012-05-18 | FB | 0.067% | 5.6% | 2122 |
| ENDP@2004-01-02 | ENDP | -0.060% | -5.0% | 1865 |
| ADBE@2004-01-02 | ADBE | 0.057% | 4.7% | 2517 |
| KRNT@2015-04-02 | KRNT | 0.056% | 4.7% | 452 |
| Z@2011-07-20 | Z | 0.055% | 4.6% | 2117 |
| NFX@2004-01-02 |  | 0.050% | 4.2% | 1801 |
| PLUG@2004-01-02 | PLUG | -0.050% | -4.2% | 353 |
| BTE@2006-03-27 | BTE | -0.049% | -4.1% | 306 |
| KSS@2004-01-02 | KSS | 0.048% | 4.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00346 | 74.6% | -0.2578% | -2.2% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.00558 | 45.4% | -0.2531% | -2.1% |  |
| 2016-01-22 | GLNG@2004-01-02 | GLNG | 0.00499 | 50.7% | 0.2528% | 2.1% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00347 | 69.2% | 0.2398% | 2.0% |  |
| 2017-11-01 | EVHC@2013-08-14 | EVHC | 0.00693 | -34.2% | -0.2371% | -2.0% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00454 | -51.5% | 0.2338% | 2.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00248 | 92.6% | 0.2293% | 1.9% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00456 | 48.1% | 0.2194% | 1.8% |  |
| 2020-07-31 | PINS@2019-04-18 | PINS | -0.00592 | 36.1% | -0.2139% | -1.8% |  |
| 2014-02-07 | ICPT@2012-10-11 | ICPT | 0.01255 | 17.0% | 0.2138% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -77% of the gross P&L (14% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.14% against 1.08%).
- Against the market: long side 1.16% a year (Sharpe 0.34), short side -0.04% (Sharpe -0.01; positive = its names lagged the market); long share 104%. Raw: long 8.99%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.04% | -0.06 | 0.03 |
| mid | -17% | -0.18% | -0.11 | 0.25 |
| high | 121% | 1.31% | 0.48 | 0.72 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTCH@2018-09-21 | FTCH | 0.212% | 19.6% | 126 |
| SPLK@2012-04-19 | SPLK | -0.178% | -16.4% | 640 |
| TSLA@2010-06-29 | TSLA | 0.151% | 13.9% | 425 |
| SAM@2004-01-02 | SAM | -0.134% | -12.4% | 493 |
| ORCL@2004-01-02 | ORCL | -0.126% | -11.7% | 620 |
| FTNT@2009-11-18 | FTNT | 0.123% | 11.4% | 857 |
| ADBE@2004-01-02 | ADBE | 0.123% | 11.4% | 716 |
| ALNY@2004-05-28 | ALNY | 0.119% | 11.0% | 597 |
| MEOH@2004-01-02 | MEOH | -0.110% | -10.1% | 638 |
| GMCR@2004-01-02 | GMCR | 0.106% | 9.8% | 289 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-01-07 | APA@2004-01-02 | APA | -0.03774 | 26.8% | -1.0113% | -9.4% |  |
| 2020-07-09 | FTCH@2018-09-21 | FTCH | 0.06088 | 13.9% | 0.8480% | 7.8% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01773 | 45.6% | -0.8088% | -7.5% |  |
| 2016-04-06 | VRX@2004-01-02 | VRX | -0.04107 | 18.9% | -0.7776% | -7.2% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.01204 | -62.2% | -0.7486% | -6.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01434 | -51.5% | 0.7381% | 6.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00931 | 74.6% | -0.6943% | -6.4% |  |
| 2020-07-24 | SAM@2004-01-02 | SAM | -0.02581 | 25.7% | -0.6621% | -6.1% |  |
| 2016-04-29 | STX@2004-01-02 | STX | -0.03440 | -19.1% | 0.6561% | 6.1% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00820 | 71.9% | 0.5897% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.00 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **94,579**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
