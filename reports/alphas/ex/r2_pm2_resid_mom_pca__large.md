# r2_pm2_resid_mom_pca__large

Main, only the more liquid half of the universe.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.15 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 13% / 36% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 4.56 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 4.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.84% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.06 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | 0.41 | 0.04 |
| residual Sharpe after momentum and reversal | 0.15 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.06 |
| rank IC x 100 | 0.53 | 0.47 |
| IC t-stat | 4.56 | 3.30 |
| P&L t-stat, gross, unsmoothed | 1.33 | 0.13 |
| Sharpe, gross, best-net half-life | 0.38 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | -0.04 |
| best-net half-life | 10 | 40 |
| style R² | 0.81 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.15** | 0.80 | 0.00 | 0.82 |
| unsmoothed (h0) | 0.41 | 0.15 | 0.80 | 0.00 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | 0.20 | -0.02 | -0.03 | 0.01 | 0.87 | -0.03 | 0.35 | 0.16 | -0.27 | -0.32 | -0.29 | -0.16 | 0.32 | 0.81 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.41 | 0.13% | 1.26% | 10.0% |
| 2 | 0.18 | 0.40 | 0.70% | 0.62% | 5.0% |
| 5 | 0.21 | 0.39 | 0.83% | 0.46% | 3.7% |
| 10 | 0.22 | 0.38 | 0.85% | 0.38% | 3.1% |
| 20 | 0.22 | 0.37 | 0.84% | 0.33% | 2.6% |
| 40 | 0.22 | 0.36 | 0.81% | 0.30% | 2.4% |
| 60 | 0.21 | 0.36 | 0.80% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.50 | 0.51 | 0.49 | 0.49 | 0.49 | 0.49 | 0.49 | 0.49 | 0.48 | 0.49 | 0.49 | 0.48 | 0.47 | 0.47 | 0.48 | 0.46 | 0.47 | 0.46 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 0.41 | -0.01 | 0.41 | -0.01 | 0.43 | 0.25 |
| 2013 | 0.41 | 0.85 | 0.25 | 0.85 | 0.25 | 0.68 | 0.44 |
| 2014 | 0.38 | 0.50 | -0.05 | 0.50 | -0.05 | 0.18 | -0.06 |
| 2015 | 1.30 | 1.47 | 1.09 | 1.47 | 1.09 | 1.46 | 1.30 |
| 2016 | -0.06 | -0.89 | -1.30 | -0.89 | -1.30 | -0.91 | -1.09 |
| 2017 | 0.73 | 1.23 | 0.76 | 1.23 | 0.76 | 1.17 | 0.98 |
| 2018 | 0.65 | 0.54 | 0.15 | 0.54 | 0.15 | 0.41 | 0.24 |
| 2019 | 0.04 | -0.49 | -0.86 | -0.49 | -0.86 | -0.56 | -0.72 |
| 2020 | 0.69 | -0.04 | -0.28 | -0.04 | -0.28 | 0.12 | 0.00 |
| 2021 | 0.68 | 1.20 | 0.83 | 1.20 | 0.83 | 1.21 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: -52% of the gross P&L (13% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.55% against 1.64%).
- Against the market: long side 0.91% a year (Sharpe 0.30), short side 0.75% (Sharpe 0.34; positive = its names lagged the market); long share 55%. Raw: long 8.73%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 41% | 0.67% | 0.42 | 0.34 |
| high | 59% | 0.96% | 0.33 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.088% | 5.4% | 1119 |
| NVDA@2004-01-02 | NVDA | 0.073% | 4.5% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.065% | 3.9% | 1251 |
| PENN@2004-01-02 | PENN | 0.055% | 3.3% | 1531 |
| EXXI@2007-08-01 | EXXI | 0.053% | 3.3% | 733 |
| AR@2013-10-10 | AR | 0.053% | 3.3% | 1290 |
| ENPH@2012-03-30 | ENPH | 0.053% | 3.2% | 652 |
| LNG@2004-01-02 | LNG | 0.052% | 3.1% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.052% | 3.1% | 2490 |
| INHX@2004-06-04 |  | 0.051% | 3.1% | 39 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00335 | 140.1% | 0.4694% | 2.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00354 | 97.6% | -0.3457% | -2.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00404 | 70.5% | 0.2853% | 1.7% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00370 | 72.9% | 0.2695% | 1.6% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00386 | 69.2% | 0.2672% | 1.6% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00350 | 63.2% | 0.2212% | 1.4% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00288 | 76.2% | -0.2192% | -1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00109 | 199.7% | 0.2184% | 1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00064 | 295.4% | -0.1905% | -1.2% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00343 | 53.2% | -0.1823% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.56 | 0.89 |

## Trials

Trials in this window, every evaluation counted: **3,124**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
