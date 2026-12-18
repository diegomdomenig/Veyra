# r2_xs51_insider_vs_short__ctr_bear_flow_z_small

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored; w = 1, k = 2, H = 40; flow inputs throughout; traded in the less liquid half of the universe only (63-session dollar volume through t-1).

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 106% / 26% / 8% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.84 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 6.0% |
| cost-model cost a year | 3.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.99% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.88 |
| residual Sharpe after momentum and reversal | 1.07 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.89 |
| rank IC x 100 | 0.24 | -0.08 |
| IC t-stat | 2.24 | -0.64 |
| P&L t-stat, gross, unsmoothed | 2.84 | 2.86 |
| Sharpe, gross, best-net half-life | 0.73 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.37 |
| best-net half-life | 10 | 10 |
| style R² | 0.11 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **1.07** | -0.14 | -0.05 | 0.07 |
| unsmoothed (h0) | 0.87 | 1.07 | -0.14 | -0.05 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.07 | -0.01 | 0.02 | -0.04 | 0.03 | -0.29 | 0.04 | -0.09 | -0.09 | 0.11 | 0.11 | -0.02 | 0.08 | -0.05 | 0.11 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.87 | -0.20% | 2.18% | 17.3% |
| 2 | 0.11 | 0.73 | 0.27% | 1.29% | 10.2% |
| 5 | 0.23 | 0.74 | 0.56% | 0.97% | 7.7% |
| 10 | 0.30 | 0.73 | 0.68% | 0.75% | 6.0% |
| 20 | 0.29 | 0.66 | 0.64% | 0.58% | 4.6% |
| 40 | 0.18 | 0.50 | 0.40% | 0.45% | 3.6% |
| 60 | 0.10 | 0.40 | 0.21% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.21 | 0.21 | 0.23 | 0.23 | 0.20 | 0.20 | 0.24 | 0.24 | 0.24 | 0.29 | 0.26 | 0.34 | 0.28 | 0.30 | 0.31 | 0.33 | 0.35 | 0.37 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.19 | 0.11 | 1.19 | 0.11 | 0.81 | 0.37 |
| 2013 | 0.71 | 0.17 | -1.20 | 0.17 | -1.20 | 0.26 | -0.27 |
| 2014 | -0.05 | 1.13 | -0.02 | 1.13 | -0.02 | -0.59 | -1.10 |
| 2015 | 0.81 | -0.51 | -1.35 | -0.51 | -1.35 | -0.04 | -0.43 |
| 2016 | 0.44 | 0.85 | -0.04 | 0.85 | -0.04 | 1.53 | 1.10 |
| 2017 | -0.22 | 0.88 | -0.12 | 0.88 | -0.12 | 1.14 | 0.72 |
| 2018 | 0.41 | 0.31 | -0.72 | 0.31 | -0.72 | -0.33 | -0.82 |
| 2019 | 0.39 | 3.73 | 2.85 | 3.73 | 2.85 | 3.11 | 2.69 |
| 2020 | -0.30 | 0.99 | 0.29 | 0.99 | 0.29 | 1.07 | 0.71 |
| 2021 | -0.01 | 0.08 | -0.85 | 0.08 | -0.85 | -0.15 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 106% of the gross P&L (26% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.33% against 2.23%).
- Against the market: long side 0.88% a year (Sharpe 0.32), short side 1.36% (Sharpe 0.47; positive = its names lagged the market); long share 39%. Raw: long 8.75%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.70% | 0.75 | 0.65 |
| mid | 24% | 0.53% | 0.31 | 0.35 |
| high | 0% | 0.00% | 0.29 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.185% | 8.3% | 1301 |
| FMI@2013-09-25 | FMI | -0.170% | -7.6% | 832 |
| REXX@2007-07-25 | REXX | -0.156% | -7.0% | 838 |
| AAOI@2013-09-26 | AAOI | 0.126% | 5.6% | 1121 |
| LPSN@2004-01-02 | LPSN | -0.117% | -5.2% | 2211 |
| KOD@2018-10-04 | KOD | 0.110% | 4.9% | 394 |
| ASPS@2009-08-10 | ASPS | 0.109% | 4.9% | 1886 |
| AIR@2004-01-02 | AIR | 0.092% | 4.1% | 2517 |
| ININ@2004-01-02 |  | 0.089% | 4.0% | 1259 |
| ABFS@2004-01-02 | ARCB | -0.088% | -3.9% | 2515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.01337 | 58.7% | -0.7840% | -3.5% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.01212 | -48.4% | 0.5870% | 2.6% |  |
| 2012-08-27 | KNXA@2005-06-24 | KNXA | -0.01087 | 41.4% | -0.4496% | -2.0% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.01241 | -36.0% | -0.4467% | -2.0% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.00931 | 46.6% | 0.4333% | 1.9% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00703 | -61.3% | 0.4308% | 1.9% |  |
| 2019-10-25 | ANIK@2004-01-02 | ANIK | -0.01217 | 35.2% | -0.4279% | -1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00290 | 146.0% | -0.4232% | -1.9% |  |
| 2015-10-30 | YELL@2004-01-02 | YRCW | -0.01311 | 31.8% | -0.4173% | -1.9% |  |
| 2019-07-23 | ITCI@2014-01-31 | ITCI | 0.01274 | -31.6% | -0.4031% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.18 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **67,419**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
