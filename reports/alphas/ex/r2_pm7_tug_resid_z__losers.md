# r2_pm7_tug_resid_z__losers

Main among past losers only (12-1 total T-stat below the median).

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.98 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.97 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 16% / 10% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.46 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 1.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.84 | 0.25 |
| residual Sharpe after momentum and reversal | 0.98 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.40 |
| rank IC x 100 | 0.15 | 0.28 |
| IC t-stat | 2.46 | 3.16 |
| P&L t-stat, gross, unsmoothed | 2.45 | 0.72 |
| Sharpe, gross, best-net half-life | 0.97 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.97 | **0.98** | 0.06 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.84 | 0.82 | 0.07 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.25 | 0.04 | 0.02 | -0.28 | 0.15 | 0.10 | -0.06 | 0.14 | -0.02 | -0.01 | 0.13 | 0.01 | -0.13 | 0.19 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.84 | -0.58% | 1.87% | 14.9% |
| 2 | 0.21 | 0.84 | 0.38% | 0.89% | 7.0% |
| 5 | 0.39 | 0.88 | 0.69% | 0.62% | 4.9% |
| 10 | 0.48 | 0.90 | 0.84% | 0.48% | 3.8% |
| 20 | 0.55 | 0.92 | 0.94% | 0.39% | 3.1% |
| 40 | 0.61 | 0.96 | 1.01% | 0.34% | 2.7% |
| 60 | 0.62 | 0.97 | 1.03% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.18 | 0.17 | 0.17 | 0.18 | 0.21 | 0.21 | 0.19 | 0.20 | 0.22 | 0.21 | 0.19 | 0.18 | 0.20 | 0.19 | 0.18 | 0.21 | 0.20 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.45 | 1.12 | 1.06 | -0.07 | 1.45 | 1.12 |
| 2013 | 0.14 | 1.97 | 1.59 | 1.89 | 0.45 | 1.97 | 1.59 |
| 2014 | 0.33 | 2.73 | 2.31 | 3.05 | 1.47 | 2.73 | 2.31 |
| 2015 | 0.10 | 0.39 | 0.04 | 0.78 | -0.35 | 0.39 | 0.04 |
| 2016 | 0.18 | 2.00 | 1.69 | 2.25 | 1.16 | 2.00 | 1.69 |
| 2017 | 0.15 | 1.60 | 1.26 | 1.82 | 0.64 | 1.60 | 1.26 |
| 2018 | 0.71 | 1.78 | 1.44 | 2.42 | 1.21 | 1.78 | 1.44 |
| 2019 | 0.16 | -0.21 | -0.59 | 0.16 | -1.02 | -0.21 | -0.59 |
| 2020 | -0.24 | -0.97 | -1.28 | -2.01 | -2.87 | -0.97 | -1.28 |
| 2021 | -0.18 | 0.10 | -0.24 | -0.81 | -2.07 | 0.10 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.97

- Top 1% of name-days: 32% of the gross P&L (16% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.55% against 1.59%).
- Against the market: long side 0.20% a year (Sharpe 0.10), short side 1.39% (Sharpe 0.63; positive = its names lagged the market); long share 12%. Raw: long 8.06%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.94% | 0.88 | 0.40 |
| mid | 29% | 0.46% | 0.50 | 0.32 |
| high | 12% | 0.19% | 0.23 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.054% | 3.4% | 1913 |
| NTN@2004-01-02 | BTX | -0.049% | -3.1% | 127 |
| TGH@2007-10-10 | TGH | 0.049% | 3.1% | 2517 |
| APA@2004-01-02 | APA | -0.046% | -2.9% | 2496 |
| BCEI@2011-12-15 |  | -0.042% | -2.6% | 1318 |
| VET@2013-03-12 | VET | 0.041% | 2.6% | 314 |
| CAND@2004-01-02 | ICON | 0.040% | 2.5% | 1469 |
| AMED@2004-01-02 | AMED | 0.036% | 2.3% | 2517 |
| MCP@2010-07-29 | MCP | 0.036% | 2.3% | 524 |
| W@2014-10-02 | W | 0.036% | 2.2% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00299 | 146.0% | -0.4360% | -2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00179 | 171.6% | -0.3076% | -1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00146 | 199.7% | -0.2914% | -1.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00095 | 281.1% | 0.2680% | 1.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00191 | 120.1% | 0.2294% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 230.9% | -0.1880% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00109 | 168.1% | -0.1824% | -1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00131 | 124.5% | 0.1632% | 1.0% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00185 | -82.8% | -0.1534% | -1.0% | yes |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00168 | -87.3% | -0.1469% | -0.9% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.45% against 1.54%).
- Against the market: long side 0.17% a year (Sharpe 0.07), short side 1.36% (Sharpe 0.48; positive = its names lagged the market); long share 11%. Raw: long 8.05%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.00% | 0.83 | 0.40 |
| mid | 31% | 0.48% | 0.46 | 0.32 |
| high | 4% | 0.06% | 0.06 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | -0.062% | -4.0% | 506 |
| PBYI@2012-10-19 | PBYI | 0.054% | 3.5% | 1310 |
| TCBI@2004-01-02 | TCBI | 0.050% | 3.3% | 1430 |
| CAND@2004-01-02 | ICON | 0.048% | 3.1% | 961 |
| PETD@2004-01-02 | PDCE | 0.044% | 2.9% | 1696 |
| FLOWw@2015-09-14 | FLOW | 0.043% | 2.8% | 540 |
| DERM@2014-10-03 | DERM | -0.042% | -2.7% | 606 |
| PVAC@2016-12-28 | PVAC | 0.041% | 2.7% | 234 |
| F@2004-01-02 | F | -0.041% | -2.7% | 1875 |
| APA@2004-01-02 | APA | -0.041% | -2.7% | 2127 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00278 | 171.6% | -0.4776% | -3.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00277 | 146.0% | -0.4044% | -2.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00142 | 199.7% | -0.2826% | -1.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00085 | 281.1% | 0.2398% | 1.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00272 | -87.3% | -0.2372% | -1.5% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00188 | 120.1% | 0.2254% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00073 | 295.4% | 0.2162% | 1.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00230 | 91.1% | -0.2096% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00115 | 168.1% | -0.1936% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00168 | 112.2% | 0.1885% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.07 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **18,790**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
