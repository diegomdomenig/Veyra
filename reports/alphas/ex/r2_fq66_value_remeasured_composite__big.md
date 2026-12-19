# r2_fq66_value_remeasured_composite__big

The main score in the 1,000 largest names by previous-close market cap only.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.12** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.11 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 11% / 102% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0022 / -0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.36 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -1.26% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / -0.44% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.12 | -0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.12 | -0.06 |
| residual Sharpe after momentum and reversal | 0.16 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | -0.03 |
| rank IC x 100 | -0.14 | -0.03 |
| IC t-stat | -1.09 | -0.21 |
| P&L t-stat, gross, unsmoothed | -0.36 | -0.20 |
| Sharpe, gross, best-net half-life | -0.16 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.21 |
| best-net half-life | 2 | 2 |
| style R² | 0.76 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.12 | **0.16** | -0.60 | 0.04 | 0.47 |
| unsmoothed (h0) | -0.12 | 0.16 | -0.60 | 0.04 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.12 | -0.39 | -0.02 | 0.07 | -0.08 | -0.66 | 0.01 | -0.53 | 0.01 | 0.46 | 0.43 | 0.53 | 0.40 | -0.41 | 0.76 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | -0.12 | -1.45% | 0.74% | 5.9% |
| 2 | -0.32 | -0.16 | -1.26% | 0.40% | 3.2% |
| 5 | -0.34 | -0.19 | -1.33% | 0.32% | 2.5% |
| 10 | -0.35 | -0.22 | -1.39% | 0.28% | 2.2% |
| 20 | -0.37 | -0.24 | -1.42% | 0.26% | 2.1% |
| 40 | -0.38 | -0.24 | -1.41% | 0.25% | 2.0% |
| 60 | -0.37 | -0.24 | -1.38% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.14 | -0.14 | -0.15 | -0.17 | -0.15 | -0.17 | -0.18 | -0.17 | -0.18 | -0.18 | -0.19 | -0.19 | -0.19 | -0.20 | -0.19 | -0.19 | -0.20 | -0.21 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -0.08 | -0.53 | -0.08 | -0.53 | -0.06 | -0.35 |
| 2013 | 0.39 | 0.86 | 0.38 | 0.86 | 0.38 | 0.81 | 0.50 |
| 2014 | 0.37 | 0.09 | -0.33 | 0.09 | -0.33 | 0.06 | -0.21 |
| 2015 | -0.49 | -0.73 | -1.02 | -0.73 | -1.02 | -0.77 | -0.97 |
| 2016 | 0.57 | 2.16 | 1.85 | 2.16 | 1.85 | 2.14 | 1.94 |
| 2017 | -0.24 | -0.85 | -1.21 | -0.85 | -1.21 | -0.96 | -1.19 |
| 2018 | -0.57 | -1.19 | -1.50 | -1.19 | -1.50 | -1.28 | -1.48 |
| 2019 | -0.71 | -0.20 | -0.43 | -0.20 | -0.43 | -0.09 | -0.25 |
| 2020 | -1.20 | -1.50 | -1.66 | -1.50 | -1.66 | -1.61 | -1.71 |
| 2021 | 0.40 | 1.22 | 1.04 | 1.22 | 1.04 | 1.18 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.12

- Top 1% of name-days: -13% of the gross P&L (11% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.43% against -0.46%).
- Against the market: long side -0.14% a year (Sharpe -0.06), short side -0.32% (Sharpe -0.09; positive = its names lagged the market); long share 31%. Raw: long 7.74%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | 0.05% | 0.19 | 0.03 |
| mid | 57% | -0.26% | -0.17 | 0.33 |
| high | 53% | -0.24% | -0.09 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.118% | 25.5% | 2478 |
| DXCM@2005-04-14 | DXCM | -0.079% | 17.0% | 1984 |
| AMZN@2004-01-02 | AMZN | -0.075% | 16.2% | 2517 |
| LOW@2004-01-02 | LOW | 0.069% | -15.0% | 2517 |
| PANW@2012-07-20 | PANW | -0.069% | 14.8% | 2081 |
| TDG@2006-03-15 | TDG | -0.068% | 14.7% | 2517 |
| WST@2004-01-02 | WST | -0.067% | 14.4% | 2349 |
| POOL@2004-01-02 | POOL | -0.066% | 14.3% | 2304 |
| AMD@2004-01-02 | AMD | -0.064% | 13.7% | 1532 |
| TER@2004-01-02 | TER | 0.063% | -13.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00259 | 98.0% | -0.2536% | 5.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00301 | 71.9% | 0.2163% | -4.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00192 | 99.8% | -0.1921% | 4.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00139 | 112.2% | -0.1559% | 3.4% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00233 | 61.9% | -0.1440% | 3.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00155 | -89.9% | 0.1392% | -3.0% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00169 | 81.6% | -0.1379% | 3.0% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00190 | -72.0% | 0.1368% | -3.0% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | 0.00288 | 45.5% | 0.1311% | -2.8% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00188 | -69.6% | 0.1308% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.13 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **78,059**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
