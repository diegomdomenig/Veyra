# r2_pr17_predicted_jump_premium__annual_q12_any

As __annual_q12_w14 on price-volume or volume-only events.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 10% / 11% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.71 |
| IC t-stat (Newey-West, 10 lags) | 5.15 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 5.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.48 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.10% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.69 |
| residual Sharpe after momentum and reversal | 0.90 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.60 |
| rank IC x 100 | 0.41 | 0.16 |
| IC t-stat | 5.15 | 2.00 |
| P&L t-stat, gross, unsmoothed | 2.73 | 1.95 |
| Sharpe, gross, best-net half-life | 0.39 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **0.90** | 0.09 | -0.00 | 0.13 |
| unsmoothed (h0) | 0.97 | 0.90 | 0.09 | -0.00 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.17 | 0.36 | -0.05 | 0.00 | 0.22 | 0.55 | -0.02 | 0.49 | -0.02 | -0.36 | -0.43 | -0.44 | -0.22 | 0.42 | 0.65 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.48 | 0.97 | -1.67% | 2.51% | 19.9% |
| 2 | -0.86 | 0.86 | -1.06% | 1.87% | 14.8% |
| 5 | -0.66 | 0.69 | -0.89% | 1.57% | 12.5% |
| 10 | -0.54 | 0.50 | -0.81% | 1.31% | 10.4% |
| 20 | -0.33 | 0.41 | -0.57% | 1.03% | 8.1% |
| 40 | -0.12 | 0.39 | -0.25% | 0.77% | 6.1% |
| 60 | -0.03 | 0.39 | -0.07% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.38 | 0.32 | 0.30 | 0.27 | 0.20 | 0.17 | 0.15 | 0.10 | 0.06 | 0.04 | 0.03 | 0.01 | -0.02 | -0.03 | -0.02 | -0.03 | -0.02 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 1.94 | -1.36 | 1.94 | -1.36 | -0.07 | -0.71 |
| 2013 | 0.26 | -0.42 | -3.77 | -0.42 | -3.77 | -0.74 | -1.52 |
| 2014 | 0.47 | 1.44 | -1.98 | 1.44 | -1.98 | -0.61 | -1.37 |
| 2015 | 0.56 | 1.35 | -1.65 | 1.35 | -1.65 | 1.59 | 1.07 |
| 2016 | 0.41 | 0.03 | -2.46 | 0.03 | -2.46 | -1.20 | -1.66 |
| 2017 | 0.21 | -0.12 | -3.26 | -0.12 | -3.26 | 0.77 | 0.19 |
| 2018 | 0.34 | 0.95 | -1.81 | 0.95 | -1.81 | 0.40 | -0.08 |
| 2019 | 0.28 | 1.52 | -1.13 | 1.52 | -1.13 | -0.34 | -0.78 |
| 2020 | 0.60 | 2.44 | 0.97 | 2.44 | 0.97 | 2.03 | 1.78 |
| 2021 | 0.30 | 0.02 | -1.93 | 0.02 | -1.93 | 0.05 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: 45% of the gross P&L (10% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.01% against 1.09%).
- Against the market: long side 0.89% a year (Sharpe 1.32), short side 0.21% (Sharpe 0.23; positive = its names lagged the market); long share 81%. Raw: long 8.72%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.14% | 0.21 | 0.31 |
| mid | 28% | 0.30% | 0.46 | 0.33 |
| high | 59% | 0.65% | 0.95 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.037% | 3.4% | 2331 |
| TDSC@2004-01-02 | DDD | -0.028% | -2.6% | 2420 |
| BOOT@2014-10-30 | BOOT | 0.028% | 2.6% | 1288 |
| W@2014-10-02 | W | 0.028% | 2.6% | 1391 |
| AVGO@2009-08-06 | AVGO | 0.026% | 2.4% | 2517 |
| CONN@2004-01-02 | CONN | 0.026% | 2.4% | 1970 |
| AL@2011-04-19 | AL | 0.024% | 2.2% | 2271 |
| CDT@2004-01-02 | BDC | -0.023% | -2.2% | 2517 |
| FLR@2004-01-02 | FLR | 0.023% | 2.1% | 2517 |
| SM@2004-01-02 | SM | -0.023% | -2.1% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00089 | 146.0% | 0.1305% | 1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00108 | 120.1% | -0.1293% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 130.4% | -0.1138% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00074 | 151.2% | 0.1125% | 1.0% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.00161 | -69.2% | 0.1113% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00080 | 134.8% | 0.1084% | 1.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00116 | 92.8% | -0.1074% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00062 | 168.1% | 0.1046% | 1.0% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00130 | 80.4% | -0.1044% | -1.0% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00134 | 71.5% | -0.0956% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.27 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **4,132**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
