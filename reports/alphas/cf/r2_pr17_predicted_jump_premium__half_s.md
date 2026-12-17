# r2_pr17_predicted_jump_premium__half_s

Main score in the less liquid half only (ranks 1,001-2,000).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.91** |
| Sharpe, gross, unsmoothed | -1.91 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.99 / -1.91 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -1.26 / -1.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 16% / 44% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.44 |
| Sharpe, net, traded one session later | -1.17 |
| Sharpe, net of the cost model ($100M) | -2.12 |
| annual return, net of 5 bps | -2.76% |
| daily turnover | 4.4% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.01% / -0.92% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.91 | -1.18 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -1.91 | -1.82 |
| residual Sharpe after momentum and reversal | -0.99 | -1.40 |
| Sharpe, gross, returns clipped at ±30% | -1.26 | -1.54 |
| rank IC x 100 | 0.21 | 0.22 |
| IC t-stat | 0.71 | 0.62 |
| P&L t-stat, gross, unsmoothed | -2.97 | -2.91 |
| Sharpe, gross, best-net half-life | -0.97 | -1.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.36 | -1.60 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.91 | **-0.99** | 0.07 | 0.07 | 0.04 |
| unsmoothed (h0) | -1.91 | -1.91 | -0.02 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.12 | -0.07 | -0.02 | -0.01 | -0.01 | 0.15 | -0.08 | 0.00 | 0.11 | -0.05 | -0.04 | 0.15 | 0.09 | 0.01 | 0.09 | -1.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.42 | -1.91 | -14.30% | 6.09% | 48.3% |
| 2 | -2.85 | -1.91 | -10.78% | 3.32% | 26.3% |
| 5 | -2.55 | -1.81 | -8.00% | 2.08% | 16.5% |
| 10 | -1.93 | -1.30 | -4.97% | 1.37% | 10.9% |
| 20 | -1.44 | -0.91 | -3.16% | 0.91% | 7.2% |
| 40 | -1.42 | -0.98 | -2.91% | 0.64% | 5.1% |
| 60 | -1.36 | -0.97 | -2.76% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.07 | -0.03 | 0.11 | 0.28 | 0.31 | 0.30 | 0.55 | 0.14 | 0.31 | 0.19 | 0.63 | 0.58 | 0.36 | 0.48 | 0.49 | 0.41 | 0.20 | 0.24 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.12 | -0.28 | -0.82 | -1.71 | -3.21 | -0.69 | -1.09 |
| 2023 | 0.29 | -1.52 | -2.03 | -2.10 | -3.62 | -1.26 | -1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.91

- Top 1% of name-days: 18% of the gross P&L (16% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe -1.26 (return a year -2.50% against -2.00%).
- Against the market: long side -1.05% a year (Sharpe -0.42), short side -0.95% (Sharpe -0.46; positive = its names lagged the market); long share 53%. Raw: long -0.23%, short -1.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | -1.12% | -0.59 | 0.61 |
| mid | 43% | -0.86% | -0.71 | 0.38 |
| high | 1% | -0.02% | -0.11 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MAXR@2017-10-10 |  | 0.300% | -15.0% | 355 |
| RAD@2004-01-02 | RAD | -0.282% | 14.1% | 231 |
| SGH@2017-05-24 | SGH | -0.272% | 13.6% | 501 |
| HAQ.U@2005-07-29 | ALT | -0.261% | 13.0% | 229 |
| SNTA@2007-02-06 | MDGL | 0.247% | -12.3% | 501 |
| ICPT@2004-01-02 |  | 0.226% | -11.3% | 482 |
| YEXT@2017-04-13 | YEXT | -0.222% | 11.1% | 206 |
| ATRA@2014-10-16 | ATRA | -0.222% | 11.1% | 145 |
| UNFI@2004-01-02 | UNFI | -0.219% | 10.9% | 501 |
| FGEN@2014-11-14 | FGEN | -0.184% | 9.2% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00591 | 124.8% | 0.7372% | -18.5% |  |
| 2023-09-26 | ICPT@2004-01-02 | ICPT | 0.00788 | 79.2% | 0.6243% | -15.7% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00488 | 95.5% | 0.4655% | -11.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00117 | 268.1% | 0.3144% | -7.9% |  |
| 2023-03-21 | HAQ.U@2005-07-29 | ALT | 0.00547 | -54.7% | -0.2993% | 7.5% |  |
| 2023-09-07 | YEXT@2017-04-13 | YEXT | 0.01059 | -27.9% | -0.2950% | 7.4% |  |
| 2023-10-13 | SGH@2017-05-24 | SGH | 0.00660 | -44.4% | -0.2935% | 7.4% |  |
| 2023-06-30 | CBAY@2014-06-20 | CBAY | 0.00714 | 39.7% | 0.2834% | -7.1% |  |
| 2022-07-13 | ATRA@2014-10-16 | ATRA | 0.00503 | -55.1% | -0.2768% | 6.9% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | -0.00569 | 45.4% | -0.2588% | 6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.91

- Top 1% of name-days: 44% of the gross P&L (30% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe -1.90 (return a year -7.59% against -7.96%).
- Against the market: long side -6.17% a year (Sharpe -1.35), short side -1.88% (Sharpe -0.64; positive = its names lagged the market); long share 77%. Raw: long -5.33%, short -2.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | -5.75% | -1.70 | 0.58 |
| mid | 26% | -2.07% | -0.73 | 0.42 |
| high | 2% | -0.15% | -0.45 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.803% | 10.1% | 501 |
| ATRA@2014-10-16 | ATRA | -0.745% | 9.4% | 145 |
| CUTR@2004-03-31 | CUTR | -0.570% | 7.2% | 461 |
| BTAI@2018-03-08 | BTAI | 0.551% | -6.9% | 419 |
| DOMO@2018-06-29 | DOMO | -0.541% | 6.8% | 501 |
| WOOF@2021-01-14 | WOOF | -0.520% | 6.5% | 255 |
| SGH@2017-05-24 | SGH | -0.446% | 5.6% | 501 |
| ZUMZ@2005-05-06 | ZUMZ | -0.413% | 5.2% | 501 |
| BLI@2004-01-02 | BIG | -0.403% | 5.1% | 444 |
| PETQ@2017-07-21 | PETQ | 0.399% | -5.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-13 | ATRA@2014-10-16 | ATRA | 0.01923 | -55.1% | -1.0590% | 6.7% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.01665 | 57.7% | 0.9598% | -6.1% |  |
| 2023-03-14 | PACW@2008-05-14 | PACW | 0.02380 | 33.8% | 0.8054% | -5.1% |  |
| 2023-12-13 | ACAD@2004-05-27 | ACAD | -0.02073 | 34.5% | -0.7149% | 4.5% |  |
| 2023-03-29 | RSVA@2021-01-05 | ENVX | -0.02977 | 21.4% | -0.6382% | 4.0% |  |
| 2022-09-29 | RAD@2004-01-02 | RAD | 0.02187 | -28.0% | -0.6129% | 3.9% |  |
| 2022-06-30 | SGH@2017-05-24 | SGH | 0.02669 | -19.3% | -0.5146% | 3.3% |  |
| 2023-12-05 | DSW@2005-06-29 | DBI | 0.01517 | -33.3% | -0.5057% | 3.2% |  |
| 2022-12-01 | GIII@2004-01-02 | GIII | 0.01107 | -44.7% | -0.4942% | 3.1% |  |
| 2023-08-25 | DOMO@2018-06-29 | DOMO | 0.01311 | -35.8% | -0.4694% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.15 | 0.79 |

## Trials

Trials in this window, every evaluation counted: **456**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
