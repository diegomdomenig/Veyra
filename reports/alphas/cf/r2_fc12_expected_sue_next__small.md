# r2_fc12_expected_sue_next__small

The main score in the less liquid half (63-session dollar volume, previous session) only; the catalogue predicts it is stronger there.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.67** |
| Sharpe, gross, unsmoothed | -0.57 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / -0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / -0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -37% / 14% / 45% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0035 / -0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.69% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.96 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.57 | -0.43 |
| residual Sharpe after momentum and reversal | 0.62 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 1.00 |
| rank IC x 100 | -0.01 | 0.08 |
| IC t-stat | -0.07 | 0.79 |
| P&L t-stat, gross, unsmoothed | -0.95 | -0.65 |
| Sharpe, gross, best-net half-life | 0.67 | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.72 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.67 | **0.62** | 0.23 | 0.06 | 0.27 |
| unsmoothed (h0) | -0.57 | -0.62 | 0.26 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | -0.10 | 0.01 | -0.03 | -0.16 | 0.47 | -0.07 | -0.03 | 0.18 | -0.04 | 0.06 | 0.33 | 0.11 | 0.19 | 0.37 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.14 | -0.57 | -9.96% | 4.73% | 37.5% |
| 2 | -1.62 | -1.20 | -10.95% | 2.56% | 20.4% |
| 5 | -1.30 | -0.75 | -4.20% | 1.52% | 12.1% |
| 10 | -0.43 | 0.04 | -1.02% | 0.86% | 6.8% |
| 20 | -0.10 | 0.29 | -0.23% | 0.61% | 4.8% |
| 40 | 0.21 | 0.55 | 0.46% | 0.49% | 3.9% |
| 60 | 0.35 | 0.67 | 0.79% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.12 | -0.14 | -0.03 | 0.06 | -0.04 | -0.26 | -0.17 | -0.20 | -0.24 | -0.14 | 0.05 | 0.06 | 0.08 | 0.14 | 0.09 | 0.13 | 0.11 | 0.09 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.26 | 0.29 | 0.00 | 0.55 | -0.16 | 0.29 | 0.00 |
| 2023 | -0.26 | 1.13 | 0.78 | -1.37 | -1.85 | 1.13 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.67

- Top 1% of name-days: -37% of the gross P&L (14% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.38% against 1.49%).
- Against the market: long side 0.81% a year (Sharpe 0.38), short side 0.69% (Sharpe 0.29; positive = its names lagged the market); long share 54%. Raw: long 1.70%, short -0.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.56% | 0.32 | 0.65 |
| mid | 63% | 0.94% | 0.71 | 0.34 |
| high | -1% | -0.01% | -0.05 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APAT@2004-01-02 | CLFD | -0.304% | -20.4% | 301 |
| RVNC@2014-02-06 | RVNC | 0.256% | 17.1% | 501 |
| CRTX@2019-05-09 | CRTX | -0.198% | -13.3% | 38 |
| ARCT@2017-11-16 | ARCT | 0.194% | 13.0% | 501 |
| ACLS@2004-01-02 | ACLS | 0.193% | 13.0% | 501 |
| CUBI@2013-05-16 | CUBI | -0.181% | -12.1% | 501 |
| HMST@2012-02-10 | HMST | 0.181% | 12.1% | 461 |
| PTGX@2016-08-11 | PTGX | 0.178% | 11.9% | 469 |
| INGN@2014-02-14 | INGN | 0.177% | 11.8% | 461 |
| RDFN@2017-07-28 | RDFN | 0.176% | 11.8% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00241 | 118.4% | -0.2849% | -9.6% |  |
| 2022-11-18 | APAT@2004-01-02 | CLFD | 0.00921 | 26.7% | 0.2462% | 8.3% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00246 | 92.9% | -0.2289% | -7.7% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00249 | 87.8% | -0.2187% | -7.4% |  |
| 2022-02-24 | RCUS@2018-03-15 | RCUS | -0.01094 | 18.6% | -0.2033% | -6.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00074 | 259.7% | 0.1934% | 6.5% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00199 | 97.0% | -0.1930% | -6.5% |  |
| 2023-11-10 | TMCI@2021-04-23 | TMCI | 0.00509 | -37.9% | -0.1930% | -6.5% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00236 | 79.2% | 0.1872% | 6.3% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | 0.00360 | 50.7% | 0.1827% | 6.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.57

- Top 1% of name-days: 109% of the gross P&L (33% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe -0.48 (return a year -3.93% against -5.01%).
- Against the market: long side -9.40% a year (Sharpe -1.13), short side 4.50% (Sharpe 0.57; positive = its names lagged the market); long share 192%. Raw: long -3.40%, short -1.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 177% | -8.89% | -1.05 | 0.62 |
| mid | -77% | 3.88% | 0.88 | 0.27 |
| high | -0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMTC@2004-01-02 | SMTC | -2.059% | 41.1% | 100 |
| CXM@2021-06-23 | CXM | -1.705% | 34.0% | 44 |
| HIBB@2004-01-02 | HIBB | -1.578% | 31.5% | 114 |
| NTNX@2016-09-30 | NTNX | 1.503% | -30.0% | 18 |
| ZUO@2018-04-12 | ZUO | 1.438% | -28.7% | 139 |
| EBIX@2004-01-02 | EBIX | -1.206% | 24.1% | 126 |
| AVAV@2007-01-23 | AVAV | -1.188% | 23.7% | 94 |
| FLWS@2004-01-02 | FLWS | 1.139% | -22.7% | 154 |
| RAD@2004-01-02 | RAD | 1.058% | -21.1% | 31 |
| FN@2010-06-25 | FN | 1.014% | -20.2% | 116 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.06513 | 57.7% | -3.7557% | 37.7% |  |
| 2023-12-07 | CXM@2021-06-23 | CXM | 0.10927 | -33.5% | -3.6574% | 36.7% |  |
| 2022-09-01 | NTNX@2016-09-30 | NTNX | 0.10877 | 29.1% | 3.1687% | -31.8% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | 0.05880 | 50.7% | 2.9802% | -29.9% |  |
| 2022-09-01 | SMTC@2004-01-02 | SMTC | 0.10083 | -27.1% | -2.7374% | 27.5% |  |
| 2023-06-06 | GIII@2004-01-02 | GIII | -0.08577 | 28.0% | -2.4020% | 24.1% |  |
| 2023-08-21 | NSSC@2004-02-24 | NSSC | 0.05056 | -45.0% | -2.2772% | 22.9% |  |
| 2023-06-23 | SWBI@2020-06-01 | SWBI | 0.09667 | 20.2% | 1.9523% | -19.6% |  |
| 2022-12-07 | ZUO@2018-04-12 | ZUO | -0.09149 | -20.1% | 1.8399% | -18.5% |  |
| 2022-08-26 | DOMO@2018-06-29 | DOMO | -0.06455 | -27.8% | 1.7966% | -18.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.10 | nan |

## Trials

Trials in this window, every evaluation counted: **4,558**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
