# r2_fl73_surprisal_warning_score__large

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions; the more liquid half only (ranks 1-1,000 by 63-session dollar volume through t-1; others neutral).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.05 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.09 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 12% / -71% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 21% |
| event IC (scored names only), mean / t-stat | 0.0026 / 3.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.19% / 0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | -0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | -0.06 |
| residual Sharpe after momentum and reversal | 0.05 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | -0.10 |
| rank IC x 100 | 0.01 | 0.03 |
| IC t-stat | 0.29 | 0.47 |
| P&L t-stat, gross, unsmoothed | 0.38 | -0.19 |
| Sharpe, gross, best-net half-life | 0.12 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.46 |
| best-net half-life | 0 | 0 |
| style R² | 0.16 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.05** | 0.09 | -0.02 | 0.07 |
| unsmoothed (h0) | 0.12 | 0.05 | 0.09 | -0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.03 | 0.17 | 0.06 | -0.11 | -0.04 | 0.27 | 0.03 | 0.20 | 0.05 | -0.13 | -0.15 | -0.18 | -0.20 | 0.12 | 0.16 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.12 | -0.52% | 0.44% | 3.5% |
| 2 | -0.37 | 0.05 | -0.52% | 0.35% | 2.8% |
| 5 | -0.39 | 0.01 | -0.55% | 0.31% | 2.5% |
| 10 | -0.40 | -0.01 | -0.55% | 0.29% | 2.3% |
| 20 | -0.40 | -0.03 | -0.56% | 0.27% | 2.2% |
| 40 | -0.41 | -0.04 | -0.57% | 0.26% | 2.0% |
| 60 | -0.42 | -0.06 | -0.59% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | -0.00 | -0.01 | -0.00 | -0.00 | -0.00 | -0.00 | -0.00 | -0.00 | 0.01 | 0.00 | 0.01 | 0.00 | 0.00 | 0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.65 | 1.19 | 1.65 | 1.19 | 1.65 | 1.19 |
| 2013 | -0.38 | -2.22 | -2.79 | -2.22 | -2.79 | -2.22 | -2.79 |
| 2014 | -0.27 | -0.50 | -1.00 | -0.50 | -1.00 | -0.50 | -1.00 |
| 2015 | -0.05 | -0.64 | -1.27 | -0.64 | -1.27 | -0.64 | -1.27 |
| 2016 | -0.04 | 0.33 | -0.24 | 0.33 | -0.24 | 0.33 | -0.24 |
| 2017 | 0.18 | 0.25 | -0.37 | 0.25 | -0.37 | 0.25 | -0.37 |
| 2018 | -0.04 | -0.10 | -0.65 | -0.10 | -0.65 | -0.10 | -0.65 |
| 2019 | 0.17 | 0.68 | 0.15 | 0.68 | 0.15 | 0.68 | 0.15 |
| 2020 | 0.20 | 0.84 | 0.45 | 0.84 | 0.45 | 0.84 | 0.45 |
| 2021 | 0.14 | 0.07 | -0.29 | 0.07 | -0.29 | 0.07 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: -71%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.12% against 0.17%).
- Against the market: long side -0.19% a year (Sharpe -0.10), short side 0.27% (Sharpe 0.16; positive = its names lagged the market); long share -231%. Raw: long 7.69%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 171% | 0.30% | 0.31 | 0.34 |
| high | -71% | -0.12% | -0.11 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.063% | -36.2% | 2249 |
| TSLA@2010-06-29 | TSLA | -0.060% | -34.7% | 2517 |
| REGN@2004-01-02 | REGN | 0.054% | 31.3% | 2517 |
| STMP@2004-01-02 |  | -0.050% | -28.5% | 1442 |
| MU@2004-01-02 | MU | -0.048% | -27.6% | 2517 |
| VRTX@2004-01-02 | VRTX | -0.047% | -27.1% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.047% | 27.0% | 1276 |
| ROKU@2017-09-28 | ROKU | 0.046% | 26.5% | 818 |
| CSC@2004-01-02 |  | -0.044% | -25.6% | 1340 |
| RH@2012-11-02 | RH | 0.041% | 23.8% | 2054 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00182 | 295.4% | 0.5366% | 30.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00251 | 199.7% | 0.5008% | 28.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00214 | 140.1% | 0.2994% | 17.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00162 | 134.8% | -0.2188% | -12.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00332 | 65.5% | -0.2174% | -12.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00216 | 95.2% | -0.2061% | -11.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00189 | -92.8% | 0.1756% | 10.1% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00252 | 64.9% | -0.1632% | -9.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00147 | 103.9% | -0.1532% | -8.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00200 | 76.2% | -0.1527% | -8.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.01 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **63,520**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
