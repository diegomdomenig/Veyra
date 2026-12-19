# r2_an78_sr_defended_drop__w1s_h5

As w1s, DECAY over 5 sessions.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.69 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.26 / -0.74 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.15 / -0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 22% / -24% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -1.12 |
| IC t-stat (Newey-West, 10 lags) | -2.13 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0118 / -2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -0.84% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | -0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.69 | -0.34 |
| residual Sharpe after momentum and reversal | -0.26 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | 0.01 |
| rank IC x 100 | -0.16 | -0.09 |
| IC t-stat | -2.13 | -1.09 |
| P&L t-stat, gross, unsmoothed | -2.19 | -1.04 |
| Sharpe, gross, best-net half-life | -0.13 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.13 | **-0.26** | 0.21 | -0.02 | 0.13 |
| unsmoothed (h0) | -0.69 | -0.74 | 0.10 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | 0.17 | 0.03 | -0.00 | 0.02 | 0.34 | 0.03 | 0.16 | 0.04 | -0.18 | -0.19 | -0.19 | -0.22 | 0.14 | 0.16 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.24 | -0.69 | -7.88% | 3.43% | 27.2% |
| 2 | -1.05 | -0.66 | -5.83% | 2.08% | 16.5% |
| 5 | -1.00 | -0.65 | -4.96% | 1.60% | 12.7% |
| 10 | -0.64 | -0.33 | -3.19% | 1.37% | 10.9% |
| 20 | -0.61 | -0.35 | -2.61% | 0.89% | 7.0% |
| 40 | -0.44 | -0.19 | -1.17% | 0.41% | 3.3% |
| 60 | -0.38 | -0.13 | -0.96% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.01 | -0.10 | -0.11 | -0.04 | -0.05 | 0.03 | 0.15 | 0.06 | 0.05 | 0.01 | 0.01 | 0.01 | 0.12 | -0.04 | 0.03 | 0.04 | -0.07 | -0.09 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | -1.39 | -1.65 | -1.22 | -2.20 | -1.39 | -1.65 |
| 2013 | 0.01 | 0.44 | 0.12 | 0.02 | -1.02 | 0.44 | 0.12 |
| 2014 | -0.09 | 2.16 | 1.88 | -1.00 | -1.75 | 2.16 | 1.88 |
| 2015 | -0.47 | 0.35 | 0.09 | -1.53 | -2.10 | 0.35 | 0.09 |
| 2016 | 0.13 | 0.30 | 0.08 | 0.54 | 0.02 | 0.30 | 0.08 |
| 2017 | -0.58 | -0.86 | -1.11 | -1.52 | -1.96 | -0.86 | -1.11 |
| 2018 | -0.22 | -0.13 | -0.36 | -1.68 | -2.22 | -0.13 | -0.36 |
| 2019 | -0.37 | -1.46 | -1.71 | -0.86 | -1.37 | -1.46 | -1.71 |
| 2020 | -0.23 | -0.27 | -0.48 | -0.72 | -1.19 | -0.27 | -0.48 |
| 2021 | 0.46 | -0.12 | -0.37 | -0.19 | -0.48 | -0.12 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.13

