# r2_sh26_svr_deretailed_proxy__large

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 10, traded in the more liquid half only (mirror).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -25% / 14% / -39% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 5.8% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.28 |
| residual Sharpe after momentum and reversal | 0.36 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.43 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 1.45 | 1.44 |
| P&L t-stat, gross, unsmoothed | 1.15 | 0.95 |
| Sharpe, gross, best-net half-life | 0.48 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.36** | 0.06 | 0.03 | 0.05 |
| unsmoothed (h0) | 0.36 | 0.36 | 0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.21 | -0.03 | -0.01 | 0.03 | -0.06 | 0.17 | -0.11 | 0.06 | 0.10 | -0.11 | -0.05 | -0.10 | -0.05 | 0.07 | 0.11 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.31 | 0.36 | -2.80% | 2.99% | 23.7% |
| 2 | -1.49 | 0.20 | -1.86% | 1.86% | 14.8% |
| 5 | -1.09 | 0.22 | -1.41% | 1.43% | 11.4% |
| 10 | -0.80 | 0.25 | -1.07% | 1.16% | 9.2% |
| 20 | -0.58 | 0.29 | -0.80% | 0.95% | 7.5% |
| 40 | -0.35 | 0.38 | -0.50% | 0.79% | 6.3% |
| 60 | -0.19 | 0.48 | -0.28% | 0.72% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.05 | 0.02 | 0.02 | 0.02 | 0.03 | 0.05 | 0.06 | 0.04 | 0.04 | 0.03 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 | 0.02 | 0.02 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.13 | 0.27 | 0.06 | -3.01 | 1.13 | 0.27 |
| 2013 | 0.50 | 2.34 | 1.33 | 4.21 | 0.52 | 2.34 | 1.33 |
| 2014 | 0.34 | 1.27 | 0.50 | 1.64 | -1.45 | 1.27 | 0.50 |
| 2015 | 0.17 | 0.21 | -0.58 | 0.91 | -2.22 | 0.21 | -0.58 |
| 2016 | -0.03 | -0.37 | -1.08 | -0.28 | -3.00 | -0.37 | -1.08 |
| 2017 | 0.02 | 1.30 | 0.49 | 0.31 | -2.50 | 1.30 | 0.49 |
| 2018 | -0.19 | -0.72 | -1.50 | -0.53 | -3.15 | -0.72 | -1.50 |
| 2019 | -0.13 | 0.45 | -0.23 | -1.64 | -4.17 | 0.45 | -0.23 |
| 2020 | 0.18 | 0.08 | -0.34 | 1.46 | -0.42 | 0.08 | -0.34 |
| 2021 | -0.26 | 0.26 | -0.31 | -1.67 | -3.91 | 0.26 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: -25% of the gross P&L (14% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 0.84% against 0.69%).
- Against the market: long side 0.52% a year (Sharpe 0.33), short side 0.18% (Sharpe 0.11; positive = its names lagged the market); long share 75%. Raw: long 8.37%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.03% | 0.26 | 0.01 |
| mid | 6% | 0.04% | 0.04 | 0.36 |
| high | 90% | 0.62% | 0.50 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.080% | -11.5% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.061% | 8.8% | 854 |
| SAVE@2011-05-26 | SAVE | -0.051% | -7.4% | 2121 |
| IRBT@2005-11-09 | IRBT | -0.048% | -7.0% | 2130 |
| APA@2004-01-02 | APA | -0.047% | -6.8% | 2496 |
| SLCA@2012-02-01 | SLCA | 0.045% | 6.4% | 1701 |
| TPX@2004-01-02 | TPX | -0.041% | -5.9% | 2517 |
| WFR@2004-01-02 | SUNE | -0.039% | -5.6% | 632 |
| FD@2004-01-02 | M | -0.037% | -5.3% | 2496 |
| ENPH@2012-03-30 | ENPH | -0.035% | -5.1% | 653 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00210 | 295.4% | -0.6196% | -8.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00151 | 145.0% | -0.2184% | -3.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00288 | 74.6% | -0.2145% | -3.1% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00353 | 57.2% | -0.2020% | -2.9% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | -0.00389 | 49.0% | -0.1907% | -2.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00146 | 103.9% | 0.1518% | 2.2% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | -0.00331 | 42.4% | -0.1405% | -2.0% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00295 | 47.1% | -0.1389% | -2.0% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00188 | 72.9% | 0.1372% | 2.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00137 | 99.8% | 0.1363% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -43% of the gross P&L (11% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.56% against 0.44%).
- Against the market: long side 0.51% a year (Sharpe 0.30), short side -0.08% (Sharpe -0.05; positive = its names lagged the market); long share 119%. Raw: long 8.39%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.34 | 0.00 |
| mid | 27% | 0.12% | 0.14 | 0.33 |
| high | 73% | 0.32% | 0.32 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HP@2004-01-02 | HP | 0.056% | 12.6% | 2226 |
| ICPT@2012-10-11 | ICPT | 0.052% | 11.9% | 1688 |
| IPOA@2017-09-29 | SPCE | -0.051% | -11.6% | 506 |
| NVAX@2004-01-02 | NVAX | 0.049% | 11.1% | 847 |
| GME@2004-01-02 | GME | 0.049% | 11.1% | 2179 |
| ATI@2004-01-02 | ATI | -0.043% | -9.7% | 2012 |
| FOSL@2004-01-02 | FOSL | 0.041% | 9.4% | 1612 |
| AVII@2004-01-02 | SRPT | -0.041% | -9.3% | 2194 |
| MUR@2004-01-02 | MUR | 0.041% | 9.2% | 2517 |
| COTY@2013-06-13 | COTY | -0.040% | -9.0% | 1467 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00202 | 112.2% | -0.2266% | -5.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00225 | -86.4% | 0.1939% | 4.4% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00064 | 295.4% | -0.1886% | -4.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00135 | 134.8% | 0.1820% | 4.1% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00220 | 81.6% | -0.1791% | -4.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00213 | 74.6% | -0.1588% | -3.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00150 | 99.8% | -0.1500% | -3.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00206 | 70.5% | -0.1455% | -3.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00151 | 87.0% | 0.1315% | 3.0% |  |
| 2012-07-23 | NXY@2004-01-02 | NXY | -0.00244 | 51.8% | -0.1266% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.61 | 0.08 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **64,444**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
