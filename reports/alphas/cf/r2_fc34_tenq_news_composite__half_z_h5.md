# r2_fc34_tenq_news_composite__half_z_h5

__half_h5 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.75 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.75 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -18% / 14% / 37% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.65 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 1.24% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 38% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.82 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.29 | -0.10 |
| residual Sharpe after momentum and reversal | 0.75 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.77 |
| rank IC x 100 | 0.26 | 0.17 |
| IC t-stat | 1.53 | 0.92 |
| P&L t-stat, gross, unsmoothed | 0.40 | -0.13 |
| Sharpe, gross, best-net half-life | 0.78 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.78 | **0.75** | 0.18 | 0.03 | 0.21 |
| unsmoothed (h0) | 0.29 | 0.27 | 0.04 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.24 | 0.04 | -0.08 | -0.02 | -0.14 | 0.45 | -0.02 | -0.10 | 0.17 | 0.11 | 0.27 | 0.12 | 0.22 | 0.13 | 0.32 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | 0.29 | -3.49% | 4.20% | 33.3% |
| 2 | -1.20 | -0.27 | -3.45% | 2.55% | 20.2% |
| 5 | -1.11 | -0.29 | -2.73% | 1.85% | 14.7% |
| 10 | -1.13 | -0.38 | -2.75% | 1.63% | 13.0% |
| 20 | 0.10 | 0.42 | 0.24% | 0.54% | 4.3% |
| 40 | -0.10 | 0.16 | -0.28% | 0.45% | 3.6% |
| 60 | 0.44 | 0.78 | 0.88% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.36 | 0.20 | 0.24 | 0.16 | 0.07 | 0.12 | 0.31 | -0.00 | -0.04 | 0.09 | 0.22 | 0.14 | 0.14 | 0.18 | 0.25 | 0.12 | 0.06 | -0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.38 | 0.79 | 0.46 | -0.21 | -1.72 | 0.79 | 0.46 |
| 2023 | 0.15 | 0.78 | 0.42 | 0.75 | -0.78 | 0.78 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.78

- Top 1% of name-days: -18% of the gross P&L (14% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.45% against 1.56%).
- Against the market: long side 0.33% a year (Sharpe 0.26), short side 1.24% (Sharpe 0.88; positive = its names lagged the market); long share 21%. Raw: long 1.20%, short 0.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.07% | 0.06 | 0.34 |
| mid | 49% | 0.77% | 0.81 | 0.32 |
| high | 46% | 0.72% | 0.68 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RNA@2020-06-12 | RNA | 0.400% | 25.7% | 210 |
| SIVB@2004-01-02 |  | 0.193% | 12.4% | 314 |
| RETA@2016-05-26 |  | -0.183% | -11.8% | 439 |
| CENX@2004-01-02 | CENX | 0.165% | 10.6% | 462 |
| IMGN@2004-01-02 | IMGN | -0.159% | -10.2% | 206 |
| CHRS@2014-11-06 | CHRS | 0.157% | 10.1% | 375 |
| AVYA@2018-01-17 | AVYA | 0.146% | 9.4% | 104 |
| NVAX@2004-01-02 | NVAX | -0.146% | -9.4% | 501 |
| GRPN@2011-11-04 | GRPN | 0.139% | 8.9% | 347 |
| TMCI@2021-04-23 | TMCI | -0.136% | -8.7% | 33 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00242 | 135.8% | -0.3289% | -10.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00099 | 198.9% | -0.1976% | -6.4% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00269 | -70.5% | 0.1898% | 6.1% |  |
| 2023-03-30 | RNA@2020-06-12 | RNA | -0.01112 | -16.8% | 0.1872% | 6.1% |  |
| 2023-03-06 | RNA@2020-06-12 | RNA | -0.01664 | -9.4% | 0.1559% | 5.0% |  |
| 2023-04-27 | RNA@2020-06-12 | RNA | -0.00949 | -16.1% | 0.1526% | 4.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00133 | 109.2% | 0.1451% | 4.7% |  |
| 2022-05-09 | LXU@2004-01-02 | LXU | 0.01436 | -9.3% | -0.1340% | -4.3% |  |
| 2022-12-21 | HAQ.U@2005-07-29 | ALT | -0.00546 | 23.4% | -0.1281% | -4.1% |  |
| 2022-04-08 | BCRX@2004-01-02 | BCRX | 0.00334 | -37.8% | -0.1263% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: -287% of the gross P&L (20% of the absolute contributions); top 10 names: -219%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.25% against 0.80%).
- Against the market: long side 0.74% a year (Sharpe 0.30), short side 0.06% (Sharpe 0.02; positive = its names lagged the market); long share 92%. Raw: long 1.56%, short -0.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 304% | 2.45% | 1.24 | 0.11 |
| mid | -34% | -0.27% | -0.16 | 0.12 |
| high | -170% | -1.37% | -0.78 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.668% | 83.0% | 18 |
| COUP@2016-10-06 | COUP | -0.629% | -78.2% | 7 |
| IMGN@2004-01-02 | IMGN | -0.618% | -76.8% | 20 |
| VRNT@2004-01-02 | VRNT | -0.421% | -52.3% | 20 |
| A@2004-01-02 | A | -0.409% | -50.8% | 24 |
| PD@2019-04-11 | PD | 0.408% | 50.8% | 24 |
| DOCU@2018-04-27 | DOCU | -0.373% | -46.4% | 12 |
| SMTC@2004-01-02 | SMTC | -0.371% | -46.1% | 14 |
| DDS@2004-01-02 | DDS | -0.320% | -39.8% | 9 |
| CRMT@2004-01-02 | CRMT | 0.305% | 38.0% | 6 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00896 | 135.8% | -1.2166% | -76.1% |  |
| 2022-09-13 | GIII@2004-01-02 | GIII | -0.07081 | -10.2% | 0.7229% | 45.2% |  |
| 2023-12-13 | ZUO@2018-04-12 | ZUO | -0.08538 | 7.0% | -0.5982% | -37.4% |  |
| 2022-12-12 | DOCU@2018-04-27 | DOCU | -0.05776 | 10.0% | -0.5769% | -36.1% |  |
| 2022-09-13 | DOCU@2018-04-27 | DOCU | -0.07337 | -7.2% | 0.5285% | 33.1% |  |
| 2022-06-09 | COUP@2016-10-06 | COUP | 0.05815 | -8.6% | -0.5020% | -31.4% |  |
| 2022-09-13 | GCO@2004-01-02 | GCO | -0.08353 | -5.6% | 0.4645% | 29.1% |  |
| 2023-11-17 | EBIX@2004-01-02 | EBIX | -0.04021 | 11.5% | -0.4612% | -28.9% |  |
| 2022-06-02 | EGHT@2004-01-02 | EGHT | 0.07007 | 6.4% | 0.4458% | 27.9% |  |
| 2022-06-10 | COUP@2016-10-06 | COUP | 0.05675 | -7.6% | -0.4339% | -27.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.19 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **6,322**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
