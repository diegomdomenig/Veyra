# r2_pr58_liq_shock__to

Turnover only: ln(mean turnover over 21 sessions / over the 252 before).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.14 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.95 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 14% / 7% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.38 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.67% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.92 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.41 | 0.33 |
| residual Sharpe after momentum and reversal | 1.14 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.82 |
| rank IC x 100 | -0.03 | -0.14 |
| IC t-stat | -0.38 | -1.58 |
| P&L t-stat, gross, unsmoothed | 1.31 | 1.08 |
| Sharpe, gross, best-net half-life | 0.96 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.96 | **1.14** | -0.10 | -0.03 | 0.06 |
| unsmoothed (h0) | 0.41 | 0.46 | -0.07 | 0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.06 | -0.25 | 0.05 | -0.04 | -0.00 | -0.26 | 0.07 | -0.22 | 0.37 | 0.27 | 0.24 | 0.29 | 0.25 | -0.24 | 0.35 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.41 | -0.91% | 1.35% | 10.7% |
| 2 | -0.33 | 0.39 | -0.55% | 0.95% | 7.5% |
| 5 | -0.22 | 0.39 | -0.38% | 0.78% | 6.2% |
| 10 | -0.02 | 0.50 | -0.04% | 0.64% | 5.1% |
| 20 | 0.25 | 0.69 | 0.42% | 0.51% | 4.0% |
| 40 | 0.47 | 0.86 | 0.81% | 0.42% | 3.4% |
| 60 | 0.59 | 0.96 | 1.03% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.01 | 0.01 | 0.02 | 0.02 | 0.03 | 0.03 | 0.03 | 0.04 | 0.05 | 0.06 | 0.06 | 0.08 | 0.08 | 0.11 | 0.12 | 0.14 | 0.16 | 0.18 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.85 | 0.30 | 1.09 | -0.27 | 0.85 | 0.30 |
| 2013 | 0.00 | -0.46 | -0.99 | -0.78 | -2.25 | -0.46 | -0.99 |
| 2014 | 0.16 | 1.15 | 0.72 | 0.21 | -0.95 | 1.15 | 0.72 |
| 2015 | 0.07 | 0.22 | -0.15 | 0.93 | -0.16 | 0.22 | -0.15 |
| 2016 | -0.09 | 3.25 | 2.84 | 1.25 | 0.05 | 3.25 | 2.84 |
| 2017 | -0.24 | 0.72 | 0.21 | -0.16 | -1.50 | 0.72 | 0.21 |
| 2018 | -0.28 | -0.12 | -0.55 | -0.47 | -1.67 | -0.12 | -0.55 |
| 2019 | -0.25 | 0.97 | 0.53 | 0.47 | -0.87 | 0.97 | 0.53 |
| 2020 | -0.52 | 0.84 | 0.58 | -0.69 | -1.26 | 0.84 | 0.58 |
| 2021 | 0.74 | 1.86 | 1.60 | 2.04 | 1.46 | 1.86 | 1.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.96

- Top 1% of name-days: 16% of the gross P&L (14% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.59% against 1.67%).
- Against the market: long side 1.03% a year (Sharpe 1.01), short side 0.67% (Sharpe 0.50; positive = its names lagged the market); long share 61%. Raw: long 8.88%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.05% | 0.03 | 0.35 |
| mid | 60% | 1.00% | 0.79 | 0.34 |
| high | 37% | 0.62% | 0.60 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.080% | 4.8% | 2285 |
| ICPT@2012-10-11 | ICPT | 0.062% | 3.7% | 2014 |
| NFLX@2004-01-02 | NFLX | -0.054% | -3.2% | 2517 |
| WRLD@2004-01-02 | WRLD | -0.044% | -2.6% | 2421 |
| STMP@2004-01-02 |  | -0.044% | -2.6% | 2375 |
| PBYI@2012-10-19 | PBYI | 0.044% | 2.6% | 1951 |
| UBNT@2011-10-14 | UI | -0.042% | -2.5% | 2307 |
| FLGT@2016-09-29 | FLGT | 0.041% | 2.5% | 442 |
| TLRY@2018-07-19 | TLRY | 0.038% | 2.3% | 588 |
| TKMR@2010-11-15 | ABUS | 0.037% | 2.2% | 245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00197 | 281.1% | 0.5537% | 3.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00205 | 168.1% | -0.3446% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00224 | 146.0% | -0.3267% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00128 | 230.9% | -0.2952% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00178 | 145.0% | 0.2581% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00077 | 295.4% | 0.2279% | 1.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00233 | 86.9% | 0.2024% | 1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00133 | 151.2% | -0.2007% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00101 | 193.5% | 0.1947% | 1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00168 | 112.4% | -0.1886% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.63% against 0.69%).
- Against the market: long side 0.60% a year (Sharpe 0.68), short side 0.12% (Sharpe 0.10; positive = its names lagged the market); long share 84%. Raw: long 8.45%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.12% | 0.08 | 0.35 |
| mid | 41% | 0.28% | 0.29 | 0.34 |
| high | 43% | 0.30% | 0.33 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | -0.049% | -7.1% | 2363 |
| GME@2004-01-02 | GME | 0.039% | 5.7% | 2285 |
| TLRY@2018-07-19 | TLRY | 0.038% | 5.5% | 588 |
| ICPT@2012-10-11 | ICPT | 0.036% | 5.3% | 2014 |
| AMHC@2004-01-02 | TVTY | -0.032% | -4.6% | 2418 |
| Z@2011-07-20 | Z | -0.032% | -4.6% | 2391 |
| RH@2012-11-02 | RH | -0.032% | -4.6% | 2055 |
| TGI@2004-01-02 | TGI | 0.030% | 4.3% | 2517 |
| APA@2004-01-02 | APA | 0.030% | 4.3% | 2496 |
| KPTI@2013-11-06 | KPTI | -0.029% | -4.2% | 1699 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00104 | 281.1% | 0.2920% | 4.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00130 | 168.1% | -0.2189% | -3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00143 | 146.0% | -0.2085% | -3.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00061 | 295.4% | 0.1807% | 2.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00104 | 172.2% | 0.1790% | 2.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00137 | 130.4% | 0.1789% | 2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00083 | 193.5% | 0.1614% | 2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00104 | 151.2% | -0.1573% | -2.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00119 | 119.6% | 0.1423% | 2.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00122 | 114.4% | -0.1397% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | -0.21 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **36,234**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
