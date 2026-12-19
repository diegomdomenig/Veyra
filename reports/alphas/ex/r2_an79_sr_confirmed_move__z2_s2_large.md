# r2_an79_sr_confirmed_move__z2_s2_large

As z2_s2, ranks 1-1,000 only (market cap at t-1).

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.46 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.70 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -19% / 16% / 8% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.39 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.55% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.70 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.61 | 0.52 |
| residual Sharpe after momentum and reversal | 0.46 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.71 |
| rank IC x 100 | 0.12 | 0.16 |
| IC t-stat | 2.39 | 2.60 |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.73 |
| Sharpe, gross, best-net half-life | 0.65 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.67 | **0.46** | 0.10 | 0.09 | 0.10 |
| unsmoothed (h0) | 0.61 | 0.21 | 0.16 | 0.29 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.09 | 0.08 | -0.00 | -0.01 | 0.08 | 0.23 | -0.17 | 0.18 | 0.04 | -0.14 | -0.06 | -0.00 | -0.03 | 0.15 | 0.13 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.61 | -1.92% | 3.27% | 25.9% |
| 2 | -0.41 | 0.50 | -1.01% | 1.99% | 15.8% |
| 5 | -0.29 | 0.47 | -0.65% | 1.45% | 11.5% |
| 10 | -0.12 | 0.53 | -0.25% | 1.07% | 8.5% |
| 20 | 0.10 | 0.64 | 0.19% | 0.76% | 6.1% |
| 40 | 0.22 | 0.67 | 0.40% | 0.56% | 4.4% |
| 60 | 0.23 | 0.65 | 0.40% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.12 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.08 | 0.12 | 0.09 | 0.08 | 0.10 | 0.13 | 0.17 | 0.17 | 0.12 | 0.08 | 0.12 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.17 | 0.68 | -0.07 | -1.67 | 0.85 | 0.42 |
| 2013 | 0.38 | 1.66 | 0.99 | 1.88 | -0.30 | 1.52 | 0.91 |
| 2014 | 0.21 | 0.11 | -0.37 | -0.35 | -1.93 | 0.38 | -0.07 |
| 2015 | -0.12 | 0.56 | 0.12 | -0.56 | -2.07 | 0.38 | -0.01 |
| 2016 | 0.29 | 1.44 | 0.94 | 1.75 | 0.41 | 1.36 | 0.89 |
| 2017 | 0.06 | 0.67 | 0.14 | 0.85 | -0.85 | 0.75 | 0.25 |
| 2018 | -0.16 | 1.18 | 0.63 | 0.02 | -2.00 | 1.08 | 0.57 |
| 2019 | 0.20 | -0.83 | -1.28 | 1.66 | 0.17 | -0.98 | -1.40 |
| 2020 | 0.04 | -0.18 | -0.55 | 0.44 | -0.35 | -0.17 | -0.52 |
| 2021 | 0.25 | 1.56 | 1.22 | 0.98 | -0.15 | 1.65 | 1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.67

- Top 1% of name-days: -19% of the gross P&L (16% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.23% against 1.21%).
- Against the market: long side 0.67% a year (Sharpe 0.29), short side 0.55% (Sharpe 0.26; positive = its names lagged the market); long share 55%. Raw: long 8.53%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.09% | 0.34 | 0.03 |
| mid | -9% | -0.11% | -0.14 | 0.26 |
| high | 102% | 1.23% | 0.81 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.120% | 9.9% | 2517 |
| VRX@2004-01-02 | BHC | 0.069% | 5.8% | 2517 |
| Z@2011-07-20 | Z | 0.066% | 5.4% | 2119 |
| ENDP@2004-01-02 | ENDP | -0.063% | -5.3% | 1865 |
| KSS@2004-01-02 | KSS | 0.052% | 4.3% | 2517 |
| NVCR@2015-10-02 | NVCR | -0.051% | -4.2% | 834 |
| MEOH@2004-01-02 | MEOH | -0.050% | -4.2% | 2345 |
| ENPH@2012-03-30 | ENPH | -0.049% | -4.1% | 610 |
| NBL@2004-01-02 |  | 0.048% | 4.0% | 2224 |
| ABY@2014-06-13 | AY | -0.047% | -3.9% | 1656 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00339 | 69.2% | 0.2344% | 1.9% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | 0.00592 | -39.2% | -0.2318% | -1.9% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00394 | 57.8% | -0.2279% | -1.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00394 | -51.5% | 0.2030% | 1.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00258 | 74.6% | -0.1921% | -1.6% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.00419 | 45.4% | -0.1903% | -1.6% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00305 | 61.9% | -0.1888% | -1.6% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00313 | 59.1% | 0.1849% | 1.5% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00278 | -66.0% | 0.1836% | 1.5% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00367 | 48.1% | 0.1769% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: 6% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.67% against 1.60%).
- Against the market: long side 0.36% a year (Sharpe 0.12), short side 1.27% (Sharpe 0.47; positive = its names lagged the market); long share 22%. Raw: long 8.21%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.07% | 0.14 | 0.02 |
| mid | -7% | -0.11% | -0.09 | 0.25 |
| high | 103% | 1.64% | 0.75 | 0.72 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.143% | 8.9% | 695 |
| SPLK@2012-04-19 | SPLK | -0.089% | -5.6% | 1005 |
| WDC@2004-01-02 | WDC | 0.089% | 5.6% | 1230 |
| FTNT@2009-11-18 | FTNT | 0.075% | 4.7% | 1245 |
| MRNA@2018-12-07 | MRNA | -0.075% | -4.7% | 223 |
| IPOA@2017-09-29 | SPCE | 0.075% | 4.7% | 109 |
| W@2014-10-02 | W | 0.075% | 4.7% | 721 |
| FTCH@2018-09-21 | FTCH | 0.073% | 4.6% | 258 |
| RUN@2015-08-05 | RUN | -0.072% | -4.5% | 221 |
| MYOK@2015-10-29 | MYOK | -0.067% | -4.2% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-29 | STX@2004-01-02 | STX | -0.02523 | -19.1% | 0.4811% | 3.0% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00687 | -62.2% | -0.4271% | -2.7% |  |
| 2020-07-09 | FTCH@2018-09-21 | FTCH | 0.03031 | 13.9% | 0.4221% | 2.6% |  |
| 2019-01-07 | SAGE@2014-07-18 | SAGE | 0.00962 | 42.7% | 0.4107% | 2.6% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.00893 | 45.6% | -0.4072% | -2.5% |  |
| 2016-03-22 | AKN@2004-11-24 | AKRX | 0.00941 | 40.6% | 0.3820% | 2.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00492 | 74.3% | -0.3655% | -2.3% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00675 | -51.5% | 0.3471% | 2.2% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00584 | 57.8% | -0.3376% | -2.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00450 | 74.6% | -0.3357% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.03 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **94,789**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
