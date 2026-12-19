# r2_an32_pt_rev_own_prev__large

As main, ranks 1-1,000 only.

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.41 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 24% / 43% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.49 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0055 / 2.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 1.76% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / 0.84% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.43 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.43 |
| residual Sharpe after momentum and reversal | 0.41 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.39 |
| rank IC x 100 | 0.18 | 0.16 |
| IC t-stat | 2.49 | 1.96 |
| P&L t-stat, gross, unsmoothed | 1.16 | 1.43 |
| Sharpe, gross, best-net half-life | 0.53 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.30 |
| best-net half-life | 60 | 40 |
| style R² | 0.71 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.41** | 0.85 | 0.00 | 0.72 |
| unsmoothed (h0) | 0.38 | 0.29 | 0.70 | -0.14 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.15 | 0.16 | 0.04 | -0.05 | -0.02 | 0.80 | -0.01 | 0.36 | 0.17 | -0.37 | -0.33 | -0.28 | -0.24 | 0.28 | 0.71 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.38 | -0.29% | 1.84% | 14.6% |
| 2 | -0.14 | 0.15 | -0.69% | 1.19% | 9.4% |
| 5 | -0.04 | 0.20 | -0.20% | 0.93% | 7.3% |
| 10 | 0.15 | 0.36 | 0.70% | 0.74% | 5.8% |
| 20 | 0.30 | 0.48 | 1.40% | 0.57% | 4.5% |
| 40 | 0.38 | 0.53 | 1.71% | 0.45% | 3.6% |
| 60 | 0.39 | 0.53 | 1.76% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.19 | 0.16 | 0.16 | 0.15 | 0.15 | 0.14 | 0.17 | 0.17 | 0.17 | 0.16 | 0.18 | 0.20 | 0.17 | 0.18 | 0.20 | 0.20 | 0.19 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.61 | 0.42 | -0.01 | -0.60 | 0.61 | 0.42 |
| 2013 | 0.23 | 1.15 | 0.95 | 1.59 | 1.03 | 1.15 | 0.95 |
| 2014 | 0.14 | 1.08 | 0.84 | 1.72 | 1.13 | 1.08 | 0.84 |
| 2015 | 0.32 | 1.86 | 1.72 | 1.86 | 1.47 | 1.86 | 1.72 |
| 2016 | -0.12 | -1.33 | -1.48 | -0.71 | -1.16 | -1.33 | -1.48 |
| 2017 | -0.28 | 1.17 | 0.97 | -2.03 | -2.57 | 1.17 | 0.97 |
| 2018 | 0.27 | 0.87 | 0.70 | 0.72 | 0.30 | 0.87 | 0.70 |
| 2019 | 0.11 | -0.64 | -0.77 | 0.14 | -0.26 | -0.64 | -0.77 |
| 2020 | 0.41 | 0.64 | 0.54 | 0.48 | 0.16 | 0.64 | 0.54 |
| 2021 | 0.46 | 0.96 | 0.82 | 0.67 | 0.20 | 0.96 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: -28% of the gross P&L (24% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 2.43% against 2.42%).
- Against the market: long side 1.59% a year (Sharpe 0.45), short side 0.84% (Sharpe 0.30; positive = its names lagged the market); long share 66%. Raw: long 9.45%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.12% | -0.23 | 0.04 |
| mid | 31% | 0.76% | 0.52 | 0.23 |
| high | 73% | 1.77% | 0.46 | 0.73 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.253% | 10.5% | 1532 |
| NVDA@2004-01-02 | NVDA | 0.219% | 9.1% | 2517 |
| TDSC@2004-01-02 | DDD | 0.181% | 7.5% | 2289 |
| SQ@2015-11-19 | SQ | 0.178% | 7.4% | 1279 |
| SDRL@2010-04-15 | SDRL | 0.102% | 4.2% | 964 |
| FVRR@2019-06-13 | FVRR | 0.099% | 4.1% | 379 |
| WDC@2004-01-02 | WDC | -0.094% | -3.9% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.094% | 3.9% | 1324 |
| RNG@2013-09-27 | RNG | 0.090% | 3.7% | 978 |
| VRTX@2004-01-02 | VRTX | -0.090% | -3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-23 | TWTR@2013-11-07 | TWTR | -0.02783 | 21.4% | -0.5960% | -2.5% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.01424 | -41.8% | -0.5956% | -2.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00818 | 71.9% | -0.5886% | -2.4% |  |
| 2016-10-06 | TWTR@2013-11-07 | TWTR | -0.02867 | -20.1% | 0.5764% | 2.4% |  |
| 2018-02-16 | ANET@2014-06-06 | ANET | 0.02915 | -19.0% | -0.5535% | -2.3% |  |
| 2017-10-26 | TWTR@2013-11-07 | TWTR | -0.02883 | 18.5% | -0.5332% | -2.2% |  |
| 2018-05-02 | SNAP@2017-03-02 | SNAP | -0.02401 | -21.9% | 0.5268% | 2.2% |  |
| 2017-07-27 | TWTR@2013-11-07 | TWTR | -0.03480 | -14.1% | 0.4915% | 2.0% |  |
| 2017-05-09 | VRX@2004-01-02 | VRX | -0.01871 | 24.1% | -0.4508% | -1.9% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.01071 | 42.1% | -0.4505% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: -44% of the gross P&L (21% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.68% against 1.80%).
- Against the market: long side 1.08% a year (Sharpe 0.28), short side 0.75% (Sharpe 0.22; positive = its names lagged the market); long share 59%. Raw: long 8.60%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.07% | -0.11 | 0.02 |
| mid | 38% | 0.68% | 0.39 | 0.20 |
| high | 66% | 1.19% | 0.28 | 0.77 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.288% | 16.0% | 1078 |
| NVDA@2004-01-02 | NVDA | 0.244% | 13.6% | 1651 |
| CHK@2004-01-02 | CHK | 0.219% | 12.2% | 565 |
| FSLR@2006-11-17 | FSLR | 0.213% | 11.8% | 1111 |
| KITE@2014-06-20 | KITE | -0.207% | -11.5% | 48 |
| VRX@2004-01-02 | BHC | 0.206% | 11.5% | 1189 |
| CPA@2005-12-15 | CPA | 0.202% | 11.2% | 1221 |
| GLNG@2004-01-02 | GLNG | -0.196% | -10.9% | 528 |
| TDSC@2004-01-02 | DDD | 0.188% | 10.4% | 464 |
| TWTR@2013-11-07 | TWTR | -0.178% | -9.9% | 1507 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-06-07 | BLUE@2013-06-19 | BLUE | 0.11798 | 11.2% | 1.3155% | 7.3% |  |
| 2017-07-18 | NFLX@2004-01-02 | NFLX | -0.09660 | 13.5% | -1.3083% | -7.3% |  |
| 2016-09-23 | TWTR@2013-11-07 | TWTR | -0.05537 | 21.4% | -1.1859% | -6.6% |  |
| 2017-06-21 | BLUE@2013-06-19 | BLUE | 0.14857 | 6.5% | 0.9598% | 5.3% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.01436 | -66.0% | 0.9477% | 5.3% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.01144 | 71.9% | -0.8229% | -4.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01078 | 74.6% | -0.8040% | -4.5% |  |
| 2017-06-14 | X@2004-01-02 | X | -0.14562 | -5.5% | 0.7986% | 4.4% |  |
| 2015-05-05 | GLNG@2004-01-02 | GLNG | -0.04009 | 19.6% | -0.7851% | -4.4% |  |
| 2017-06-23 | BLUE@2013-06-19 | BLUE | 0.14275 | -5.5% | -0.7830% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.19 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **91,296**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
