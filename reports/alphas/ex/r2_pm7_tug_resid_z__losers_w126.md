# r2_pm7_tug_resid_z__losers_w126

Main among past losers only, legs over 6-1 (loser split stays 12-1).

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.87 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.86 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 16% / 17% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.35 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 1.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.47 | 0.01 |
| residual Sharpe after momentum and reversal | 0.87 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.29 |
| rank IC x 100 | 0.14 | 0.19 |
| IC t-stat | 2.35 | 2.19 |
| P&L t-stat, gross, unsmoothed | 1.39 | 0.02 |
| Sharpe, gross, best-net half-life | 0.87 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.87 | **0.87** | 0.09 | -0.04 | 0.06 |
| unsmoothed (h0) | 0.47 | 0.47 | 0.08 | -0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | -0.18 | 0.05 | -0.00 | -0.23 | 0.23 | 0.10 | -0.02 | 0.13 | -0.05 | -0.06 | 0.04 | -0.03 | -0.08 | 0.17 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.47 | -1.60% | 2.27% | 18.0% |
| 2 | -0.23 | 0.44 | -0.45% | 1.06% | 8.4% |
| 5 | 0.00 | 0.52 | 0.00% | 0.73% | 5.8% |
| 10 | 0.15 | 0.58 | 0.28% | 0.56% | 4.5% |
| 20 | 0.29 | 0.68 | 0.52% | 0.45% | 3.6% |
| 40 | 0.43 | 0.79 | 0.74% | 0.38% | 3.0% |
| 60 | 0.51 | 0.87 | 0.87% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.11 | 0.15 | 0.15 | 0.18 | 0.18 | 0.18 | 0.18 | 0.19 | 0.18 | 0.18 | 0.16 | 0.17 | 0.16 | 0.16 | 0.16 | 0.18 | 0.20 | 0.19 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.84 | 0.49 | 0.23 | -1.20 | 0.84 | 0.49 |
| 2013 | 0.11 | 1.98 | 1.57 | 1.32 | -0.36 | 1.98 | 1.57 |
| 2014 | 0.09 | 2.61 | 2.18 | 1.98 | 0.47 | 2.61 | 2.18 |
| 2015 | 0.29 | 1.68 | 1.32 | 1.14 | -0.32 | 1.68 | 1.32 |
| 2016 | 0.46 | 1.61 | 1.29 | 2.15 | 0.90 | 1.61 | 1.29 |
| 2017 | 0.14 | 1.39 | 1.02 | 0.76 | -0.57 | 1.39 | 1.02 |
| 2018 | 0.65 | 2.37 | 2.03 | 2.16 | 0.82 | 2.37 | 2.03 |
| 2019 | 0.27 | 0.52 | 0.16 | 1.31 | -0.01 | 0.52 | 0.16 |
| 2020 | -0.23 | -1.59 | -1.92 | -1.97 | -3.00 | -1.59 | -1.92 |
| 2021 | -0.30 | -1.10 | -1.44 | -2.10 | -3.26 | -1.10 | -1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.87

- Top 1% of name-days: 44% of the gross P&L (16% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.42% against 1.47%).
- Against the market: long side 0.13% a year (Sharpe 0.06), short side 1.34% (Sharpe 0.60; positive = its names lagged the market); long share 9%. Raw: long 7.99%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.85% | 0.76 | 0.40 |
| mid | 30% | 0.45% | 0.45 | 0.32 |
| high | 12% | 0.18% | 0.21 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VET@2013-03-12 | VET | 0.051% | 3.4% | 314 |
| BCEI@2011-12-15 |  | -0.050% | -3.4% | 1318 |
| TGH@2007-10-10 | TGH | 0.050% | 3.4% | 2517 |
| DFNS@2020-03-23 | IRNT | 0.049% | 3.3% | 42 |
| APA@2004-01-02 | APA | -0.046% | -3.1% | 2496 |
| CRC@2014-12-01 | CRC | 0.043% | 2.9% | 943 |
| NFLX@2004-01-02 | NFLX | 0.041% | 2.8% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.041% | 2.8% | 2517 |
| NBR@2004-01-02 | NBR | 0.039% | 2.7% | 2078 |
| CAND@2004-01-02 | ICON | 0.038% | 2.6% | 1469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00326 | 146.0% | -0.4763% | -3.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00128 | 281.1% | 0.3606% | 2.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00166 | 199.7% | -0.3312% | -2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00155 | 171.6% | -0.2668% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00135 | 168.1% | -0.2269% | -1.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00239 | -87.3% | -0.2083% | -1.4% | yes |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00266 | -74.4% | -0.1975% | -1.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00217 | 85.3% | 0.1850% | 1.3% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00203 | -82.8% | -0.1679% | -1.1% | yes |
| 2018-11-27 | GSM@2009-07-30 | GSM | -0.00267 | -62.3% | 0.1661% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.94% against 0.92%).
- Against the market: long side -0.06% a year (Sharpe -0.02), short side 0.98% (Sharpe 0.33; positive = its names lagged the market); long share -7%. Raw: long 7.81%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.57% | 0.47 | 0.40 |
| mid | 34% | 0.31% | 0.28 | 0.32 |
| high | 4% | 0.04% | 0.04 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.083% | 9.0% | 1310 |
| CRC@2014-12-01 | CRC | 0.056% | 6.1% | 676 |
| TCBI@2004-01-02 | TCBI | 0.051% | 5.6% | 1430 |
| DERM@2014-10-03 | DERM | -0.047% | -5.1% | 606 |
| AIMT@2015-08-06 | AIMT | -0.045% | -4.9% | 506 |
| WLL@2004-01-02 | WLL | -0.044% | -4.8% | 1591 |
| VIA.B@2004-01-02 | VIAC | 0.043% | 4.7% | 1438 |
| BE@2018-07-25 | BE | 0.042% | 4.6% | 331 |
| PCR@2004-01-02 | TPC | 0.039% | 4.3% | 1503 |
| VET@2013-03-12 | VET | 0.039% | 4.2% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00228 | 171.6% | -0.3912% | -4.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00261 | 146.0% | -0.3812% | -4.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00125 | 295.4% | 0.3692% | 4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00158 | 230.9% | 0.3659% | 4.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00136 | 199.7% | -0.2716% | -3.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00201 | 121.7% | -0.2446% | -2.7% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00303 | -74.4% | -0.2253% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00131 | 168.1% | -0.2194% | -2.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00251 | 87.0% | 0.2187% | 2.4% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00254 | -82.8% | -0.2107% | -2.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.15 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **19,140**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
