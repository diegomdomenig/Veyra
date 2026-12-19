# r2_nw73_stale_news_fade__struct_d

Structural staleness as a dummy: -z[k] on events where at least half the day's articles are structurally stale (variant c).

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.26 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.34 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 37% / -2% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.90% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.63 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.19 | 0.34 |
| residual Sharpe after momentum and reversal | 0.26 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.56 |
| rank IC x 100 | 0.00 | 0.07 |
| IC t-stat | 0.06 | 1.53 |
| P&L t-stat, gross, unsmoothed | 0.60 | 1.12 |
| Sharpe, gross, best-net half-life | 0.37 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.20 |
| best-net half-life | 20 | 10 |
| style R² | 0.11 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.39 | **0.26** | -0.10 | 0.24 | 0.07 |
| unsmoothed (h0) | 0.19 | 0.01 | -0.05 | 0.58 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.14 | -0.02 | -0.08 | 0.05 | 0.07 | -0.17 | -0.21 | -0.05 | -0.14 | 0.12 | 0.14 | 0.10 | 0.11 | -0.03 | 0.11 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | 0.19 | -8.73% | 10.21% | 81.1% |
| 2 | -0.56 | 0.23 | -3.51% | 4.74% | 37.7% |
| 5 | -0.30 | 0.34 | -1.38% | 2.69% | 21.3% |
| 10 | -0.13 | 0.39 | -0.49% | 1.67% | 13.3% |
| 20 | -0.06 | 0.37 | -0.18% | 1.05% | 8.3% |
| 40 | -0.08 | 0.28 | -0.22% | 0.73% | 5.8% |
| 60 | -0.09 | 0.23 | -0.25% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.04 | 0.02 | 0.01 | 0.03 | 0.03 | 0.00 | 0.01 | -0.03 | -0.01 | -0.00 | -0.03 | -0.02 | -0.05 | 0.02 | 0.02 | 0.05 | 0.08 | -0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -0.58 | -1.25 | 0.91 | -0.55 | -0.96 | -1.48 |
| 2013 | -0.10 | 0.06 | -0.81 | 0.12 | -1.99 | 0.42 | -0.28 |
| 2014 | 0.24 | -0.41 | -1.06 | 0.28 | -1.26 | -0.17 | -0.68 |
| 2015 | -0.29 | 0.43 | -0.06 | -0.78 | -1.95 | 0.33 | -0.10 |
| 2016 | 0.12 | 1.29 | 0.75 | 0.85 | -0.14 | 1.75 | 1.28 |
| 2017 | 0.01 | 0.80 | 0.41 | 0.49 | -0.79 | 0.33 | -0.01 |
| 2018 | -0.28 | 0.05 | -0.48 | -1.34 | -2.69 | 0.46 | 0.04 |
| 2019 | -0.12 | 0.50 | -0.05 | -0.96 | -2.10 | 0.30 | -0.12 |
| 2020 | 0.07 | 0.45 | 0.05 | 1.30 | 0.52 | 0.26 | -0.07 |
| 2021 | 0.25 | 0.80 | 0.29 | 0.39 | -0.59 | 0.96 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.39

- Top 1% of name-days: 86% of the gross P&L (37% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.22% against 1.43%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side 1.42% (Sharpe 0.43; positive = its names lagged the market); long share 0%. Raw: long 7.85%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.23% | -0.13 | 0.14 |
| mid | 87% | 1.25% | 0.56 | 0.26 |
| high | 29% | 0.42% | 0.17 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NLNK@2011-11-11 | NLNK | 0.365% | 25.5% | 975 |
| MNK@2013-07-01 | MNK | -0.210% | -14.7% | 1247 |
| AVII@2004-01-02 | SRPT | 0.189% | 13.2% | 2299 |
| TXMD@2013-04-23 | TXMD | 0.184% | 12.8% | 486 |
| TSLA@2010-06-29 | TSLA | -0.162% | -11.3% | 2507 |
| RIMM@2004-01-02 | BB | -0.135% | -9.4% | 2194 |
| LCI@2004-01-02 | LCI | -0.134% | -9.3% | 1069 |
| MRNA@2018-12-07 | MRNA | -0.128% | -8.9% | 496 |
| ZONA@2004-01-02 | RPRX | -0.127% | -8.9% | 484 |
| VUZI@2015-01-28 | VUZI | 0.125% | 8.7% | 209 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-21 | ICPT@2012-10-11 | ICPT | 0.05790 | -24.9% | -1.4411% | -10.1% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | -0.02824 | -39.7% | 1.1204% | 7.8% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | -0.03641 | -30.0% | 1.0917% | 7.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01146 | 87.0% | 0.9973% | 7.0% |  |
| 2018-06-05 | TXMD@2013-04-23 | TXMD | 0.07414 | 13.2% | 0.9809% | 6.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.01087 | -85.4% | -0.9279% | -6.5% | yes |
| 2015-11-11 | EROS@2013-11-13 | EROS | -0.02852 | -31.4% | 0.8963% | 6.3% |  |
| 2017-08-29 | ADMS@2014-04-10 | ADMS | -0.12461 | 7.0% | -0.8668% | -6.1% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01424 | -60.0% | 0.8546% | 6.0% |  |
| 2017-09-22 | ICPT@2012-10-11 | ICPT | 0.05102 | -16.4% | -0.8383% | -5.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 4% of the gross P&L (16% of the absolute contributions); top 10 names: 92%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.76% against 1.71%).
- Against the market: long side 0.62% a year (Sharpe 0.08), short side 1.12% (Sharpe 0.17; positive = its names lagged the market); long share 36%. Raw: long 8.11%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.49% | -0.13 | 0.11 |
| mid | 62% | 1.05% | 0.19 | 0.22 |
| high | 67% | 1.14% | 0.18 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 1.168% | 68.3% | 254 |
| CCXI@2012-02-08 | CCXI | -0.555% | -32.4% | 18 |
| GBT@2015-08-12 | GBT | 0.515% | 30.1% | 66 |
| VVUS@2004-01-02 | VVUS | 0.488% | 28.5% | 80 |
| INSY@2013-05-02 | INSY | -0.481% | -28.1% | 63 |
| AIMT@2015-08-06 | AIMT | 0.443% | 25.9% | 30 |
| NLNK@2011-11-11 | NLNK | 0.417% | 24.4% | 91 |
| WFR@2004-01-02 | SUNE | -0.414% | -24.2% | 99 |
| MRNA@2018-12-07 | MRNA | -0.411% | -24.0% | 212 |
| F@2004-01-02 | F | 0.398% | 23.2% | 550 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.07939 | -61.9% | -4.9183% | -28.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.02777 | 171.6% | 4.7648% | 27.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.06201 | 73.9% | 4.5798% | 26.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.05009 | 77.5% | 3.8838% | 22.7% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.05325 | 63.2% | 3.3672% | 19.7% |  |
| 2020-11-06 | GBT@2015-08-12 | GBT | -0.08554 | -36.7% | 3.1356% | 18.3% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.05105 | -60.0% | 3.0632% | 17.9% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | 0.07096 | 39.2% | 2.7843% | 16.3% |  |
| 2016-06-07 | AVII@2004-01-02 | SRPT | 0.12081 | 22.6% | 2.7247% | 15.9% |  |
| 2019-05-08 | SGMS@2004-01-02 | SGMS | 0.13834 | 19.1% | 2.6392% | 15.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.02 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **83,477**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
