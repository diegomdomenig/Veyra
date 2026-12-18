# r2_xs23_ea_surprise_x_cgo__xlt_in

Control for the news timing: OW38's main score (clean CGO), held flat on names with an earnings release in the last 51 sessions (a .. a+50).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.33** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.33 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.35 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 17% / 14% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.99 |
| Sharpe, net, traded one session later | 1.01 |
| Sharpe, net of the cost model ($100M) | 0.58 |
| annual return, net of 5 bps | 1.67% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / 1.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.33 | 0.90 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.85 | 0.64 |
| residual Sharpe after momentum and reversal | 1.33 | 1.07 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 0.95 |
| rank IC x 100 | 0.07 | 0.22 |
| IC t-stat | 1.10 | 2.78 |
| P&L t-stat, gross, unsmoothed | 2.57 | 1.89 |
| Sharpe, gross, best-net half-life | 1.33 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.99 | 0.66 |
| best-net half-life | 60 | 40 |
| style R² | 0.13 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.33 | **1.33** | 0.06 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.85 | 0.69 | 0.06 | 0.08 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | -0.11 | 0.09 | -0.06 | -0.21 | 0.13 | 0.04 | 0.03 | 0.13 | -0.21 | -0.11 | -0.00 | -0.04 | 0.01 | 0.13 | 1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.85 | -0.78% | 2.18% | 17.3% |
| 2 | 0.03 | 0.83 | 0.06% | 1.18% | 9.3% |
| 5 | 0.32 | 0.91 | 0.54% | 0.76% | 6.0% |
| 10 | 0.63 | 1.09 | 1.07% | 0.53% | 4.2% |
| 20 | 0.88 | 1.26 | 1.48% | 0.40% | 3.2% |
| 40 | 0.98 | 1.33 | 1.65% | 0.34% | 2.7% |
| 60 | 0.99 | 1.33 | 1.67% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.08 | 0.10 | 0.11 | 0.09 | 0.12 | 0.13 | 0.16 | 0.17 | 0.16 | 0.14 | 0.16 | 0.14 | 0.14 | 0.16 | 0.17 | 0.18 | 0.19 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 2.22 | 1.93 | 1.05 | -0.08 | 2.22 | 1.93 |
| 2013 | 0.01 | 0.60 | 0.21 | -0.82 | -2.52 | 0.60 | 0.21 |
| 2014 | 0.13 | 1.77 | 1.37 | 1.13 | -0.50 | 1.77 | 1.37 |
| 2015 | 0.14 | 1.32 | 0.93 | 1.32 | -0.13 | 1.32 | 0.93 |
| 2016 | -0.05 | 1.98 | 1.62 | 2.19 | 0.71 | 1.98 | 1.62 |
| 2017 | -0.26 | 0.73 | 0.35 | -0.07 | -1.53 | 0.73 | 0.35 |
| 2018 | -0.02 | 0.15 | -0.25 | -0.27 | -1.84 | 0.15 | -0.25 |
| 2019 | 0.01 | 1.12 | 0.77 | -0.14 | -1.54 | 1.12 | 0.77 |
| 2020 | 0.44 | 0.83 | 0.50 | 2.13 | 1.14 | 0.83 | 0.50 |
| 2021 | 0.34 | 2.14 | 1.86 | 0.92 | 0.10 | 2.14 | 1.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.33

- Top 1% of name-days: 42% of the gross P&L (17% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 2.15% against 2.24%).
- Against the market: long side 1.12% a year (Sharpe 0.82), short side 1.12% (Sharpe 0.68; positive = its names lagged the market); long share 50%. Raw: long 8.99%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.69% | 0.61 | 0.34 |
| mid | 35% | 0.78% | 0.72 | 0.33 |
| high | 34% | 0.77% | 0.78 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RMD@2004-01-02 | RMD | 0.080% | 3.5% | 2517 |
| CWEI@2004-01-02 |  | 0.079% | 3.5% | 1197 |
| ENDP@2004-01-02 | ENDP | 0.079% | 3.5% | 1860 |
| GME@2004-01-02 | GME | 0.076% | 3.4% | 2190 |
| ENPH@2012-03-30 | ENPH | -0.074% | -3.3% | 862 |
| ARNA@2004-01-02 | ARNA | 0.067% | 3.0% | 1614 |
| NVAX@2004-01-02 | NVAX | 0.065% | 2.9% | 973 |
| ABMD@2004-01-02 | ABMD | -0.063% | -2.8% | 2516 |
| KERX@2004-01-02 | KERX | 0.059% | 2.6% | 984 |
| TTWO@2004-01-02 | TTWO | -0.059% | -2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00549 | 199.7% | 1.0960% | 4.9% |  |
| 2012-02-08 | RACK@2005-06-10 | SGI | -0.02690 | -22.6% | 0.6083% | 2.7% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.00677 | -47.8% | 0.3232% | 1.4% |  |
| 2012-01-27 | RMD@2004-01-02 | RMD | 0.03064 | 10.5% | 0.3209% | 1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00282 | 108.0% | 0.3050% | 1.4% |  |
| 2012-02-03 | ABMD@2004-01-02 | ABMD | -0.03140 | 9.0% | -0.2831% | -1.3% |  |
| 2012-02-06 | ABMD@2004-01-02 | ABMD | -0.03187 | 8.5% | -0.2697% | -1.2% |  |
| 2012-01-10 | RMD@2004-01-02 | RMD | 0.04965 | 5.3% | 0.2641% | 1.2% |  |
| 2012-01-27 | IMGN@2004-01-02 | IMGN | 0.02590 | 10.0% | 0.2596% | 1.2% |  |
| 2012-01-31 | ABMD@2004-01-02 | ABMD | -0.03859 | 6.6% | -0.2558% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 24% of the gross P&L (18% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.50% against 1.65%).
- Against the market: long side 1.12% a year (Sharpe 0.57), short side 0.53% (Sharpe 0.24; positive = its names lagged the market); long share 68%. Raw: long 9.00%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.67% | 0.54 | 0.34 |
| mid | 31% | 0.52% | 0.41 | 0.33 |
| high | 28% | 0.46% | 0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.157% | 9.5% | 1713 |
| SM@2004-01-02 | SM | 0.079% | 4.8% | 1790 |
| ENDP@2004-01-02 | ENDP | 0.076% | 4.6% | 1479 |
| CLVS@2011-11-16 | CLVS | 0.073% | 4.4% | 1278 |
| ADS@2004-01-02 | ADS | 0.069% | 4.2% | 1977 |
| CVM@2004-01-02 | CVM | -0.068% | -4.1% | 420 |
| KMX@2004-01-02 | KMX | 0.066% | 4.0% | 2034 |
| BCEI@2011-12-15 |  | -0.063% | -3.8% | 864 |
| NABI@2004-01-02 | VXRT | -0.061% | -3.7% | 259 |
| ARNA@2004-01-02 | ARNA | 0.061% | 3.7% | 1284 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00361 | 199.7% | 0.7203% | 4.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00436 | 134.8% | 0.5884% | 3.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00801 | 72.5% | -0.5812% | -3.5% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.01252 | -36.9% | 0.4621% | 2.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00289 | 130.0% | 0.3752% | 2.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00397 | 92.7% | 0.3676% | 2.2% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00656 | 52.1% | 0.3419% | 2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00224 | 146.0% | 0.3272% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00190 | 168.1% | -0.3202% | -1.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00323 | 96.0% | -0.3096% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.01 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **60,118**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
