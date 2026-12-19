# r2_fq86_fscore__vs

The F-score sized by inverse volatility.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.08 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -405% / 11% / -42% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 2.15 |
| IC t-stat (Newey-West, 10 lags) | 6.32 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 6.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / -0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.02 |
| residual Sharpe after momentum and reversal | 0.08 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.13 |
| rank IC x 100 | 0.53 | 0.72 |
| IC t-stat | 6.32 | 5.73 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.05 |
| Sharpe, gross, best-net half-life | 0.22 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.30 |
| best-net half-life | 0 | 0 |
| style R² | 0.43 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.08** | 0.11 | 0.01 | 0.11 |
| unsmoothed (h0) | 0.22 | 0.08 | 0.11 | 0.01 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.16 | -0.31 | 0.03 | 0.03 | -0.25 | 0.28 | -0.03 | 0.02 | 0.25 | 0.01 | 0.01 | 0.38 | 0.09 | 0.04 | 0.43 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.22 | -0.43% | 0.50% | 4.0% |
| 2 | -0.33 | 0.14 | -0.48% | 0.44% | 3.5% |
| 5 | -0.36 | 0.10 | -0.52% | 0.41% | 3.3% |
| 10 | -0.39 | 0.06 | -0.56% | 0.39% | 3.1% |
| 20 | -0.42 | 0.02 | -0.59% | 0.37% | 2.9% |
| 40 | -0.35 | 0.07 | -0.50% | 0.35% | 2.8% |
| 60 | -0.32 | 0.10 | -0.44% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.51 | 0.48 | 0.48 | 0.47 | 0.47 | 0.46 | 0.47 | 0.45 | 0.43 | 0.43 | 0.42 | 0.41 | 0.42 | 0.41 | 0.41 | 0.41 | 0.41 | 0.40 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 0.13 | -0.70 | 0.13 | -0.70 | 0.13 | -0.70 |
| 2013 | 0.32 | -0.79 | -1.57 | -0.79 | -1.57 | -0.79 | -1.57 |
| 2014 | 0.85 | 1.10 | 0.39 | 1.10 | 0.39 | 1.10 | 0.39 |
| 2015 | 0.78 | 1.05 | 0.47 | 1.05 | 0.47 | 1.05 | 0.47 |
| 2016 | 0.56 | 0.49 | -0.05 | 0.49 | -0.05 | 0.49 | -0.05 |
| 2017 | 0.77 | 0.56 | -0.07 | 0.56 | -0.07 | 0.56 | -0.07 |
| 2018 | 0.44 | -0.01 | -0.62 | -0.01 | -0.62 | -0.01 | -0.62 |
| 2019 | -0.10 | -1.36 | -1.99 | -1.36 | -1.99 | -1.36 | -1.99 |
| 2020 | -0.04 | -1.58 | -1.92 | -1.58 | -1.92 | -1.58 | -1.92 |
| 2021 | 1.31 | 2.60 | 2.25 | 2.60 | 2.25 | 2.60 | 2.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: -405% of the gross P&L (11% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.50% against 0.32%).
- Against the market: long side 0.45% a year (Sharpe 0.27), short side -0.16% (Sharpe -0.11; positive = its names lagged the market); long share 154%. Raw: long 8.32%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 0.30% | 0.39 | 0.29 |
| mid | 81% | 0.26% | 0.34 | 0.32 |
| high | -75% | -0.24% | -0.34 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.040% | -12.4% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.035% | -10.9% | 2517 |
| AVII@2004-01-02 | SRPT | -0.032% | -9.9% | 2328 |
| REGN@2004-01-02 | REGN | -0.031% | -9.6% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.029% | 9.0% | 2517 |
| NBIX@2004-01-02 | NBIX | -0.028% | -8.6% | 2392 |
| DLX@2004-01-02 | DLX | 0.027% | 8.6% | 2517 |
| PANW@2012-07-20 | PANW | -0.026% | -8.2% | 2081 |
| HII@2011-03-31 | HII | 0.026% | 8.0% | 2391 |
| MRVL@2004-01-02 | MRVL | -0.025% | -7.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00106 | 171.6% | -0.1818% | -5.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00040 | 281.1% | -0.1129% | -3.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00032 | 295.4% | -0.0960% | -3.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00144 | 66.2% | 0.0954% | 3.0% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00127 | 71.5% | -0.0911% | -2.9% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00107 | 80.4% | -0.0857% | -2.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00104 | 81.1% | -0.0839% | -2.6% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00138 | 55.4% | 0.0764% | 2.4% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00130 | 58.5% | 0.0759% | 2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00050 | 151.2% | -0.0754% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.62 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **82,980**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
