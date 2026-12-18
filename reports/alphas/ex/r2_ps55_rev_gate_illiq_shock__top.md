# r2_ps55_rev_gate_illiq_shock__top

PS55 main within the more liquid half.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.09** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.93 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.12 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 14% / -1% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 23.6% |
| cost-model cost a year | 4.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.89% / 1.89% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.81 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.92 | 0.70 |
| residual Sharpe after momentum and reversal | 0.93 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.84 |
| rank IC x 100 | 0.16 | 0.26 |
| IC t-stat | 1.52 | 1.92 |
| P&L t-stat, gross, unsmoothed | 2.39 | 2.13 |
| Sharpe, gross, best-net half-life | 0.96 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.04 |
| best-net half-life | 10 | 20 |
| style R² | 0.56 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.09 | **0.93** | -0.05 | 0.88 | 0.81 |
| unsmoothed (h0) | 0.92 | 0.51 | -0.02 | 0.72 | 0.64 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.35 | 0.02 | -0.10 | 0.08 | 0.23 | -0.28 | -0.62 | -0.08 | -0.26 | 0.16 | 0.26 | 0.19 | 0.18 | -0.04 | 0.56 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.07 | 0.92 | -7.01% | 9.89% | 78.5% |
| 2 | -0.57 | 1.09 | -2.07% | 5.81% | 46.1% |
| 5 | -0.05 | 1.07 | -0.21% | 4.04% | 32.1% |
| 10 | 0.14 | 0.96 | 0.56% | 2.97% | 23.6% |
| 20 | 0.13 | 0.72 | 0.54% | 2.14% | 17.0% |
| 40 | 0.01 | 0.42 | 0.05% | 1.54% | 12.2% |
| 60 | -0.08 | 0.25 | -0.37% | 1.28% | 10.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.17 | 0.12 | 0.08 | 0.12 | 0.11 | -0.02 | -0.05 | -0.04 | 0.10 | 0.08 | -0.00 | -0.10 | -0.08 | -0.04 | 0.07 | 0.00 | 0.01 | -0.11 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 2.28 | -0.81 | 3.21 | -2.53 | 2.46 | 1.16 |
| 2013 | 0.48 | 3.04 | -0.50 | 2.66 | -4.12 | 1.73 | 0.25 |
| 2014 | 0.04 | -0.06 | -2.47 | -0.54 | -5.27 | -0.76 | -1.80 |
| 2015 | 0.19 | 0.37 | -1.70 | 0.68 | -3.33 | -0.67 | -1.56 |
| 2016 | -0.08 | 0.66 | -1.63 | 0.53 | -3.41 | 1.86 | 0.67 |
| 2017 | 0.23 | 2.21 | -0.77 | 1.57 | -3.90 | 1.69 | 0.25 |
| 2018 | -0.03 | 0.91 | -1.63 | 0.84 | -3.60 | 0.46 | -0.76 |
| 2019 | -0.26 | 0.40 | -1.78 | -0.53 | -4.70 | 2.10 | 0.94 |
| 2020 | 0.55 | 1.93 | 1.14 | 2.21 | 0.79 | 1.16 | 0.76 |
| 2021 | -0.13 | 0.89 | -0.27 | 0.02 | -2.10 | 1.40 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.09

- Top 1% of name-days: 58% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 4.03% against 3.99%).
- Against the market: long side 2.12% a year (Sharpe 0.82), short side 1.87% (Sharpe 0.78; positive = its names lagged the market); long share 53%. Raw: long 10.00%, short -6.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.35 | 0.00 |
| mid | 41% | 1.62% | 1.13 | 0.34 |
| high | 59% | 2.37% | 0.88 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.071% | -1.8% | 2283 |
| DXC@2017-04-03 | DXC | -0.046% | -1.2% | 945 |
| PLNT@2015-08-06 | PLNT | 0.044% | 1.1% | 1158 |
| NBL@2004-01-02 |  | 0.043% | 1.1% | 2224 |
| TDSC@2004-01-02 | DDD | -0.043% | -1.1% | 2272 |
| SCTY@2012-12-13 |  | -0.042% | -1.1% | 755 |
| CLVS@2011-11-16 | CLVS | 0.041% | 1.0% | 1909 |
| CRZO@2004-01-02 |  | 0.040% | 1.0% | 2013 |
| PCG@2004-01-02 | PCG | 0.039% | 1.0% | 2517 |
| AMC@2013-12-18 | AMC | -0.039% | -1.0% | 1007 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00280 | 134.8% | -0.3772% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00358 | 95.2% | -0.3405% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00103 | 295.4% | 0.3040% | 0.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00502 | -60.0% | 0.3011% | 0.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00351 | -84.5% | 0.2968% | 0.7% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00268 | 108.0% | -0.2896% | -0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00177 | 140.1% | 0.2479% | 0.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00255 | 92.7% | -0.2366% | -0.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00344 | 67.9% | -0.2334% | -0.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00296 | 65.5% | -0.1939% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.92

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 3.17% against 3.13%).
- Against the market: long side 1.67% a year (Sharpe 0.69), short side 1.46% (Sharpe 0.62; positive = its names lagged the market); long share 53%. Raw: long 9.55%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 45% | 1.40% | 1.01 | 0.34 |
| high | 55% | 1.73% | 0.71 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.099% | -3.2% | 2249 |
| VRX@2004-01-02 | BHC | 0.056% | 1.8% | 2517 |
| CRZO@2004-01-02 |  | 0.048% | 1.5% | 2008 |
| AEOS@2004-01-02 | AEO | 0.047% | 1.5% | 2517 |
| PBCT@2007-05-14 | PBCT | 0.045% | 1.5% | 2517 |
| PTEN@2004-01-02 | PTEN | 0.045% | 1.4% | 2062 |
| NWL@2004-01-02 | NWL | 0.045% | 1.4% | 2517 |
| FB@2012-05-18 | FB | 0.042% | 1.4% | 2161 |
| ACAD@2004-05-27 | ACAD | 0.042% | 1.4% | 2002 |
| TDSC@2004-01-02 | DDD | -0.041% | -1.3% | 1798 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00164 | 295.4% | 0.4835% | 1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00325 | 95.2% | -0.3095% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00207 | 134.8% | -0.2793% | -0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00223 | 92.7% | -0.2068% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00190 | 108.0% | -0.2048% | -0.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00237 | -86.4% | -0.2045% | -0.7% | yes |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00318 | -60.0% | 0.1906% | 0.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00199 | -92.8% | 0.1847% | 0.6% | yes |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00249 | 73.9% | -0.1840% | -0.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00277 | 65.5% | -0.1817% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.23 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **57,710**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
