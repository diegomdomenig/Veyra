# r2_fc63_asset_growth_by_funding__flow

The main with debt flows (debt issued - repaid, TTM) in place of SD4(debt) where either is tagged; growers only (SD4(AX) / AX[4] > 0.05); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.09** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.02 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.05 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 814% / 12% / -55% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 3.73 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 3.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / -0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.09 | -0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.09 | -0.13 |
| residual Sharpe after momentum and reversal | 0.02 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | -0.01 |
| rank IC x 100 | 0.29 | 0.33 |
| IC t-stat | 3.73 | 3.35 |
| P&L t-stat, gross, unsmoothed | -0.26 | -0.38 |
| Sharpe, gross, best-net half-life | -0.17 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.33 |
| best-net half-life | 60 | 0 |
| style R² | 0.37 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.09 | **0.02** | -0.06 | -0.05 | 0.02 |
| unsmoothed (h0) | -0.09 | 0.02 | -0.06 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.16 | -0.39 | 0.08 | 0.04 | -0.25 | -0.20 | 0.13 | -0.19 | 0.16 | 0.16 | 0.14 | 0.51 | 0.12 | -0.21 | 0.37 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | -0.09 | -0.95% | 0.48% | 3.8% |
| 2 | -0.43 | -0.15 | -0.99% | 0.41% | 3.2% |
| 5 | -0.45 | -0.18 | -1.04% | 0.38% | 3.0% |
| 10 | -0.48 | -0.22 | -1.10% | 0.36% | 2.8% |
| 20 | -0.50 | -0.24 | -1.12% | 0.33% | 2.6% |
| 40 | -0.46 | -0.21 | -1.02% | 0.31% | 2.4% |
| 60 | -0.41 | -0.17 | -0.92% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.27 | 0.26 | 0.26 | 0.25 | 0.25 | 0.25 | 0.25 | 0.24 | 0.23 | 0.24 | 0.23 | 0.23 | 0.23 | 0.22 | 0.22 | 0.22 | 0.21 | 0.22 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | -0.63 | -1.14 | -0.63 | -1.14 | -1.58 | -1.94 |
| 2013 | -0.03 | -1.03 | -1.46 | -1.03 | -1.46 | -0.70 | -1.02 |
| 2014 | 0.10 | -0.75 | -1.07 | -0.75 | -1.07 | -0.85 | -1.10 |
| 2015 | 0.48 | 1.03 | 0.69 | 1.03 | 0.69 | 1.10 | 0.84 |
| 2016 | 0.43 | 1.19 | 0.85 | 1.19 | 0.85 | 0.79 | 0.53 |
| 2017 | 0.33 | -0.79 | -1.17 | -0.79 | -1.17 | -1.63 | -1.92 |
| 2018 | 0.14 | -0.08 | -0.41 | -0.08 | -0.41 | -0.20 | -0.45 |
| 2019 | -0.02 | -2.00 | -2.38 | -2.00 | -2.38 | -1.70 | -1.97 |
| 2020 | 0.01 | -1.16 | -1.41 | -1.16 | -1.41 | -0.88 | -1.08 |
| 2021 | 1.20 | 2.03 | 1.80 | 2.03 | 1.80 | 2.31 | 2.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.09

- Top 1% of name-days: 814% of the gross P&L (12% of the absolute contributions); top 10 names: -55%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.12% against -0.21%).
- Against the market: long side 0.24% a year (Sharpe 0.12), short side -0.47% (Sharpe -0.17; positive = its names lagged the market); long share -102%. Raw: long 8.12%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -338% | 0.72% | 0.61 | 0.30 |
| mid | 278% | -0.59% | -0.42 | 0.36 |
| high | 160% | -0.34% | -0.34 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.101% | 47.3% | 2238 |
| TTD@2016-09-21 | TTD | 0.081% | -38.2% | 1039 |
| ADPT@2014-06-25 | ADPT | -0.074% | 35.0% | 420 |
| AMD@2004-01-02 | AMD | 0.068% | -32.0% | 1199 |
| REGI@2012-01-19 | REGI | 0.067% | -31.6% | 1318 |
| ALGN@2004-01-02 | ALGN | 0.067% | -31.4% | 2373 |
| ENPH@2012-03-30 | ENPH | 0.065% | -30.6% | 989 |
| EPAM@2012-02-08 | EPAM | 0.065% | -30.4% | 2098 |
| W@2014-10-02 | W | -0.061% | 28.9% | 1505 |
| ACAD@2004-05-27 | ACAD | -0.060% | 28.4% | 1287 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00193 | 281.1% | -0.5434% | 25.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00127 | 295.4% | -0.3758% | 17.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00157 | 171.6% | -0.2694% | 12.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00236 | 91.1% | 0.2149% | -10.1% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00300 | -68.0% | -0.2043% | 9.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00206 | 97.6% | -0.2008% | 9.5% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.00418 | 46.8% | 0.1957% | -9.2% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00339 | -57.4% | -0.1948% | 9.2% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00349 | -55.8% | -0.1943% | 9.2% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00313 | 58.5% | 0.1831% | -8.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.25 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **88,132**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
