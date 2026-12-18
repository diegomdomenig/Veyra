# r2_fl73_surprisal_warning_score__z_hl63

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 63 sessions; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -97% / 15% / -29% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.54 |
| residual Sharpe after momentum and reversal | 0.67 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.51 |
| rank IC x 100 | 0.02 | 0.14 |
| IC t-stat | 0.28 | 2.40 |
| P&L t-stat, gross, unsmoothed | 2.18 | 1.62 |
| Sharpe, gross, best-net half-life | 0.60 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.08 |
| best-net half-life | 20 | 0 |
| style R² | 0.15 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.67** | 0.08 | -0.01 | 0.07 |
| unsmoothed (h0) | 0.73 | 0.67 | 0.08 | -0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.02 | 0.06 | 0.08 | -0.07 | -0.09 | 0.27 | 0.05 | 0.17 | 0.09 | -0.13 | -0.20 | -0.17 | -0.22 | 0.10 | 0.15 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.73 | 0.22% | 0.48% | 3.8% |
| 2 | 0.14 | 0.64 | 0.18% | 0.40% | 3.2% |
| 5 | 0.13 | 0.60 | 0.17% | 0.36% | 2.9% |
| 10 | 0.15 | 0.60 | 0.19% | 0.33% | 2.7% |
| 20 | 0.17 | 0.60 | 0.22% | 0.31% | 2.4% |
| 40 | 0.13 | 0.55 | 0.17% | 0.28% | 2.3% |
| 60 | 0.12 | 0.53 | 0.15% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.01 | 0.01 | 0.01 | -0.00 | 0.01 | 0.01 | 0.02 | 0.01 | 0.01 | 0.01 | 0.02 | 0.02 | 0.02 | 0.03 | 0.05 | 0.05 | 0.04 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 0.13 | -0.57 | 0.13 | -0.57 | -0.17 | -0.69 |
| 2013 | -0.12 | 0.63 | -0.07 | 0.63 | -0.07 | 0.68 | 0.15 |
| 2014 | -0.22 | 1.05 | 0.40 | 1.05 | 0.40 | 1.09 | 0.60 |
| 2015 | 0.07 | 0.28 | -0.35 | 0.28 | -0.35 | 0.19 | -0.27 |
| 2016 | 0.09 | 0.08 | -0.52 | 0.08 | -0.52 | -0.02 | -0.49 |
| 2017 | -0.14 | 2.42 | 1.82 | 2.42 | 1.82 | 1.69 | 1.25 |
| 2018 | 0.45 | 1.58 | 1.01 | 1.58 | 1.01 | 1.79 | 1.33 |
| 2019 | 0.12 | 0.92 | 0.38 | 0.92 | 0.38 | 0.52 | 0.10 |
| 2020 | 0.24 | 1.34 | 0.84 | 1.34 | 0.84 | 1.27 | 0.88 |
| 2021 | -0.20 | -0.63 | -1.04 | -0.63 | -1.04 | -0.64 | -0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: -97% of the gross P&L (15% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.83% against 0.95%).
- Against the market: long side 0.18% a year (Sharpe 0.31), short side 0.63% (Sharpe 0.53; positive = its names lagged the market); long share 22%. Raw: long 8.06%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | 0.93% | 1.13 | 0.34 |
| mid | 6% | 0.06% | 0.07 | 0.33 |
| high | -4% | -0.04% | -0.05 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.071% | -7.5% | 2285 |
| BE@2018-07-25 | BE | -0.050% | -5.3% | 547 |
| RUBI@2014-04-02 | MGNI | -0.048% | -5.0% | 944 |
| ADPT@2014-06-25 | ADPT | 0.045% | 4.7% | 442 |
| APPY@2007-08-28 | RIOT | 0.041% | 4.3% | 439 |
| HIBB@2004-01-02 | HIBB | -0.040% | -4.2% | 2517 |
| RCII@2004-01-02 | RCII | -0.040% | -4.2% | 2517 |
| MU@2004-01-02 | MU | -0.040% | -4.2% | 2517 |
| SXI@2004-01-02 | SXI | -0.037% | -3.9% | 2517 |
| CSC@2004-01-02 |  | -0.037% | -3.9% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00255 | 103.9% | -0.2644% | -2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00170 | 134.8% | -0.2295% | -2.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00270 | -75.9% | 0.2051% | 2.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00177 | 108.3% | -0.1918% | -2.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00253 | 72.5% | -0.1832% | -1.9% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00227 | -73.9% | 0.1674% | 1.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00213 | 76.2% | -0.1625% | -1.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00187 | 87.0% | -0.1624% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00173 | 92.7% | -0.1604% | -1.7% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00274 | 58.3% | -0.1596% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | -0.18 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **62,708**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
