# r2_fl73_surprisal_warning_score__tail5_hl63

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 63 sessions; kept only for the top 5% of members by the weighted sum (others 0).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -204% / 28% / -34% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.88 |
| IC t-stat (Newey-West, 10 lags) | -2.82 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0045 / -1.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / 0.93% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.51 |
| residual Sharpe after momentum and reversal | 0.54 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.56 |
| rank IC x 100 | -0.38 | -0.05 |
| IC t-stat | -2.82 | -0.45 |
| P&L t-stat, gross, unsmoothed | 1.81 | 1.57 |
| Sharpe, gross, best-net half-life | 0.56 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.54** | 0.08 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.58 | 0.54 | 0.08 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.00 | 0.09 | -0.04 | -0.10 | 0.24 | 0.01 | 0.19 | 0.07 | -0.16 | -0.21 | -0.16 | -0.19 | 0.11 | 0.14 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.58 | 0.05% | 0.91% | 7.2% |
| 2 | 0.07 | 0.52 | 0.14% | 0.68% | 5.4% |
| 5 | 0.10 | 0.50 | 0.21% | 0.58% | 4.6% |
| 10 | 0.15 | 0.52 | 0.31% | 0.49% | 3.9% |
| 20 | 0.22 | 0.56 | 0.43% | 0.41% | 3.3% |
| 40 | 0.24 | 0.56 | 0.44% | 0.35% | 2.8% |
| 60 | 0.25 | 0.56 | 0.45% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.35 | -0.32 | -0.31 | -0.32 | -0.33 | -0.30 | -0.29 | -0.29 | -0.29 | -0.30 | -0.29 | -0.29 | -0.27 | -0.26 | -0.25 | -0.21 | -0.23 | -0.21 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.60 | -1.06 | -1.79 | -1.06 | -1.79 | -1.31 | -1.70 |
| 2013 | -0.24 | 0.87 | 0.14 | 0.87 | 0.14 | 1.74 | 1.32 |
| 2014 | -0.58 | 2.17 | 1.46 | 2.17 | 1.46 | 1.28 | 0.94 |
| 2015 | -0.36 | -0.27 | -0.90 | -0.27 | -0.90 | 0.04 | -0.29 |
| 2016 | 0.09 | -0.49 | -1.02 | -0.49 | -1.02 | -0.23 | -0.56 |
| 2017 | -0.86 | 2.94 | 2.33 | 2.94 | 2.33 | 2.14 | 1.79 |
| 2018 | 0.20 | 1.74 | 1.19 | 1.74 | 1.19 | 2.19 | 1.87 |
| 2019 | 0.12 | 1.44 | 0.88 | 1.44 | 0.88 | 0.38 | 0.05 |
| 2020 | -0.05 | 1.59 | 1.11 | 1.59 | 1.11 | 1.47 | 1.16 |
| 2021 | -1.52 | -1.73 | -2.11 | -1.73 | -2.11 | -1.07 | -1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: -204% of the gross P&L (28% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.19% against 1.21%).
- Against the market: long side -0.34% a year (Sharpe -0.35), short side 1.29% (Sharpe 0.57; positive = its names lagged the market); long share -35%. Raw: long 7.54%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.60% | 0.44 | 0.36 |
| mid | 54% | 0.65% | 0.52 | 0.32 |
| high | -3% | -0.04% | -0.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.119% | -9.8% | 2285 |
| MARA@2014-07-28 | MARA | -0.097% | -8.0% | 251 |
| BE@2018-07-25 | BE | -0.097% | -8.0% | 547 |
| WFR@2004-01-02 | SUNE | -0.090% | -7.4% | 671 |
| FLR@2004-01-02 | FLR | -0.081% | -6.6% | 2517 |
| MU@2004-01-02 | MU | -0.080% | -6.6% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.074% | 6.1% | 2517 |
| ESI@2004-01-02 | ESI | 0.074% | 6.1% | 691 |
| CWH@2016-10-07 | CWH | -0.071% | -5.9% | 1070 |
| APPY@2007-08-28 | RIOT | 0.069% | 5.7% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00408 | 134.8% | -0.5505% | -4.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00524 | 103.9% | -0.5440% | -4.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00493 | 87.0% | -0.4292% | -3.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00375 | 108.3% | -0.4064% | -3.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00515 | -75.9% | 0.3910% | 3.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00527 | 72.5% | -0.3819% | -3.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00410 | 92.7% | -0.3805% | -3.1% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00501 | -73.9% | 0.3706% | 3.1% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00521 | 70.5% | -0.3674% | -3.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00515 | 64.9% | -0.3343% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.39 | -0.58 |

## Trials

Trials in this window, every evaluation counted: **63,254**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
