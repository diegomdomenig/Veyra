# r2_fl73_surprisal_warning_score__z_sq

FL73 surprisal warning score: minus the square of the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions; z transform (the weights size the bets) (convex: accumulation counts more than linearly).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -136% / 19% / -57% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.79% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.52 |
| residual Sharpe after momentum and reversal | 0.65 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.50 |
| rank IC x 100 | -0.02 | 0.16 |
| IC t-stat | -0.29 | 2.30 |
| P&L t-stat, gross, unsmoothed | 2.18 | 1.57 |
| Sharpe, gross, best-net half-life | 0.64 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.17 |
| best-net half-life | 20 | 20 |
| style R² | 0.18 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.65** | 0.10 | -0.01 | 0.09 |
| unsmoothed (h0) | 0.72 | 0.65 | 0.10 | -0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | 0.06 | 0.09 | -0.06 | -0.08 | 0.30 | 0.02 | 0.23 | 0.07 | -0.17 | -0.24 | -0.19 | -0.25 | 0.14 | 0.18 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.72 | 0.45% | 0.46% | 3.6% |
| 2 | 0.28 | 0.67 | 0.44% | 0.38% | 3.0% |
| 5 | 0.28 | 0.65 | 0.44% | 0.34% | 2.7% |
| 10 | 0.28 | 0.64 | 0.45% | 0.32% | 2.5% |
| 20 | 0.29 | 0.64 | 0.46% | 0.29% | 2.3% |
| 40 | 0.26 | 0.60 | 0.41% | 0.28% | 2.2% |
| 60 | 0.25 | 0.59 | 0.39% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.03 | -0.03 | -0.03 | -0.04 | -0.03 | -0.02 | -0.01 | -0.02 | -0.02 | -0.01 | -0.01 | -0.01 | -0.00 | -0.00 | 0.02 | 0.02 | 0.02 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | -0.40 | -0.98 | -0.40 | -0.98 | -0.67 | -1.11 |
| 2013 | -0.02 | 1.19 | 0.62 | 1.19 | 0.62 | 1.35 | 0.90 |
| 2014 | -0.38 | 1.48 | 0.98 | 1.48 | 0.98 | 1.21 | 0.84 |
| 2015 | 0.04 | 0.87 | 0.40 | 0.87 | 0.40 | 0.87 | 0.51 |
| 2016 | 0.26 | -0.11 | -0.56 | -0.11 | -0.56 | -0.15 | -0.51 |
| 2017 | -0.09 | 2.55 | 2.09 | 2.55 | 2.09 | 2.00 | 1.65 |
| 2018 | 0.62 | 1.58 | 1.14 | 1.58 | 1.14 | 1.94 | 1.58 |
| 2019 | 0.01 | 0.55 | 0.09 | 0.55 | 0.09 | 0.20 | -0.16 |
| 2020 | 0.13 | 1.34 | 0.93 | 1.34 | 0.93 | 1.28 | 0.95 |
| 2021 | -0.49 | -0.95 | -1.27 | -0.95 | -1.27 | -0.97 | -1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: -136% of the gross P&L (19% of the absolute contributions); top 10 names: -57%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.03% against 1.16%).
- Against the market: long side 0.12% a year (Sharpe 0.18), short side 0.92% (Sharpe 0.58; positive = its names lagged the market); long share 12%. Raw: long 8.00%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 0.88% | 0.86 | 0.35 |
| mid | 10% | 0.12% | 0.12 | 0.32 |
| high | 14% | 0.16% | 0.17 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.109% | -9.4% | 2285 |
| BE@2018-07-25 | BE | -0.086% | -7.5% | 547 |
| CSC@2004-01-02 |  | -0.064% | -5.5% | 1340 |
| SXI@2004-01-02 | SXI | -0.060% | -5.2% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.059% | -5.1% | 944 |
| MU@2004-01-02 | MU | -0.059% | -5.1% | 2517 |
| RCII@2004-01-02 | RCII | -0.058% | -5.0% | 2517 |
| SUPN@2012-05-01 | SUPN | -0.055% | -4.8% | 1638 |
| LCC@2005-09-27 | AAL | -0.055% | -4.7% | 2516 |
| HIBB@2004-01-02 | HIBB | -0.053% | -4.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00266 | 134.8% | -0.3589% | -3.1% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.00426 | -60.4% | 0.2571% | 2.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00270 | 92.7% | -0.2500% | -2.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00344 | 72.5% | -0.2498% | -2.2% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00391 | -62.3% | 0.2434% | 2.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00430 | -55.0% | 0.2367% | 2.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00228 | 103.9% | -0.2366% | -2.0% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00310 | 76.2% | -0.2363% | -2.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00227 | 103.9% | -0.2361% | -2.0% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00401 | 58.3% | -0.2338% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.24 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **63,184**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
