# r2_pm7_tug_resid_z__losers_sum

Unscaled-leg tug (rk(Ri) - rk(Ro)) among past losers only, 12-1.

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.98 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.98 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 17% / 11% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.35 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.66 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.20% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 1.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.89 | 0.28 |
| residual Sharpe after momentum and reversal | 0.98 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.41 |
| rank IC x 100 | 0.15 | 0.23 |
| IC t-stat | 2.35 | 2.74 |
| P&L t-stat, gross, unsmoothed | 2.55 | 0.82 |
| Sharpe, gross, best-net half-life | 0.98 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.98 | **0.98** | 0.06 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.89 | 0.86 | 0.07 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | -0.27 | 0.04 | 0.03 | -0.27 | 0.13 | 0.08 | -0.05 | 0.15 | -0.02 | -0.00 | 0.14 | 0.02 | -0.12 | 0.18 | 0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.89 | -0.30% | 1.84% | 14.6% |
| 2 | 0.31 | 0.89 | 0.62% | 0.89% | 7.0% |
| 5 | 0.47 | 0.92 | 0.91% | 0.62% | 5.0% |
| 10 | 0.54 | 0.92 | 1.04% | 0.49% | 3.9% |
| 20 | 0.60 | 0.94 | 1.12% | 0.40% | 3.2% |
| 40 | 0.65 | 0.97 | 1.19% | 0.35% | 2.8% |
| 60 | 0.66 | 0.98 | 1.20% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.18 | 0.17 | 0.17 | 0.17 | 0.21 | 0.22 | 0.18 | 0.21 | 0.20 | 0.20 | 0.21 | 0.17 | 0.17 | 0.17 | 0.17 | 0.20 | 0.19 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.49 | 1.18 | 1.16 | 0.15 | 1.49 | 1.18 |
| 2013 | 0.17 | 1.98 | 1.64 | 2.10 | 0.86 | 1.98 | 1.64 |
| 2014 | 0.38 | 2.94 | 2.57 | 3.30 | 1.97 | 2.94 | 2.57 |
| 2015 | 0.06 | 0.34 | 0.02 | 0.88 | -0.13 | 0.34 | 0.02 |
| 2016 | 0.23 | 2.02 | 1.72 | 2.32 | 1.29 | 2.02 | 1.72 |
| 2017 | 0.09 | 1.33 | 1.02 | 1.78 | 0.74 | 1.33 | 1.02 |
| 2018 | 0.60 | 1.31 | 0.98 | 1.92 | 0.82 | 1.31 | 0.98 |
| 2019 | 0.12 | 0.07 | -0.28 | -0.07 | -1.14 | 0.07 | -0.28 |
| 2020 | -0.22 | -0.90 | -1.19 | -1.82 | -2.62 | -0.90 | -1.19 |
| 2021 | -0.16 | 0.34 | 0.03 | -0.62 | -1.71 | 0.34 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.98

- Top 1% of name-days: 50% of the gross P&L (17% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.71% against 1.78%).
- Against the market: long side 0.14% a year (Sharpe 0.07), short side 1.64% (Sharpe 0.68; positive = its names lagged the market); long share 8%. Raw: long 8.01%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.02% | 0.87 | 0.41 |
| mid | 30% | 0.53% | 0.52 | 0.32 |
| high | 13% | 0.23% | 0.26 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.075% | 4.2% | 1913 |
| TGH@2007-10-10 | TGH | 0.051% | 2.8% | 2517 |
| NTN@2004-01-02 | BTX | -0.050% | -2.8% | 127 |
| APA@2004-01-02 | APA | -0.046% | -2.6% | 2496 |
| ICPT@2012-10-11 | ICPT | 0.045% | 2.5% | 2014 |
| PETD@2004-01-02 | PDCE | 0.042% | 2.4% | 2517 |
| VET@2013-03-12 | VET | 0.041% | 2.3% | 314 |
| W@2014-10-02 | W | 0.041% | 2.3% | 1574 |
| CAND@2004-01-02 | ICON | 0.041% | 2.3% | 1469 |
| BCEI@2011-12-15 |  | -0.040% | -2.2% | 1318 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00158 | 281.1% | 0.4445% | 2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00289 | 146.0% | -0.4216% | -2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00200 | 199.7% | -0.3992% | -2.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00295 | 120.1% | 0.3544% | 2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00193 | 171.6% | -0.3304% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00120 | 230.9% | -0.2779% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00150 | 168.1% | -0.2526% | -1.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00290 | 68.6% | -0.1991% | -1.1% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00267 | -74.4% | -0.1986% | -1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00151 | 124.5% | 0.1881% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.89

- Top 1% of name-days: 50% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.64% against 1.79%).
- Against the market: long side 0.17% a year (Sharpe 0.06), short side 1.60% (Sharpe 0.52; positive = its names lagged the market); long share 10%. Raw: long 8.05%, short -6.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.09% | 0.81 | 0.41 |
| mid | 33% | 0.58% | 0.51 | 0.32 |
| high | 6% | 0.12% | 0.12 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | -0.068% | -3.8% | 506 |
| PBYI@2012-10-19 | PBYI | 0.067% | 3.8% | 1310 |
| PETD@2004-01-02 | PDCE | 0.059% | 3.3% | 1696 |
| TCBI@2004-01-02 | TCBI | 0.055% | 3.1% | 1430 |
| CAND@2004-01-02 | ICON | 0.050% | 2.8% | 961 |
| APA@2004-01-02 | APA | -0.045% | -2.5% | 2127 |
| DERM@2014-10-03 | DERM | -0.045% | -2.5% | 606 |
| IPOA@2017-09-29 | SPCE | -0.045% | -2.5% | 255 |
| FLOWw@2015-09-14 | FLOW | 0.044% | 2.4% | 540 |
| CWEI@2004-01-02 | CWEI | -0.043% | -2.4% | 898 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00297 | 171.6% | -0.5092% | -2.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00270 | 146.0% | -0.3935% | -2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00140 | 281.1% | 0.3926% | 2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00187 | 199.7% | -0.3740% | -2.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00301 | 120.1% | 0.3613% | 2.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00333 | 85.3% | 0.2844% | 1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00228 | 112.2% | 0.2561% | 1.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00280 | -87.3% | -0.2442% | -1.4% | yes |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00325 | 72.5% | -0.2354% | -1.3% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00270 | -82.8% | -0.2234% | -1.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.04 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **19,056**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
