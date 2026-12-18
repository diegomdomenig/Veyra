# r2_pm59_seasonality_resid__hit_y2to4_large

Hit rate over years 2-4, more liquid half only.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -112% / 12% / -23% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 4.16 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0034 / 4.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.32 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.41 |
| residual Sharpe after momentum and reversal | 0.41 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.44 |
| rank IC x 100 | 0.24 | 0.27 |
| IC t-stat | 4.16 | 3.99 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.32 |
| Sharpe, gross, best-net half-life | 0.14 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.41** | 0.06 | 0.00 | 0.03 |
| unsmoothed (h0) | 0.47 | 0.41 | 0.06 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.10 | 0.10 | 0.08 | -0.05 | -0.03 | 0.37 | -0.03 | 0.53 | 0.03 | -0.35 | -0.37 | -0.23 | -0.30 | 0.31 | 0.43 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.32 | 0.47 | -5.46% | 5.98% | 47.5% |
| 2 | -1.43 | 0.14 | -2.61% | 2.61% | 20.7% |
| 5 | -1.00 | -0.01 | -1.96% | 1.69% | 13.4% |
| 10 | -0.76 | -0.05 | -1.60% | 1.24% | 9.9% |
| 20 | -0.54 | -0.01 | -1.20% | 0.92% | 7.3% |
| 40 | -0.31 | 0.09 | -0.73% | 0.68% | 5.4% |
| 60 | -0.20 | 0.14 | -0.48% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.18 | 0.12 | 0.09 | 0.12 | 0.10 | 0.12 | 0.10 | 0.11 | 0.07 | 0.05 | 0.08 | 0.08 | 0.06 | 0.07 | 0.04 | 0.02 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.88 | -3.73 | 0.88 | -3.73 | -0.85 | -1.35 |
| 2013 | 0.04 | 0.96 | -4.41 | 0.96 | -4.41 | -1.15 | -1.72 |
| 2014 | 0.15 | -0.52 | -5.40 | -0.52 | -5.40 | -0.04 | -0.54 |
| 2015 | 0.44 | 2.10 | -2.42 | 2.10 | -2.42 | 1.35 | 0.87 |
| 2016 | 0.47 | 1.20 | -2.74 | 1.20 | -2.74 | -1.12 | -1.45 |
| 2017 | 0.57 | 2.65 | -2.22 | 2.65 | -2.22 | 0.80 | 0.35 |
| 2018 | 0.14 | 0.92 | -3.28 | 0.92 | -3.28 | -0.22 | -0.69 |
| 2019 | -0.03 | -0.95 | -5.09 | -0.95 | -5.09 | 1.12 | 0.76 |
| 2020 | 0.46 | 0.76 | -1.80 | 0.76 | -1.80 | 1.45 | 1.22 |
| 2021 | -0.05 | -1.62 | -4.30 | -1.62 | -4.30 | -0.58 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: -112% of the gross P&L (12% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.85% against 0.77%).
- Against the market: long side 0.15% a year (Sharpe 0.08), short side 0.60% (Sharpe 0.34; positive = its names lagged the market); long share 20%. Raw: long 8.02%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 27% | 0.21% | 0.22 | 0.33 |
| high | 73% | 0.56% | 0.45 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.120% | -15.6% | 2249 |
| W@2014-10-02 | W | 0.071% | 9.2% | 1073 |
| PCG@2004-01-02 | PCG | -0.069% | -8.9% | 2517 |
| PVH@2004-01-02 | PVH | -0.058% | -7.5% | 2517 |
| AMC@2013-12-18 | AMC | -0.051% | -6.6% | 559 |
| MIDD@2004-01-02 | MIDD | 0.048% | 6.3% | 1925 |
| PLUG@2004-01-02 | PLUG | -0.044% | -5.7% | 439 |
| DXCM@2005-04-14 | DXCM | 0.042% | 5.5% | 1976 |
| ALGN@2004-01-02 | ALGN | 0.040% | 5.2% | 2438 |
| FSLR@2006-11-17 | FSLR | -0.039% | -5.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00309 | 98.0% | -0.3032% | -4.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00159 | 140.1% | 0.2226% | 2.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00218 | -86.4% | -0.1882% | -2.5% | yes |
| 2020-03-19 | CNK@2007-04-24 | CNK | -0.00254 | 73.1% | -0.1857% | -2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00167 | 103.9% | -0.1736% | -2.3% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | 0.00403 | -42.8% | -0.1723% | -2.2% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | 0.00262 | 65.5% | 0.1716% | 2.2% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00292 | 54.5% | -0.1588% | -2.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00214 | 73.9% | 0.1580% | 2.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00170 | -92.8% | 0.1575% | 2.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.17 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **46,510**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
