# r2_xs18_ea_drift_news_silence__eps

As main with eps_sue only.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.26 / -0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.04 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3860% / 16% / -478% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | -0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.20 | -0.15 |
| residual Sharpe after momentum and reversal | -0.26 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.02 |
| rank IC x 100 | 0.15 | 0.28 |
| IC t-stat | 2.30 | 3.31 |
| P&L t-stat, gross, unsmoothed | -0.65 | -0.48 |
| Sharpe, gross, best-net half-life | 0.02 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.02 | **-0.26** | 0.25 | -0.00 | 0.37 |
| unsmoothed (h0) | -0.20 | -0.44 | 0.26 | -0.01 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.21 | -0.07 | 0.03 | 0.01 | -0.08 | 0.52 | -0.00 | 0.18 | 0.19 | -0.22 | -0.25 | 0.04 | -0.13 | 0.29 | 0.42 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.32 | -0.20 | -3.01% | 2.31% | 18.4% |
| 2 | -1.04 | -0.25 | -2.27% | 1.48% | 11.8% |
| 5 | -0.86 | -0.24 | -1.76% | 1.02% | 8.1% |
| 10 | -0.68 | -0.20 | -1.36% | 0.71% | 5.7% |
| 20 | -0.52 | -0.12 | -1.01% | 0.53% | 4.2% |
| 40 | -0.38 | -0.03 | -0.72% | 0.41% | 3.3% |
| 60 | -0.31 | 0.02 | -0.58% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.17 | 0.14 | 0.18 | 0.18 | 0.15 | 0.16 | 0.15 | 0.19 | 0.19 | 0.20 | 0.16 | 0.17 | 0.17 | 0.12 | 0.09 | 0.07 | 0.04 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.02 | -0.44 | 1.90 | 0.16 | 0.02 | -0.44 |
| 2013 | -0.30 | -0.83 | -1.32 | -1.93 | -3.62 | -0.83 | -1.32 |
| 2014 | 0.17 | 0.38 | -0.18 | -0.56 | -2.39 | 0.38 | -0.18 |
| 2015 | 0.31 | 1.11 | 0.78 | 0.88 | -0.31 | 1.11 | 0.78 |
| 2016 | 0.33 | -0.79 | -1.07 | -1.01 | -2.17 | -0.79 | -1.07 |
| 2017 | 0.57 | 0.71 | 0.37 | 1.24 | 0.01 | 0.71 | 0.37 |
| 2018 | 0.35 | -0.98 | -1.38 | -0.21 | -1.60 | -0.98 | -1.38 |
| 2019 | -0.24 | -1.65 | -2.03 | -1.15 | -2.45 | -1.65 | -2.03 |
| 2020 | -0.38 | -0.55 | -0.80 | -1.97 | -2.60 | -0.55 | -0.80 |
| 2021 | 0.55 | 2.40 | 2.12 | 2.06 | 1.06 | 2.40 | 2.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.02

- Top 1% of name-days: -3860% of the gross P&L (16% of the absolute contributions); top 10 names: -478%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.08% against 0.03%).
- Against the market: long side 0.38% a year (Sharpe 0.32), short side -0.35% (Sharpe -0.27; positive = its names lagged the market); long share 1199%. Raw: long 8.25%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 925% | 0.32% | 0.32 | 0.32 |
| mid | -351% | -0.12% | -0.12 | 0.34 |
| high | -474% | -0.16% | -0.16 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.095% | -272.9% | 919 |
| W@2014-10-02 | W | -0.069% | -198.6% | 1544 |
| SGRY@2015-10-01 | SGRY | 0.056% | 161.1% | 459 |
| IPOA@2017-09-29 | SPCE | -0.054% | -156.4% | 535 |
| EXPI@2018-05-21 | EXPI | 0.050% | 143.9% | 286 |
| KNDI@2008-03-18 | KNDI | -0.048% | -138.1% | 934 |
| ASPS@2009-08-10 | ASPS | -0.044% | -126.9% | 2079 |
| STRP@2013-08-01 |  | -0.040% | -115.7% | 556 |
| RCPT@2013-05-09 |  | 0.040% | 113.8% | 328 |
| ANET@2014-06-06 | ANET | 0.039% | 111.4% | 1610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00318 | 121.7% | -0.3865% | -111.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00324 | 74.3% | 0.2410% | 69.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00158 | 151.2% | -0.2394% | -69.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00268 | -84.5% | 0.2263% | 65.2% | yes |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00304 | 68.7% | 0.2088% | 60.2% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00347 | 59.9% | -0.2081% | -60.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00317 | 64.9% | -0.2057% | -59.3% |  |
| 2020-04-17 | SGRY@2015-10-01 | SGRY | 0.00417 | 47.5% | 0.1978% | 57.0% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00305 | -63.6% | 0.1938% | 55.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00173 | 108.0% | -0.1865% | -53.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: 420% of the gross P&L (20% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.36% against -0.45%).
- Against the market: long side 0.33% a year (Sharpe 0.17), short side -0.81% (Sharpe -0.38; positive = its names lagged the market); long share -68%. Raw: long 8.21%, short -8.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | 0.19% | 0.14 | 0.32 |
| mid | 198% | -0.89% | -0.66 | 0.33 |
| high | -56% | 0.25% | 0.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVM@2004-01-02 | CVM | 0.109% | -24.1% | 312 |
| UNFI@2004-01-02 | UNFI | 0.104% | -23.1% | 710 |
| STRP@2013-08-01 | STRP | -0.102% | 22.7% | 343 |
| FIZ@2004-01-02 | FIZZ | -0.102% | 22.6% | 652 |
| URBN@2004-01-02 | URBN | -0.094% | 20.8% | 1580 |
| AA@2016-11-01 | AA | 0.087% | -19.3% | 600 |
| ADBE@2004-01-02 | ADBE | 0.086% | -19.1% | 1601 |
| NVAX@2004-01-02 | NVAX | -0.083% | 18.5% | 623 |
| EV@2004-01-02 | EV | -0.082% | 18.1% | 1434 |
| W@2014-10-02 | W | -0.075% | 16.6% | 997 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00434 | 151.2% | -0.6568% | 14.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00518 | 112.2% | -0.5810% | 12.9% |  |
| 2020-10-08 | EV@2004-01-02 | EV | -0.01094 | 48.1% | -0.5268% | 11.7% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02172 | 22.9% | 0.4981% | -11.1% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02412 | 20.1% | 0.4836% | -10.7% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.01338 | 28.1% | -0.3755% | 8.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00298 | 121.7% | -0.3620% | 8.0% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.02835 | 12.2% | 0.3470% | -7.7% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01160 | 27.8% | -0.3223% | 7.2% |  |
| 2019-01-16 | UNFI@2004-01-02 | UNFI | -0.01134 | 28.3% | -0.3209% | 7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.07 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **26,476**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
