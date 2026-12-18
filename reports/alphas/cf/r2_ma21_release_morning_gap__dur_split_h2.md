# r2_ma21_release_morning_gap__dur_split_h2

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: ``__dur_split`` held 2 sessions (the split predicts over two days).

Family MA, catalogue idea MA21; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.68 / -0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / -0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 148% / 12% / 85% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.88 |
| IC t-stat (Newey-West, 10 lags) | -0.92 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0040 / -0.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 7.2% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / 0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.36 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | -0.50 | -0.17 |
| residual Sharpe after momentum and reversal | 0.68 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.28 |
| rank IC x 100 | -0.35 | -0.10 |
| IC t-stat | -0.92 | -0.26 |
| P&L t-stat, gross, unsmoothed | -0.70 | -0.24 |
| Sharpe, gross, best-net half-life | 0.55 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.68** | -0.14 | -0.13 | 0.09 |
| unsmoothed (h0) | -0.50 | -0.48 | -0.03 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.06 | -0.09 | 0.05 | 0.11 | -0.03 | -0.32 | 0.15 | -0.15 | -0.02 | -0.19 | -0.36 | -0.17 | -0.29 | -0.06 | 0.32 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.10 | -0.50 | -4.87% | 4.01% | 31.8% |
| 2 | -1.05 | 0.35 | -2.63% | 3.30% | 26.2% |
| 5 | -0.51 | 0.36 | -1.33% | 2.05% | 16.3% |
| 10 | -0.63 | -0.01 | -1.70% | 1.43% | 11.3% |
| 20 | -0.42 | 0.15 | -1.14% | 1.30% | 10.3% |
| 40 | -0.15 | 0.31 | -0.43% | 1.04% | 8.2% |
| 60 | 0.14 | 0.55 | 0.39% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.34 | 0.11 | 0.32 | 0.48 | -0.11 | -0.14 | -0.76 | -0.35 | 0.43 | -0.32 | -0.45 | -0.20 | -0.04 | -0.13 | -0.49 | 0.03 | -0.70 | -1.20 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.57 | 0.74 | 0.29 | -0.90 | -3.16 | 0.74 | 0.29 |
| 2023 | -0.11 | 0.31 | -0.07 | 0.12 | -3.26 | 0.31 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: 148% of the gross P&L (12% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.65% against 1.55%).
- Against the market: long side 1.45% a year (Sharpe 1.02), short side 0.08% (Sharpe 0.04; positive = its names lagged the market); long share 95%. Raw: long 2.38%, short -0.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.63% | 0.41 | 0.31 |
| mid | 12% | 0.18% | 0.14 | 0.32 |
| high | 48% | 0.74% | 0.47 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPET@2004-01-02 | TELL | 0.265% | 17.1% | 20 |
| CRK@2004-01-02 | CRK | 0.264% | 17.1% | 501 |
| OPHT@2013-09-25 |  | 0.170% | 11.0% | 372 |
| RES@2004-01-02 | RES | 0.153% | 9.9% | 414 |
| OII@2004-01-02 | OII | 0.123% | 8.0% | 372 |
| IMGN@2004-01-02 | IMGN | 0.117% | 7.6% | 207 |
| IPI@2008-04-22 | IPI | 0.110% | 7.1% | 414 |
| AMPH@2014-06-25 | AMPH | 0.102% | 6.6% | 395 |
| DSW@2005-06-29 | DBI | 0.097% | 6.3% | 477 |
| SNTA@2007-02-06 | MDGL | -0.093% | -6.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-09 | RES@2004-01-02 | RES | -0.02381 | -14.0% | 0.3344% | 10.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00083 | 268.1% | -0.2222% | -7.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00158 | 135.8% | 0.2139% | 7.0% |  |
| 2022-06-09 | AMPH@2014-06-25 | AMPH | -0.01009 | -21.2% | 0.2134% | 6.9% |  |
| 2022-04-21 | MPET@2004-01-02 | TELL | -0.01967 | -9.7% | 0.1913% | 6.2% |  |
| 2022-04-08 | FRAC@2017-01-20 | NEX | 0.02269 | 8.2% | 0.1852% | 6.0% |  |
| 2023-08-10 | CLSK@2020-01-24 | CLSK | -0.01042 | 16.0% | -0.1671% | -5.4% |  |
| 2022-05-09 | LXU@2004-01-02 | LXU | -0.01673 | -9.3% | 0.1561% | 5.1% |  |
| 2022-05-09 | IPI@2008-04-22 | IPI | -0.01403 | -11.1% | 0.1552% | 5.0% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.00435 | -35.0% | 0.1523% | 5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.50

- Top 1% of name-days: 5% of the gross P&L (8% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.56 (return a year -0.89% against -0.78%).
- Against the market: long side -0.13% a year (Sharpe -0.12), short side -0.65% (Sharpe -0.51; positive = its names lagged the market); long share 16%. Raw: long -2.41%, short 1.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | -0.55% | -0.70 | 0.10 |
| mid | -1% | 0.01% | 0.01 | 0.11 |
| high | 30% | -0.23% | -0.30 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | 0.101% | -13.0% | 25 |
| PRAA@2004-01-02 | PRAA | -0.058% | 7.5% | 169 |
| CDXS@2010-04-22 | CDXS | -0.052% | 6.7% | 88 |
| BYND@2019-05-02 | BYND | -0.048% | 6.2% | 169 |
| CVNA@2017-04-28 | CVNA | -0.044% | 5.6% | 161 |
| ATRC@2005-08-05 | ATRC | -0.039% | 5.0% | 169 |
| HE@2004-01-02 | HE | 0.039% | -5.0% | 169 |
| BGS@2007-05-23 | BGS | -0.038% | 4.9% | 169 |
| RLGY@2012-10-11 | HOUS | 0.037% | -4.7% | 158 |
| LILAK@2015-07-02 | LILAK | 0.037% | -4.7% | 169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00080 | 259.7% | 0.2090% | -13.5% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00106 | -60.9% | 0.0646% | -4.2% |  |
| 2022-07-15 | CDXS@2010-04-22 | CDXS | 0.00110 | -44.7% | -0.0491% | 3.2% |  |
| 2023-05-09 | PRAA@2004-01-02 | PRAA | 0.00136 | -30.4% | -0.0411% | 2.7% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00060 | 68.4% | 0.0409% | -2.6% |  |
| 2022-04-13 | NSTG@2013-06-26 | NSTG | -0.00106 | -33.6% | 0.0358% | -2.3% |  |
| 2023-06-06 | BLI@2004-01-02 | BIG | -0.00128 | 26.8% | -0.0342% | 2.2% |  |
| 2022-11-08 | NSTG@2013-06-26 | NSTG | 0.00103 | -32.5% | -0.0335% | 2.2% |  |
| 2023-03-14 | FCBP@2004-01-02 | PACW | -0.00099 | 33.8% | -0.0335% | 2.2% |  |
| 2023-08-14 | X@2004-01-02 | X | 0.00087 | 36.8% | 0.0320% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | -0.39 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **3,382**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
