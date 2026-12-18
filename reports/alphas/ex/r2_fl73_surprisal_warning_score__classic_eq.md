# r2_fl73_surprisal_warning_score__classic_eq

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A (the classic set); known by 15:30, member on the known day, same kind within 5 sessions counted once) of 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; equal weights; half-life 126 sessions.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -185% / 11% / -26% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 60% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.31 | 0.21 |
| residual Sharpe after momentum and reversal | 0.20 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.15 |
| rank IC x 100 | 0.01 | 0.05 |
| IC t-stat | 0.29 | 1.07 |
| P&L t-stat, gross, unsmoothed | 0.96 | 0.65 |
| Sharpe, gross, best-net half-life | 0.31 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.27 |
| best-net half-life | 0 | 0 |
| style R² | 0.17 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.20** | 0.06 | 0.00 | 0.08 |
| unsmoothed (h0) | 0.31 | 0.20 | 0.06 | 0.00 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | 0.18 | 0.00 | -0.03 | 0.00 | 0.27 | -0.03 | 0.25 | -0.04 | -0.17 | -0.26 | -0.22 | -0.28 | 0.13 | 0.17 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.31 | -0.21% | 0.27% | 2.2% |
| 2 | -0.24 | 0.27 | -0.23% | 0.25% | 2.0% |
| 5 | -0.25 | 0.25 | -0.25% | 0.25% | 2.0% |
| 10 | -0.26 | 0.24 | -0.26% | 0.24% | 1.9% |
| 20 | -0.29 | 0.20 | -0.29% | 0.24% | 1.9% |
| 40 | -0.34 | 0.14 | -0.34% | 0.23% | 1.9% |
| 60 | -0.37 | 0.12 | -0.36% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.02 | 0.02 | 0.02 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.85 | -1.46 | -0.85 | -1.46 | -0.85 | -1.46 |
| 2013 | 0.05 | 0.24 | -0.38 | 0.24 | -0.38 | 0.24 | -0.38 |
| 2014 | 0.04 | 0.67 | 0.10 | 0.67 | 0.10 | 0.67 | 0.10 |
| 2015 | -0.09 | -0.23 | -0.75 | -0.23 | -0.75 | -0.23 | -0.75 |
| 2016 | 0.17 | 0.37 | -0.19 | 0.37 | -0.19 | 0.37 | -0.19 |
| 2017 | 0.05 | 0.89 | 0.33 | 0.89 | 0.33 | 0.89 | 0.33 |
| 2018 | 0.33 | 2.34 | 1.79 | 2.34 | 1.79 | 2.34 | 1.79 |
| 2019 | -0.13 | 0.88 | 0.31 | 0.88 | 0.31 | 0.88 | 0.31 |
| 2020 | 0.02 | 0.67 | 0.19 | 0.67 | 0.19 | 0.67 | 0.19 |
| 2021 | -0.16 | -1.34 | -1.76 | -1.34 | -1.76 | -1.34 | -1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: -185% of the gross P&L (11% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.23% against 0.31%).
- Against the market: long side 0.14% a year (Sharpe 0.27), short side 0.10% (Sharpe 0.14; positive = its names lagged the market); long share 57%. Raw: long 8.02%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 108% | 0.34% | 0.51 | 0.34 |
| mid | -12% | -0.04% | -0.06 | 0.33 |
| high | 4% | 0.01% | 0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -16.7% | 2285 |
| MELI@2007-08-10 | MELI | -0.033% | -10.6% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.031% | 9.9% | 989 |
| VRTX@2004-01-02 | VRTX | -0.029% | -9.4% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.029% | 9.3% | 442 |
| BRKS@2004-01-02 | AZTA | -0.028% | -9.1% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.028% | 9.0% | 2517 |
| AVII@2004-01-02 | SRPT | 0.028% | 8.9% | 2328 |
| EXAS@2004-01-02 | EXAS | -0.027% | -8.7% | 2517 |
| PI@2016-07-21 | PI | -0.026% | -8.3% | 1113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1603% | 5.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1546% | -5.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00054 | 281.1% | 0.1527% | 4.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00081 | 171.6% | -0.1396% | -4.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00118 | 108.3% | -0.1278% | -4.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00117 | 103.9% | -0.1220% | -3.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00068 | 168.1% | 0.1144% | 3.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00104 | 103.9% | -0.1079% | -3.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00047 | 230.9% | 0.1075% | 3.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00115 | 92.7% | -0.1068% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.08 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **61,910**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
