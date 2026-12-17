# r2_ps11_voltime_rev__exj

PS11 main with PS6's jump days (|z| > 3 on dollar volume > 2x norm) on the clock but their move left out.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.18 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.36 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.39 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 13.6% |
| cost-model cost a year | 4.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / 0.77% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.74 |
| residual Sharpe after momentum and reversal | 0.68 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.76 |
| rank IC x 100 | 0.03 | 0.13 |
| IC t-stat | 0.18 | 0.69 |
| P&L t-stat, gross, unsmoothed | 2.36 | 2.06 |
| Sharpe, gross, best-net half-life | 0.54 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.68** | 0.00 | 0.83 | 0.90 |
| unsmoothed (h0) | 0.93 | 0.68 | 0.00 | 0.83 | 0.90 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.37 | 0.05 | -0.13 | 0.06 | 0.23 | -0.46 | -0.50 | -0.18 | -0.30 | 0.20 | 0.31 | 0.21 | 0.08 | -0.11 | 0.60 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.39 | 0.93 | -4.54% | 7.33% | 58.2% |
| 2 | -0.48 | 0.83 | -1.64% | 4.24% | 33.7% |
| 5 | -0.17 | 0.77 | -0.59% | 3.05% | 24.2% |
| 10 | 0.02 | 0.72 | 0.06% | 2.30% | 18.3% |
| 20 | 0.02 | 0.54 | 0.07% | 1.71% | 13.6% |
| 40 | -0.08 | 0.30 | -0.33% | 1.28% | 10.1% |
| 60 | -0.16 | 0.17 | -0.66% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.00 | -0.06 | -0.16 | -0.11 | -0.07 | -0.12 | -0.09 | -0.06 | 0.10 | 0.13 | 0.04 | -0.06 | -0.13 | -0.06 | -0.01 | -0.05 | -0.06 | -0.12 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 2.17 | -2.74 | 2.17 | -2.74 | 1.51 | 0.69 |
| 2013 | 0.30 | 2.77 | -3.06 | 2.77 | -3.06 | 0.23 | -0.80 |
| 2014 | -0.25 | -0.27 | -4.17 | -0.27 | -4.17 | -0.68 | -1.35 |
| 2015 | -0.09 | 0.85 | -2.43 | 0.85 | -2.43 | -0.83 | -1.36 |
| 2016 | -0.36 | -0.25 | -3.63 | -0.25 | -3.63 | 1.33 | 0.57 |
| 2017 | 0.21 | 0.88 | -3.32 | 0.88 | -3.32 | 1.04 | 0.18 |
| 2018 | 0.19 | 0.91 | -2.97 | 0.91 | -2.97 | -0.30 | -1.02 |
| 2019 | -0.60 | -0.57 | -3.98 | -0.57 | -3.98 | 2.02 | 1.31 |
| 2020 | 0.76 | 2.33 | 1.32 | 2.33 | 1.32 | 0.77 | 0.52 |
| 2021 | -0.00 | 0.59 | -1.30 | 0.59 | -1.30 | 1.07 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.97% against 3.03%).
- Against the market: long side 1.68% a year (Sharpe 0.93), short side 1.36% (Sharpe 0.88; positive = its names lagged the market); long share 55%. Raw: long 9.53%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.64% | 0.51 | 0.34 |
| mid | 41% | 1.23% | 0.94 | 0.34 |
| high | 38% | 1.16% | 0.89 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.041% | -1.3% | 2285 |
| VRX@2004-01-02 | BHC | 0.033% | 1.1% | 2517 |
| GCO@2004-01-02 | GCO | 0.033% | 1.1% | 2517 |
| CVI@2007-10-23 | CVI | -0.032% | -1.0% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.029% | -1.0% | 2013 |
| CAKE@2004-01-02 | CAKE | 0.029% | 0.9% | 2517 |
| CWEI@2004-01-02 |  | -0.027% | -0.9% | 1337 |
| NAHC@2005-04-21 | HOLI | 0.027% | 0.9% | 2390 |
| SLCA@2012-02-01 | SLCA | 0.027% | 0.9% | 1740 |
| CENX@2004-01-02 | CENX | 0.025% | 0.8% | 2078 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00106 | 171.6% | 0.1813% | 0.6% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00059 | 281.1% | -0.1665% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1348% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00068 | 193.5% | 0.1311% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00109 | 108.0% | -0.1183% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1142% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00101 | 109.7% | 0.1112% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00051 | 199.7% | -0.1022% | -0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00077 | 124.5% | 0.0961% | 0.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00092 | 103.9% | -0.0954% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.05 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **4,328**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
