# r2_pr2_lowrisk_short_leg_kink__iv_xlin

iv63 hinge after removing the linear iv63 percentile: convexity only.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.18** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.12 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -903% / 14% / -110% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.80 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.26% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.11 | 0.04 |
| residual Sharpe after momentum and reversal | 0.12 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.51 |
| rank IC x 100 | 0.24 | 0.22 |
| IC t-stat | 2.80 | 2.32 |
| P&L t-stat, gross, unsmoothed | -0.31 | 0.11 |
| Sharpe, gross, best-net half-life | 0.18 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.18 | **0.12** | 0.01 | 0.04 | 0.00 |
| unsmoothed (h0) | -0.11 | -0.15 | 0.05 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.07 | -0.44 | 0.17 | 0.02 | -0.33 | -0.02 | -0.08 | 0.07 | 0.18 | -0.10 | 0.07 | 0.35 | 0.09 | -0.05 | 0.38 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | -0.11 | -1.41% | 0.97% | 7.7% |
| 2 | -0.52 | -0.04 | -0.94% | 0.62% | 4.9% |
| 5 | -0.43 | -0.01 | -0.78% | 0.51% | 4.0% |
| 10 | -0.36 | 0.01 | -0.67% | 0.44% | 3.5% |
| 20 | -0.25 | 0.08 | -0.49% | 0.39% | 3.1% |
| 40 | -0.15 | 0.14 | -0.31% | 0.35% | 2.8% |
| 60 | -0.10 | 0.18 | -0.21% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.25 | 0.23 | 0.24 | 0.25 | 0.26 | 0.25 | 0.25 | 0.25 | 0.25 | 0.24 | 0.23 | 0.23 | 0.22 | 0.20 | 0.22 | 0.23 | 0.21 | 0.21 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 1.39 | 1.00 | 1.75 | 0.79 | 1.39 | 1.00 |
| 2013 | 0.18 | 1.06 | 0.71 | 0.59 | -0.31 | 1.06 | 0.71 |
| 2014 | 0.04 | -0.33 | -0.61 | -0.01 | -0.74 | -0.33 | -0.61 |
| 2015 | -0.00 | 0.07 | -0.25 | 0.76 | -0.03 | 0.07 | -0.25 |
| 2016 | 0.07 | -0.27 | -0.54 | -1.32 | -1.93 | -0.27 | -0.54 |
| 2017 | 0.08 | -0.39 | -0.69 | -1.66 | -2.40 | -0.39 | -0.69 |
| 2018 | 0.07 | 0.78 | 0.44 | 0.33 | -0.61 | 0.78 | 0.44 |
| 2019 | 0.31 | -0.91 | -1.23 | -0.59 | -1.42 | -0.91 | -1.23 |
| 2020 | 0.36 | 0.11 | -0.19 | -1.02 | -1.69 | 0.11 | -0.19 |
| 2021 | 0.79 | 0.55 | 0.38 | 0.60 | 0.20 | 0.55 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.18

- Top 1% of name-days: -903% of the gross P&L (14% of the absolute contributions); top 10 names: -110%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.80% against 0.37%).
- Against the market: long side 0.60% a year (Sharpe 0.59), short side -0.26% (Sharpe -0.14; positive = its names lagged the market); long share 175%. Raw: long 8.45%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | 0.39% | 0.30 | 0.33 |
| mid | 12% | 0.04% | 0.04 | 0.34 |
| high | -16% | -0.06% | -0.05 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.075% | -20.2% | 2328 |
| STRP@2013-08-01 |  | -0.070% | -18.9% | 519 |
| SPWRA@2008-09-30 | SPWR | -0.049% | -13.2% | 2331 |
| ADPT@2014-06-25 | ADPT | 0.048% | 12.9% | 396 |
| CWEI@2004-01-02 |  | -0.046% | -12.3% | 1340 |
| CVNA@2017-04-28 | CVNA | -0.045% | -12.1% | 857 |
| FLGT@2016-09-29 | FLGT | -0.044% | -12.0% | 396 |
| BE@2018-07-25 | BE | -0.044% | -11.9% | 525 |
| EXAS@2004-01-02 | EXAS | -0.043% | -11.5% | 2517 |
| GME@2004-01-02 | GME | -0.042% | -11.2% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00120 | 295.4% | -0.3540% | -9.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00170 | 199.7% | -0.3392% | -9.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00216 | 151.2% | -0.3259% | -8.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00190 | 168.1% | -0.3201% | -8.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00121 | 229.0% | -0.2774% | -7.5% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00115 | 188.8% | -0.2164% | -5.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00110 | 193.5% | -0.2125% | -5.7% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00210 | 86.9% | -0.1824% | -4.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00161 | 112.4% | -0.1808% | -4.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00122 | 145.0% | -0.1772% | -4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 1771% of the gross P&L (13% of the absolute contributions); top 10 names: 231%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.14% against -0.19%).
- Against the market: long side 0.34% a year (Sharpe 0.29), short side -0.55% (Sharpe -0.32; positive = its names lagged the market); long share -161%. Raw: long 8.19%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | 0.04% | 0.04 | 0.34 |
| mid | 83% | -0.16% | -0.16 | 0.34 |
| high | 39% | -0.07% | -0.08 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.059% | 31.0% | 2285 |
| EXAS@2004-01-02 | EXAS | -0.052% | 27.6% | 2517 |
| STRP@2013-08-01 |  | -0.046% | 24.3% | 519 |
| SM@2004-01-02 | SM | -0.044% | 23.3% | 2307 |
| SKYW@2004-01-02 | SKYW | -0.041% | 21.8% | 2517 |
| TGI@2004-01-02 | TGI | -0.040% | 21.3% | 2517 |
| HEES@2006-01-31 | HEES | -0.040% | 21.0% | 2412 |
| ACAD@2004-05-27 | ACAD | -0.039% | 20.6% | 2199 |
| LE@2014-04-07 | LE | -0.039% | 20.5% | 1655 |
| CWEI@2004-01-02 |  | -0.037% | 19.7% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00098 | 295.4% | -0.2897% | 15.3% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00102 | 229.0% | -0.2339% | 12.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00151 | 151.2% | -0.2289% | 12.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00110 | 199.7% | -0.2197% | 11.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00118 | 168.1% | -0.1987% | 10.5% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00095 | 188.8% | -0.1795% | 9.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00086 | 193.5% | -0.1657% | 8.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00110 | 146.0% | -0.1613% | 8.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00131 | 120.1% | 0.1573% | -8.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1514% | 8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.31 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **2,130**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
