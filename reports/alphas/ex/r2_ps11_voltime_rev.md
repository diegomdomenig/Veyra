# r2_ps11_voltime_rev

Minus the industry-relative move over the last 5 ADV-days of traded volume (walk back until volume sums to 5x median ADV, at most 15 days) over sigma*sqrt 5: catalogue main.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.41 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 13.7% |
| cost-model cost a year | 4.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.73% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.70 |
| residual Sharpe after momentum and reversal | 0.44 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.72 |
| rank IC x 100 | 0.03 | 0.12 |
| IC t-stat | 0.20 | 0.65 |
| P&L t-stat, gross, unsmoothed | 2.22 | 1.94 |
| Sharpe, gross, best-net half-life | 0.54 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.61 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.44** | 0.00 | 0.84 | 0.91 |
| unsmoothed (h0) | 0.88 | 0.44 | 0.00 | 0.84 | 0.91 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.36 | 0.04 | -0.13 | 0.07 | 0.26 | -0.46 | -0.49 | -0.16 | -0.32 | 0.23 | 0.32 | 0.22 | 0.22 | -0.10 | 0.61 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | 0.88 | -4.67% | 7.33% | 58.2% |
| 2 | -0.47 | 0.84 | -1.61% | 4.27% | 33.9% |
| 5 | -0.16 | 0.77 | -0.57% | 3.08% | 24.4% |
| 10 | 0.02 | 0.72 | 0.07% | 2.32% | 18.4% |
| 20 | 0.02 | 0.54 | 0.07% | 1.73% | 13.7% |
| 40 | -0.08 | 0.30 | -0.34% | 1.29% | 10.3% |
| 60 | -0.17 | 0.15 | -0.71% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | -0.03 | -0.14 | -0.13 | -0.08 | -0.12 | -0.07 | -0.04 | 0.07 | 0.11 | 0.03 | -0.07 | -0.15 | -0.08 | -0.02 | -0.05 | -0.03 | -0.09 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 2.52 | -2.41 | 2.52 | -2.41 | 1.85 | 1.05 |
| 2013 | 0.27 | 2.32 | -3.43 | 2.32 | -3.43 | -0.10 | -1.09 |
| 2014 | -0.31 | -0.56 | -4.38 | -0.56 | -4.38 | -0.64 | -1.30 |
| 2015 | -0.14 | 0.69 | -2.54 | 0.69 | -2.54 | -1.00 | -1.52 |
| 2016 | -0.45 | -0.50 | -3.84 | -0.50 | -3.84 | 1.37 | 0.64 |
| 2017 | 0.19 | 0.66 | -3.47 | 0.66 | -3.47 | 0.76 | -0.07 |
| 2018 | 0.29 | 1.31 | -2.51 | 1.31 | -2.51 | -0.10 | -0.82 |
| 2019 | -0.56 | -0.51 | -3.94 | -0.51 | -3.94 | 2.07 | 1.36 |
| 2020 | 0.76 | 2.27 | 1.28 | 2.27 | 1.28 | 0.79 | 0.55 |
| 2021 | -0.03 | 0.57 | -1.29 | 0.57 | -1.29 | 1.01 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 2.85% against 2.91%).
- Against the market: long side 1.64% a year (Sharpe 0.90), short side 1.27% (Sharpe 0.81; positive = its names lagged the market); long share 56%. Raw: long 9.52%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.60% | 0.48 | 0.33 |
| mid | 41% | 1.19% | 0.88 | 0.34 |
| high | 39% | 1.12% | 0.84 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.042% | -1.5% | 2285 |
| VRX@2004-01-02 | BHC | 0.035% | 1.2% | 2517 |
| GCO@2004-01-02 | GCO | 0.034% | 1.2% | 2517 |
| CVI@2007-10-23 | CVI | -0.031% | -1.1% | 2517 |
| CWEI@2004-01-02 |  | -0.030% | -1.0% | 1337 |
| ICPT@2012-10-11 | ICPT | -0.029% | -1.0% | 2013 |
| SLCA@2012-02-01 | SLCA | 0.027% | 0.9% | 1740 |
| CSTM@2013-05-23 | CSTM | 0.027% | 0.9% | 1702 |
| CAKE@2004-01-02 | CAKE | 0.027% | 0.9% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.026% | 0.9% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00101 | 171.6% | 0.1740% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00054 | 281.1% | -0.1517% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1305% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00065 | 193.5% | 0.1252% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00109 | 108.0% | -0.1178% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1134% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00098 | 109.7% | 0.1070% | 0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00094 | 103.9% | -0.0978% | -0.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00110 | -87.3% | -0.0963% | -0.3% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00048 | 199.7% | -0.0963% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.04 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **6,974**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
