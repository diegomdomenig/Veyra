# r2_fc3_fund_breadth__decay

The main score decayed linearly to 0 over 60 sessions from t_Q (fresh filings weigh most).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -120% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0078 |
| IC information ratio, annualised | 2.28 |
| IC t-stat (Newey-West, 10 lags) | 6.70 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0082 / 6.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.47 |
| residual Sharpe after momentum and reversal | 0.45 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.54 |
| rank IC x 100 | 0.78 | 0.86 |
| IC t-stat | 6.70 | 6.50 |
| P&L t-stat, gross, unsmoothed | 1.85 | 1.45 |
| Sharpe, gross, best-net half-life | 0.38 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.45** | 0.36 | 0.01 | 0.57 |
| unsmoothed (h0) | 0.59 | 0.45 | 0.36 | 0.01 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.18 | 0.06 | 0.05 | -0.02 | -0.04 | 0.65 | -0.05 | 0.33 | 0.17 | -0.32 | -0.30 | -0.15 | -0.18 | 0.49 | 0.61 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.59 | -0.05% | 1.08% | 8.6% |
| 2 | 0.02 | 0.50 | 0.04% | 0.79% | 6.3% |
| 5 | -0.01 | 0.40 | -0.02% | 0.63% | 5.0% |
| 10 | 0.05 | 0.37 | 0.11% | 0.46% | 3.6% |
| 20 | 0.08 | 0.36 | 0.18% | 0.38% | 3.1% |
| 40 | 0.12 | 0.37 | 0.27% | 0.34% | 2.7% |
| 60 | 0.13 | 0.38 | 0.32% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.78 | 0.72 | 0.70 | 0.71 | 0.71 | 0.68 | 0.68 | 0.68 | 0.68 | 0.65 | 0.66 | 0.62 | 0.63 | 0.62 | 0.61 | 0.60 | 0.63 | 0.62 | 0.59 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.89 | 1.57 | 0.78 | 1.57 | 0.78 | 0.73 | 0.40 |
| 2013 | 0.52 | -0.00 | -1.10 | -0.00 | -1.10 | -0.12 | -0.51 |
| 2014 | 0.72 | 1.66 | 0.55 | 1.66 | 0.55 | 1.38 | 0.95 |
| 2015 | 1.54 | 1.50 | 0.88 | 1.50 | 0.88 | 1.29 | 1.04 |
| 2016 | 0.29 | -1.12 | -1.73 | -1.12 | -1.73 | -1.27 | -1.49 |
| 2017 | 1.73 | 3.17 | 2.45 | 3.17 | 2.45 | 2.18 | 1.95 |
| 2018 | 0.78 | 1.09 | 0.16 | 1.09 | 0.16 | 0.58 | 0.29 |
| 2019 | -0.10 | -1.22 | -1.94 | -1.22 | -1.94 | -1.32 | -1.61 |
| 2020 | 0.35 | -0.57 | -0.90 | -0.57 | -0.90 | -0.44 | -0.62 |
| 2021 | 1.08 | 1.94 | 1.33 | 1.94 | 1.33 | 1.58 | 1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -120% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.41% against 1.28%).
- Against the market: long side 0.97% a year (Sharpe 0.61), short side 0.29% (Sharpe 0.24; positive = its names lagged the market); long share 77%. Raw: long 8.85%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.62% | 0.67 | 0.32 |
| mid | 38% | 0.48% | 0.47 | 0.33 |
| high | 14% | 0.18% | 0.17 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.069% | -5.4% | 2087 |
| NVAX@2004-01-02 | NVAX | 0.048% | 3.7% | 878 |
| NVCR@2015-10-02 | NVCR | 0.040% | 3.1% | 995 |
| IMGN@2004-01-02 | IMGN | 0.037% | 2.9% | 1197 |
| SM@2004-01-02 | SM | -0.036% | -2.8% | 2092 |
| ZGNX@2010-11-23 | ZGNX | 0.034% | 2.7% | 806 |
| CRUS@2004-01-02 | CRUS | -0.033% | -2.6% | 2229 |
| SGMO@2004-01-02 | SGMO | 0.032% | 2.5% | 1724 |
| SOLR@2008-07-24 |  | 0.031% | 2.4% | 457 |
| SRNE@2013-10-25 | SRNE | 0.031% | 2.4% | 800 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00235 | 134.8% | -0.3165% | -2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00160 | 172.2% | 0.2760% | 2.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00226 | 92.7% | -0.2099% | -1.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00273 | 67.9% | -0.1850% | -1.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00307 | -60.0% | 0.1839% | 1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00152 | 103.9% | -0.1578% | -1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00138 | 112.2% | -0.1551% | -1.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00175 | 88.3% | 0.1547% | 1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00161 | -92.8% | 0.1495% | 1.2% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1464% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.73 | 0.80 |

## Trials

Trials in this window, every evaluation counted: **21,436**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
