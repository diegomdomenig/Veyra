# r2_ow1_skill_trade_follow__tb_h42

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, live 42 sessions.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.84 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.77 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 19% / 9% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.53 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0012 / 2.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.44% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.60 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.74 | 0.55 |
| residual Sharpe after momentum and reversal | 0.84 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.61 |
| rank IC x 100 | 0.14 | 0.11 |
| IC t-stat | 2.53 | 2.00 |
| P&L t-stat, gross, unsmoothed | 2.30 | 1.74 |
| Sharpe, gross, best-net half-life | 0.52 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.04 |
| best-net half-life | 60 | 10 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.75 | **0.84** | -0.01 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.74 | 0.83 | -0.01 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | -0.03 | -0.00 | 0.03 | -0.01 | 0.00 | -0.01 | -0.06 | 0.00 | -0.01 | 0.02 | 0.07 | -0.02 | -0.07 | 0.02 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.74 | -1.16% | 2.12% | 16.8% |
| 2 | -0.23 | 0.73 | -0.37% | 1.29% | 10.2% |
| 5 | -0.02 | 0.75 | -0.03% | 0.95% | 7.6% |
| 10 | 0.06 | 0.71 | 0.10% | 0.73% | 5.8% |
| 20 | 0.04 | 0.59 | 0.07% | 0.58% | 4.6% |
| 40 | 0.04 | 0.51 | 0.05% | 0.48% | 3.8% |
| 60 | 0.08 | 0.52 | 0.12% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.12 | 0.16 | 0.16 | 0.16 | 0.18 | 0.19 | 0.20 | 0.18 | 0.19 | 0.13 | 0.13 | 0.12 | 0.09 | 0.10 | 0.11 | 0.12 | 0.14 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.36 | -0.68 | -1.59 | -0.90 | -2.55 | 0.05 | -0.45 |
| 2013 | 0.26 | 2.24 | 1.33 | 2.45 | 0.69 | 1.76 | 1.30 |
| 2014 | 0.46 | 2.82 | 1.99 | 2.06 | 0.52 | 1.28 | 0.75 |
| 2015 | 0.17 | 0.14 | -0.67 | 0.27 | -1.22 | 0.38 | -0.06 |
| 2016 | 0.35 | -0.28 | -1.03 | -0.26 | -1.55 | 0.87 | 0.42 |
| 2017 | 0.03 | -0.84 | -1.63 | -0.66 | -2.06 | -1.38 | -1.88 |
| 2018 | 0.10 | 1.78 | 0.93 | 1.88 | 0.34 | 0.51 | 0.05 |
| 2019 | 0.30 | 0.45 | -0.29 | 0.98 | -0.45 | -0.12 | -0.56 |
| 2020 | -0.12 | 0.99 | 0.35 | 0.74 | -0.50 | 1.36 | 0.97 |
| 2021 | 0.22 | 1.14 | 0.45 | 1.12 | -0.20 | 0.27 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.75

- Top 1% of name-days: 53% of the gross P&L (19% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.14% against 1.17%).
- Against the market: long side 0.45% a year (Sharpe 0.30), short side 0.70% (Sharpe 0.43; positive = its names lagged the market); long share 39%. Raw: long 8.31%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.04% | 0.04 | 0.34 |
| mid | 61% | 0.72% | 0.67 | 0.37 |
| high | 35% | 0.42% | 0.54 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | 0.079% | 6.7% | 943 |
| CSIQ@2006-11-09 | CSIQ | -0.072% | -6.1% | 2142 |
| ZGNX@2010-11-23 | ZGNX | -0.070% | -5.9% | 1574 |
| NVAX@2004-01-02 | NVAX | 0.064% | 5.5% | 985 |
| GPRE@2006-03-15 | GPRE | -0.059% | -5.0% | 1869 |
| SM@2004-01-02 | SM | 0.055% | 4.7% | 2307 |
| VECO@2004-01-02 | VECO | 0.053% | 4.5% | 2517 |
| INSM@2004-01-02 | INSM | 0.051% | 4.3% | 2055 |
| BWS@2004-01-02 | CAL | -0.049% | -4.1% | 2517 |
| SONO@2018-08-02 | SONO | 0.048% | 4.1% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00265 | 172.2% | -0.4560% | -3.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00255 | 112.4% | 0.2865% | 2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00254 | 103.9% | 0.2635% | 2.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00243 | 103.9% | 0.2527% | 2.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00254 | 92.5% | -0.2347% | -2.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00248 | 92.8% | 0.2300% | 2.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00267 | 85.3% | 0.2278% | 1.9% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00313 | 72.0% | -0.2255% | -1.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00253 | 85.8% | -0.2173% | -1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00143 | 146.0% | -0.2092% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 39% of the gross P&L (20% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.18% against 1.21%).
- Against the market: long side 0.46% a year (Sharpe 0.28), short side 0.75% (Sharpe 0.43; positive = its names lagged the market); long share 38%. Raw: long 8.30%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.44% | 0.38 | 0.34 |
| mid | 41% | 0.50% | 0.45 | 0.37 |
| high | 23% | 0.28% | 0.34 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | 0.076% | 6.3% | 943 |
| CSIQ@2006-11-09 | CSIQ | -0.070% | -5.8% | 2142 |
| GPRE@2006-03-15 | GPRE | -0.060% | -5.0% | 1869 |
| MAXR@2017-10-10 | MAXR | 0.059% | 4.9% | 756 |
| INSM@2004-01-02 | INSM | 0.058% | 4.8% | 2055 |
| VECO@2004-01-02 | VECO | 0.056% | 4.6% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.055% | -4.6% | 1574 |
| SM@2004-01-02 | SM | 0.054% | 4.4% | 2307 |
| NNBR@2004-02-06 | NNBR | 0.053% | 4.4% | 1153 |
| CD@2004-01-02 | CAR | 0.052% | 4.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00264 | 172.2% | -0.4554% | -3.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00426 | 97.6% | -0.4156% | -3.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00261 | 112.4% | 0.2935% | 2.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00249 | 103.9% | 0.2591% | 2.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00270 | 92.5% | -0.2501% | -2.1% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00379 | 61.5% | -0.2329% | -1.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00251 | 92.8% | 0.2324% | 1.9% |  |
| 2012-07-23 | NXY@2004-01-02 | NXY | 0.00445 | 51.8% | 0.2307% | 1.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00268 | 85.3% | 0.2289% | 1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00110 | 199.7% | -0.2199% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.14 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **17,754**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
