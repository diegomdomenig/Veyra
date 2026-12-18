# r2_fl73_surprisal_warning_score__small

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 126 sessions; the less liquid half only (ranks 1,001-2,000 by 63-session dollar volume through t-1; others neutral).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 12% / 25% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 28% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.46 |
| residual Sharpe after momentum and reversal | 0.46 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.37 |
| rank IC x 100 | 0.09 | 0.11 |
| IC t-stat | 1.76 | 2.18 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.39 |
| Sharpe, gross, best-net half-life | 0.51 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.08 |
| best-net half-life | 5 | 5 |
| style R² | 0.15 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.46** | 0.10 | 0.00 | 0.09 |
| unsmoothed (h0) | 0.56 | 0.46 | 0.10 | 0.00 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.01 | 0.20 | 0.05 | -0.05 | 0.08 | 0.28 | -0.00 | 0.19 | -0.04 | -0.11 | -0.23 | -0.21 | -0.25 | 0.12 | 0.15 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.56 | 0.19% | 0.46% | 3.7% |
| 2 | 0.14 | 0.52 | 0.22% | 0.37% | 2.9% |
| 5 | 0.14 | 0.51 | 0.22% | 0.34% | 2.7% |
| 10 | 0.13 | 0.49 | 0.21% | 0.32% | 2.5% |
| 20 | 0.11 | 0.45 | 0.17% | 0.30% | 2.4% |
| 40 | 0.04 | 0.38 | 0.07% | 0.29% | 2.3% |
| 60 | 0.02 | 0.35 | 0.04% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.10 | 0.10 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.81 | -1.33 | -0.81 | -1.33 | -0.88 | -1.32 |
| 2013 | -0.07 | 1.44 | 0.92 | 1.44 | 0.92 | 1.22 | 0.80 |
| 2014 | 0.17 | 1.11 | 0.64 | 1.11 | 0.64 | 1.23 | 0.83 |
| 2015 | 0.11 | 0.49 | 0.10 | 0.49 | 0.10 | 0.38 | 0.05 |
| 2016 | -0.18 | -0.93 | -1.38 | -0.93 | -1.38 | -1.07 | -1.46 |
| 2017 | 0.30 | 2.04 | 1.60 | 2.04 | 1.60 | 1.91 | 1.56 |
| 2018 | 0.36 | 1.87 | 1.40 | 1.87 | 1.40 | 2.02 | 1.63 |
| 2019 | 0.13 | 0.85 | 0.45 | 0.85 | 0.45 | 0.79 | 0.45 |
| 2020 | 0.21 | 0.75 | 0.35 | 0.75 | 0.35 | 0.54 | 0.19 |
| 2021 | -0.03 | -1.14 | -1.60 | -1.14 | -1.60 | -0.93 | -1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: 32% of the gross P&L (12% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.70% against 0.90%).
- Against the market: long side 0.45% a year (Sharpe 0.23), short side 0.43% (Sharpe 0.21; positive = its names lagged the market); long share 51%. Raw: long 8.33%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 155% | 1.40% | 1.02 | 0.68 |
| mid | -55% | -0.50% | -0.54 | 0.32 |
| high | 0% | 0.00% | 0.33 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | 0.073% | 8.1% | 1395 |
| ICPT@2012-10-11 | ICPT | 0.057% | 6.3% | 297 |
| HEES@2006-01-31 | HEES | 0.054% | 6.0% | 2411 |
| HIBB@2004-01-02 | HIBB | -0.052% | -5.8% | 2425 |
| ITCI@2014-01-31 | ITCI | 0.052% | 5.7% | 1395 |
| ESPR@2013-06-26 | ESPR | 0.049% | 5.4% | 1163 |
| CYTK@2004-04-29 | CYTK | -0.048% | -5.4% | 1089 |
| AMHC@2004-01-02 | TVTY | -0.048% | -5.3% | 2488 |
| PTC@2004-01-02 | PAR | 0.047% | 5.2% | 441 |
| ADPT@2014-06-25 | ADPT | 0.045% | 5.0% | 226 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00142 | 281.1% | 0.3981% | 4.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00148 | 230.9% | -0.3419% | -3.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00178 | 168.1% | 0.2998% | 3.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00174 | 172.2% | 0.2994% | 3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00150 | 193.5% | 0.2909% | 3.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00150 | 170.8% | -0.2565% | -2.9% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00320 | -73.9% | 0.2362% | 2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00163 | 145.0% | 0.2361% | 2.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00212 | 103.9% | -0.2201% | -2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00127 | 171.6% | -0.2178% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | -0.09 | 3.85 |

## Trials

Trials in this window, every evaluation counted: **63,478**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
