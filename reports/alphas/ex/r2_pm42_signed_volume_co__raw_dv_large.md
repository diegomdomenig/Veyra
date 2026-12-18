# r2_pm42_signed_volume_co__raw_dv_large

__raw_dv, more liquid half of the universe only.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 13% / 37% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.95 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 4.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.60 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.43% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 1.00% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.33 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.49 | 0.32 |
| residual Sharpe after momentum and reversal | 0.40 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.29 |
| rank IC x 100 | 0.45 | 0.52 |
| IC t-stat | 3.95 | 3.62 |
| P&L t-stat, gross, unsmoothed | 1.57 | 1.01 |
| Sharpe, gross, best-net half-life | 0.47 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.83 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.40** | 0.71 | -0.03 | 0.79 |
| unsmoothed (h0) | 0.49 | 0.40 | 0.71 | -0.03 | 0.79 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.12 | 0.21 | 0.01 | -0.05 | 0.02 | 0.88 | -0.02 | 0.39 | 0.14 | -0.36 | -0.36 | -0.32 | -0.28 | 0.29 | 0.83 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.60 | 0.49 | -5.77% | 7.30% | 58.0% |
| 2 | -0.22 | 0.46 | -0.89% | 2.54% | 20.2% |
| 5 | 0.08 | 0.45 | 0.36% | 1.33% | 10.6% |
| 10 | 0.20 | 0.44 | 0.87% | 0.81% | 6.4% |
| 20 | 0.26 | 0.44 | 1.15% | 0.53% | 4.2% |
| 40 | 0.31 | 0.45 | 1.33% | 0.40% | 3.2% |
| 60 | 0.33 | 0.47 | 1.43% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.43 | 0.46 | 0.47 | 0.47 | 0.45 | 0.48 | 0.42 | 0.44 | 0.43 | 0.47 | 0.42 | 0.41 | 0.42 | 0.39 | 0.41 | 0.42 | 0.38 | 0.40 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.32 | -2.21 | 0.32 | -2.21 | 0.25 | 0.09 |
| 2013 | 0.39 | 0.32 | -2.60 | 0.32 | -2.60 | 0.60 | 0.40 |
| 2014 | 0.46 | 0.70 | -2.44 | 0.70 | -2.44 | 0.45 | 0.22 |
| 2015 | 0.88 | 1.04 | -0.88 | 1.04 | -0.88 | 1.36 | 1.23 |
| 2016 | -0.11 | -0.65 | -3.13 | -0.65 | -3.13 | -1.02 | -1.17 |
| 2017 | 0.66 | 1.39 | -0.97 | 1.39 | -0.97 | 1.49 | 1.32 |
| 2018 | 0.54 | 0.74 | -1.42 | 0.74 | -1.42 | 0.43 | 0.28 |
| 2019 | 0.13 | -0.24 | -2.23 | -0.24 | -2.23 | -0.36 | -0.48 |
| 2020 | 0.48 | 0.37 | -1.03 | 0.37 | -1.03 | 0.75 | 0.65 |
| 2021 | 0.79 | 1.15 | -0.80 | 1.15 | -0.80 | 0.89 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: 1% of the gross P&L (13% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.50% against 1.78%).
- Against the market: long side 1.24% a year (Sharpe 0.41), short side 0.58% (Sharpe 0.28; positive = its names lagged the market); long share 68%. Raw: long 9.07%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 35% | 0.63% | 0.41 | 0.34 |
| high | 65% | 1.15% | 0.45 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.125% | 7.0% | 2225 |
| GME@2004-01-02 | GME | 0.113% | 6.4% | 2249 |
| INHX@2004-06-04 |  | 0.072% | 4.1% | 39 |
| AMC@2013-12-18 | AMC | 0.071% | 4.0% | 559 |
| NVDA@2004-01-02 | NVDA | 0.049% | 2.7% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.048% | 2.7% | 1358 |
| NVAX@2004-01-02 | NVAX | 0.047% | 2.7% | 906 |
| TNDM@2013-11-14 | TNDM | 0.045% | 2.5% | 885 |
| RDFN@2017-07-28 | RDFN | 0.045% | 2.5% | 497 |
| TSLA@2010-06-29 | TSLA | 0.043% | 2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00422 | 199.7% | 0.8437% | 4.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00477 | 140.1% | 0.6690% | 3.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00180 | 295.4% | -0.5317% | -3.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00397 | 95.2% | 0.3782% | 2.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00230 | 97.6% | -0.2247% | -1.3% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00353 | 61.9% | 0.2185% | 1.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00310 | 70.5% | 0.2184% | 1.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00241 | -86.4% | 0.2077% | 1.2% | yes |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00313 | -64.9% | 0.2031% | 1.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00185 | 108.0% | 0.2001% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.46 | 0.71 |

## Trials

Trials in this window, every evaluation counted: **38,096**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