- Top 1% of name-days: 82% of the gross P&L (22% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.36% against -0.33%).
- Against the market: long side 0.50% a year (Sharpe 0.22), short side -0.84% (Sharpe -0.43; positive = its names lagged the market); long share -146%. Raw: long 8.37%, short -8.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | -0.39% | -0.30 | 0.24 |
| mid | 37% | -0.12% | -0.07 | 0.33 |
| high | -53% | 0.18% | 0.11 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PINS@2019-04-18 | PINS | -0.223% | 67.0% | 415 |
| PTCT@2013-06-20 | PTCT | -0.215% | 64.6% | 1475 |
| TWLO@2016-06-23 | TWLO | 0.176% | -52.8% | 1041 |
| BIGC@2020-08-05 | BIGC | -0.163% | 49.2% | 101 |
| ENDP@2004-01-02 | ENDP | -0.155% | 46.7% | 1865 |
| ROKU@2017-09-28 | ROKU | 0.152% | -45.8% | 790 |
| HRIw@2016-06-20 | HRI | 0.151% | -45.4% | 931 |
| NLNK@2011-11-11 | NLNK | 0.126% | -38.0% | 1048 |
| ETSY@2015-04-16 | ETSY | 0.121% | -36.5% | 1298 |
| RLYP@2013-11-15 |  | 0.109% | -32.8% | 237 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-05 | BIGC@2020-08-05 | BIGC | 0.03098 | 28.3% | 0.8757% | -26.4% |  |
| 2020-07-31 | PINS@2019-04-18 | PINS | -0.02421 | 36.1% | -0.8744% | 26.3% |  |
| 2017-11-10 | CZN@2004-01-02 | FTR | 0.05106 | -14.9% | -0.7633% | 23.0% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.01209 | -55.7% | -0.6735% | 20.3% |  |
| 2014-03-07 | NLNK@2011-11-11 | NLNK | -0.03987 | -16.2% | 0.6460% | -19.4% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.01480 | 43.2% | -0.6390% | 19.2% |  |
| 2019-08-02 | GLUU@2007-03-22 | GLUU | 0.01750 | -36.5% | -0.6385% | 19.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00941 | 67.6% | 0.6361% | -19.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00698 | 88.3% | -0.6170% | 18.6% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.01028 | 52.5% | 0.5398% | -16.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.69

- Top 1% of name-days: 67% of the gross P&L (13% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe -0.69 (return a year -3.89% against -4.38%).
- Against the market: long side -2.50% a year (Sharpe -0.45), short side -1.89% (Sharpe -0.45; positive = its names lagged the market); long share 57%. Raw: long -0.65%, short -3.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | -0.37% | -0.13 | 0.06 |
| mid | 77% | -3.37% | -0.71 | 0.09 |
| high | 15% | -0.65% | -0.18 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCXI@2012-02-08 | CCXI | -0.780% | 17.8% | 7 |
| OAS@2010-06-17 | OAS | -0.609% | 13.9% | 21 |
| LXU@2004-01-02 | LXU | 0.430% | -9.8% | 5 |
| I@2013-04-18 | I | -0.366% | 8.3% | 3 |
| TSRO@2012-06-28 | TSRO | -0.347% | 7.9% | 15 |
| PFPT@2012-04-20 | PFPT | -0.344% | 7.8% | 25 |
| SNTA@2007-02-06 | MDGL | -0.280% | 6.4% | 8 |
| LOCK@2012-10-03 | LOCK | -0.276% | 6.3% | 5 |
| LNKD@2011-05-19 | LNKD | -0.276% | 6.3% | 24 |
| PCG@2004-01-02 | PCG | 0.220% | -5.0% | 10 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.13675 | -61.9% | -8.4717% | 19.3% |  |
| 2016-05-12 | LXU@2004-01-02 | LXU | 0.12132 | 34.3% | 4.1664% | -9.5% |  |
| 2019-11-18 | I@2013-04-18 | I | 0.09441 | -40.1% | -3.7875% | 8.6% |  |
| 2018-11-16 | TSRO@2012-06-28 | TSRO | -0.10007 | 31.5% | -3.1501% | 7.2% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.06360 | 48.9% | 3.1092% | -7.1% |  |
| 2014-12-08 | OAS@2010-06-17 | OAS | 0.19939 | -15.5% | -3.0945% | 7.1% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.06626 | -43.6% | -2.8911% | 6.6% |  |
| 2015-07-23 | LOCK@2012-10-03 | LOCK | 0.19452 | -9.8% | -1.9015% | 4.3% |  |
| 2020-08-07 | EVER@2018-06-28 | EVER | 0.25571 | 6.7% | 1.7213% | -3.9% |  |
| 2016-03-07 | HABT@2014-11-20 | HABT | -0.16339 | 9.6% | -1.5687% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.32 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **94,187**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
