# r2_pm42_signed_volume_co__large

Main, more liquid half of the universe only (contrast to __small).

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.29 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 15% / 29% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.76 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 4.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.40% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / 0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.18 |
| residual Sharpe after momentum and reversal | 0.29 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.18 |
| rank IC x 100 | 0.40 | 0.40 |
| IC t-stat | 3.76 | 2.93 |
| P&L t-stat, gross, unsmoothed | 1.42 | 0.61 |
| Sharpe, gross, best-net half-life | 0.47 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.84 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.29** | 0.87 | 0.01 | 0.85 |
| unsmoothed (h0) | 0.44 | 0.30 | 0.77 | -0.03 | 0.83 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | 0.19 | 0.02 | -0.05 | -0.01 | 0.87 | -0.03 | 0.43 | 0.14 | -0.38 | -0.38 | -0.31 | -0.30 | 0.34 | 0.84 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.36 | 0.44 | -5.18% | 6.63% | 52.6% |
| 2 | -0.21 | 0.39 | -0.88% | 2.28% | 18.1% |
| 5 | 0.05 | 0.38 | 0.22% | 1.19% | 9.4% |
| 10 | 0.16 | 0.39 | 0.71% | 0.73% | 5.8% |
| 20 | 0.24 | 0.41 | 1.04% | 0.49% | 3.9% |
| 40 | 0.30 | 0.44 | 1.27% | 0.37% | 2.9% |
| 60 | 0.33 | 0.47 | 1.40% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.36 | 0.41 | 0.41 | 0.41 | 0.43 | 0.43 | 0.41 | 0.43 | 0.40 | 0.40 | 0.37 | 0.37 | 0.36 | 0.39 | 0.40 | 0.42 | 0.48 | 0.41 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 0.61 | 0.43 | 0.21 | -2.07 | 0.61 | 0.43 |
| 2013 | 0.26 | 0.48 | 0.24 | 0.17 | -3.10 | 0.48 | 0.24 |
| 2014 | 0.30 | 0.70 | 0.47 | 0.89 | -2.01 | 0.70 | 0.47 |
| 2015 | 1.00 | 1.64 | 1.52 | 1.25 | -0.34 | 1.64 | 1.52 |
| 2016 | -0.17 | -0.83 | -0.98 | -1.06 | -3.36 | -0.83 | -0.98 |
| 2017 | 0.61 | 0.95 | 0.79 | 1.37 | -0.76 | 0.95 | 0.79 |
| 2018 | 0.49 | 0.41 | 0.26 | 0.94 | -1.04 | 0.41 | 0.26 |
| 2019 | 0.17 | -0.41 | -0.55 | -0.27 | -2.20 | -0.41 | -0.55 |
| 2020 | 0.51 | 0.54 | 0.44 | 0.21 | -0.83 | 0.54 | 0.44 |
| 2021 | 0.48 | 0.85 | 0.72 | 1.09 | -0.72 | 0.85 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: -43% of the gross P&L (15% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.89% against 1.98%).
- Against the market: long side 1.39% a year (Sharpe 0.50), short side 0.61% (Sharpe 0.26; positive = its names lagged the market); long share 70%. Raw: long 9.25%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.03% | -0.24 | 0.01 |
| mid | 19% | 0.37% | 0.25 | 0.33 |
| high | 83% | 1.64% | 0.53 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.109% | 5.5% | 907 |
| NVDA@2004-01-02 | NVDA | 0.096% | 4.9% | 2517 |
| AMC@2013-12-18 | AMC | -0.076% | -3.8% | 1007 |
| AVII@2004-01-02 | SRPT | 0.068% | 3.4% | 2101 |
| ENPH@2012-03-30 | ENPH | 0.066% | 3.3% | 653 |
| AMD@2004-01-02 | AMD | 0.064% | 3.2% | 1531 |
| EXXI@2007-08-01 | EXXI | 0.061% | 3.1% | 733 |
| GME@2004-01-02 | GME | 0.061% | 3.1% | 2284 |
| WLT@2004-01-02 | WLT | 0.060% | 3.0% | 670 |
| NIHD@2004-01-02 | NIHD | 0.059% | 3.0% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00244 | 97.6% | -0.2379% | -1.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00237 | 98.0% | 0.2326% | 1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00219 | 95.2% | -0.2089% | -1.1% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00307 | 62.5% | 0.1919% | 1.0% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00249 | 72.9% | 0.1815% | 0.9% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.00288 | 58.5% | -0.1681% | -0.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00255 | 64.9% | 0.1655% | 0.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00221 | 73.9% | 0.1630% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00120 | 134.8% | 0.1621% | 0.8% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00360 | -44.1% | -0.1588% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -41% of the gross P&L (13% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.47% against 1.69%).
- Against the market: long side 1.18% a year (Sharpe 0.43), short side 0.52% (Sharpe 0.23; positive = its names lagged the market); long share 69%. Raw: long 9.04%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 26% | 0.45% | 0.29 | 0.32 |
| high | 74% | 1.25% | 0.45 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.102% | 6.0% | 2249 |
| NVAX@2004-01-02 | NVAX | 0.084% | 5.0% | 906 |
| NVDA@2004-01-02 | NVDA | 0.074% | 4.4% | 2517 |
| LL@2007-11-09 | LL | 0.064% | 3.8% | 1027 |
| CLVS@2011-11-16 | CLVS | 0.060% | 3.5% | 1410 |
| PENN@2004-01-02 | PENN | 0.053% | 3.2% | 1543 |
| TSLA@2010-06-29 | TSLA | 0.052% | 3.1% | 2416 |
| CNK@2007-04-24 | CNK | -0.047% | -2.8% | 1704 |
| EXXI@2007-08-01 | EXXI | 0.047% | 2.8% | 733 |
| LNG@2004-01-02 | LNG | 0.046% | 2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00402 | 95.2% | 0.3833% | 2.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00446 | 77.5% | 0.3461% | 2.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00283 | -86.4% | 0.2446% | 1.4% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00274 | 81.6% | 0.2233% | 1.3% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00316 | 62.1% | -0.1965% | -1.2% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00310 | 62.5% | 0.1937% | 1.1% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.00335 | 55.9% | 0.1875% | 1.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00177 | 103.9% | 0.1839% | 1.1% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | 0.00332 | -54.9% | -0.1821% | -1.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00235 | 74.6% | 0.1751% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.34 | 0.75 |

## Trials

Trials in this window, every evaluation counted: **37,438**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
