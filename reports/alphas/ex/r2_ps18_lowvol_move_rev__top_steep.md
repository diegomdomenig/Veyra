# r2_ps18_lowvol_move_rev__top_steep

Steeper thin-volume weight clip(1 - 2 av, 0, 3), more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.06** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.81 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.07 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 14% / 3% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.86 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 22.8% |
| cost-model cost a year | 4.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 1.58% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.79 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.87 | 0.68 |
| residual Sharpe after momentum and reversal | 0.81 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.79 |
| rank IC x 100 | 0.08 | 0.18 |
| IC t-stat | 0.82 | 1.44 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.09 |
| Sharpe, gross, best-net half-life | 0.84 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.09 |
| best-net half-life | 10 | 10 |
| style R² | 0.53 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.06 | **0.81** | -0.04 | 0.72 | 0.74 |
| unsmoothed (h0) | 0.87 | 0.45 | -0.02 | 0.59 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | 0.06 | -0.10 | 0.07 | 0.24 | -0.29 | -0.59 | -0.12 | -0.25 | 0.17 | 0.25 | 0.17 | 0.18 | -0.06 | 0.53 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.56 | 0.87 | -7.56% | 9.87% | 78.4% |
| 2 | -0.86 | 1.06 | -2.70% | 5.77% | 45.8% |
| 5 | -0.30 | 1.01 | -0.97% | 3.98% | 31.6% |
| 10 | -0.11 | 0.84 | -0.37% | 2.88% | 22.8% |
| 20 | -0.15 | 0.51 | -0.52% | 2.03% | 16.1% |
| 40 | -0.26 | 0.20 | -0.94% | 1.42% | 11.3% |
| 60 | -0.33 | 0.05 | -1.24% | 1.17% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.08 | -0.03 | 0.06 | 0.01 | -0.11 | -0.09 | -0.03 | 0.02 | 0.03 | -0.03 | -0.12 | -0.13 | -0.03 | 0.02 | -0.01 | -0.07 | -0.13 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 1.89 | -1.39 | 2.70 | -3.25 | 1.73 | 0.29 |
| 2013 | 0.41 | 3.31 | -0.67 | 3.00 | -4.50 | 1.96 | 0.29 |
| 2014 | -0.13 | -0.41 | -3.23 | -0.71 | -5.82 | -0.96 | -2.18 |
| 2015 | 0.19 | 0.41 | -1.93 | 0.65 | -3.73 | -0.75 | -1.74 |
| 2016 | -0.10 | 0.56 | -1.97 | 0.39 | -4.12 | 1.53 | 0.24 |
| 2017 | 0.25 | 2.82 | -0.67 | 2.28 | -4.00 | 2.17 | 0.42 |
| 2018 | -0.28 | 0.07 | -2.69 | -0.01 | -4.94 | 0.17 | -1.11 |
| 2019 | -0.36 | 0.39 | -2.10 | -1.01 | -5.46 | 2.55 | 1.21 |
| 2020 | 0.73 | 2.21 | 1.27 | 2.45 | 0.79 | 1.03 | 0.56 |
| 2021 | -0.39 | 0.64 | -0.73 | -0.10 | -2.49 | 0.95 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.06

- Top 1% of name-days: 72% of the gross P&L (14% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 3.29% against 3.32%).
- Against the market: long side 1.66% a year (Sharpe 0.68), short side 1.68% (Sharpe 0.76; positive = its names lagged the market); long share 50%. Raw: long 9.52%, short -6.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.25 | 0.00 |
| mid | 37% | 1.23% | 0.92 | 0.35 |
| high | 63% | 2.09% | 0.94 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NBL@2004-01-02 |  | 0.053% | 1.6% | 2224 |
| AVII@2004-01-02 | SRPT | -0.052% | -1.6% | 2327 |
| MPCw@2011-06-23 | MPC | -0.050% | -1.5% | 2390 |
| WLL@2004-01-02 | WLL | 0.050% | 1.5% | 1968 |
| PTEN@2004-01-02 | PTEN | 0.046% | 1.4% | 2075 |
| VRX@2004-01-02 | BHC | 0.044% | 1.3% | 2517 |
| MUR@2004-01-02 | MUR | 0.043% | 1.3% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.043% | 1.3% | 1663 |
| SCTY@2012-12-13 |  | -0.043% | -1.3% | 755 |
| RH@2012-11-02 | RH | -0.042% | -1.3% | 2054 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00141 | 295.4% | 0.4166% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00141 | 199.7% | -0.2823% | -0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00250 | 97.6% | 0.2436% | 0.7% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00306 | 65.5% | -0.2004% | -0.6% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00265 | 73.1% | 0.1940% | 0.6% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00337 | -48.7% | -0.1643% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00149 | 108.0% | -0.1611% | -0.5% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00312 | 50.1% | 0.1565% | 0.5% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00259 | 59.9% | 0.1554% | 0.5% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | 0.00230 | -64.9% | -0.1492% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 2.56% against 2.56%).
- Against the market: long side 1.21% a year (Sharpe 0.52), short side 1.36% (Sharpe 0.63; positive = its names lagged the market); long share 47%. Raw: long 9.09%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 31% | 0.79% | 0.61 | 0.34 |
| high | 69% | 1.78% | 0.86 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.050% | 1.9% | 1619 |
| CAVM@2007-05-02 |  | 0.049% | 1.9% | 1564 |
| GME@2004-01-02 | GME | -0.049% | -1.9% | 2249 |
| MUR@2004-01-02 | MUR | 0.048% | 1.9% | 2517 |
| PTEN@2004-01-02 | PTEN | 0.046% | 1.8% | 2062 |
| AEOS@2004-01-02 | AEO | 0.044% | 1.7% | 2517 |
| FOSL@2004-01-02 | FOSL | 0.044% | 1.7% | 1572 |
| DB@2004-01-02 | DB | -0.042% | -1.6% | 2435 |
| AVII@2004-01-02 | SRPT | -0.042% | -1.6% | 2224 |
| NUS@2004-01-02 | NUS | -0.041% | -1.6% | 1744 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00218 | 295.4% | 0.6445% | 2.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00133 | 199.7% | -0.2665% | -1.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00201 | 103.9% | -0.2094% | -0.8% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00268 | 67.6% | -0.1810% | -0.7% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00316 | -51.9% | 0.1638% | 0.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00188 | -86.4% | -0.1621% | -0.6% | yes |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00259 | 59.9% | 0.1549% | 0.6% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00291 | -48.0% | -0.1399% | -0.5% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00169 | 81.6% | 0.1379% | 0.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00187 | 73.1% | 0.1364% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.04 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **19,224**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
