# r2_an1_rc_quiet_signed__px

Quiet by price only: rating changes without MOVE, news ignored.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.21 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -159% / 17% / 20% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 2.00 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.43 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | 0.34 |
| residual Sharpe after momentum and reversal | 0.21 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.50 |
| rank IC x 100 | 0.10 | 0.12 |
| IC t-stat | 2.00 | 2.39 |
| P&L t-stat, gross, unsmoothed | 0.88 | 1.18 |
| Sharpe, gross, best-net half-life | 0.41 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.21** | 0.11 | 0.05 | 0.11 |
| unsmoothed (h0) | 0.28 | 0.28 | 0.08 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.08 | -0.02 | 0.08 | 0.02 | -0.06 | 0.29 | -0.15 | 0.09 | -0.00 | -0.17 | -0.07 | -0.05 | -0.01 | 0.09 | 0.17 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | 0.28 | -2.55% | 3.02% | 24.0% |
| 2 | -0.78 | 0.15 | -1.83% | 1.94% | 15.4% |
| 5 | -0.64 | 0.14 | -1.37% | 1.43% | 11.3% |
| 10 | -0.48 | 0.19 | -0.93% | 1.05% | 8.3% |
| 20 | -0.27 | 0.29 | -0.48% | 0.74% | 5.9% |
| 40 | -0.12 | 0.36 | -0.20% | 0.53% | 4.2% |
| 60 | -0.03 | 0.41 | -0.04% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.12 | 0.11 | 0.10 | 0.11 | 0.11 | 0.08 | 0.06 | 0.06 | 0.09 | 0.09 | 0.10 | 0.08 | 0.08 | 0.09 | 0.10 | 0.11 | 0.08 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.16 | -0.57 | 0.57 | -0.88 | -0.16 | -0.57 |
| 2013 | 0.52 | 2.17 | 1.61 | 3.13 | 1.51 | 2.17 | 1.61 |
| 2014 | 0.29 | 1.30 | 0.80 | 1.15 | -0.30 | 1.30 | 0.80 |
| 2015 | 0.09 | 2.08 | 1.58 | 1.18 | -0.19 | 2.08 | 1.58 |
| 2016 | 0.09 | -1.57 | -2.00 | 0.42 | -0.99 | -1.57 | -2.00 |
| 2017 | -0.15 | 0.85 | 0.37 | -0.36 | -1.76 | 0.85 | 0.37 |
| 2018 | 0.01 | -0.87 | -1.36 | -1.46 | -2.97 | -0.87 | -1.36 |
| 2019 | 0.02 | 0.58 | 0.07 | 0.22 | -1.00 | 0.58 | 0.07 |
| 2020 | -0.08 | -1.47 | -1.83 | -0.90 | -1.80 | -1.47 | -1.83 |
| 2021 | 0.28 | 2.47 | 2.12 | 0.00 | -1.01 | 2.47 | 2.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -159% of the gross P&L (17% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.75% against 0.67%).
- Against the market: long side 0.53% a year (Sharpe 0.41), short side 0.10% (Sharpe 0.08; positive = its names lagged the market); long share 84%. Raw: long 8.41%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.29% | 0.44 | 0.18 |
| mid | 31% | 0.21% | 0.21 | 0.32 |
| high | 25% | 0.17% | 0.14 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.089% | 13.3% | 464 |
| FB@2012-05-18 | FB | 0.070% | 10.5% | 2162 |
| BRY@2018-07-26 | BRY | -0.065% | -9.7% | 37 |
| AVII@2004-01-02 | SRPT | -0.060% | -9.0% | 2328 |
| GPRO@2014-06-26 | GPRO | -0.057% | -8.5% | 1038 |
| TNDM@2013-11-14 | TNDM | 0.055% | 8.1% | 903 |
| AR@2013-10-10 | AR | 0.051% | 7.7% | 1117 |
| XEC@2004-01-02 |  | 0.051% | 7.6% | 2387 |
| HP@2004-01-02 | HP | -0.047% | -7.0% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.046% | 6.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00543 | 199.7% | -1.0849% | -16.2% |  |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | 0.00726 | 36.7% | 0.2666% | 4.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00249 | 97.6% | -0.2432% | -3.6% |  |
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.00999 | -23.7% | -0.2362% | -3.5% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.00774 | 29.6% | 0.2291% | 3.4% |  |
| 2021-06-02 | DPHC@2019-04-17 | RIDE | -0.01040 | 19.7% | -0.2054% | -3.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00205 | -92.8% | 0.1904% | 2.8% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00217 | 85.8% | 0.1859% | 2.8% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00272 | 67.1% | 0.1826% | 2.7% |  |
| 2014-09-29 | ATHL@2013-08-02 | ATHL | 0.00714 | 24.8% | 0.1771% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -81% of the gross P&L (12% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.77% against 0.72%).
- Against the market: long side 0.92% a year (Sharpe 0.43), short side -0.19% (Sharpe -0.09; positive = its names lagged the market); long share 126%. Raw: long 8.80%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.17% | 0.14 | 0.15 |
| mid | 63% | 0.45% | 0.27 | 0.30 |
| high | 14% | 0.10% | 0.05 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.134% | -18.6% | 870 |
| AMD@2004-01-02 | AMD | 0.127% | 17.6% | 621 |
| RRC@2004-01-02 | RRC | -0.123% | -17.1% | 1093 |
| RIMM@2004-01-02 | BB | 0.119% | 16.5% | 887 |
| EOG@2004-01-02 | EOG | 0.111% | 15.5% | 1125 |
| SPR@2006-11-21 | SPR | 0.093% | 12.9% | 757 |
| EQT@2004-01-02 | EQT | -0.090% | -12.5% | 580 |
| JWN@2004-01-02 | JWN | 0.087% | 12.1% | 794 |
| X@2004-01-02 | X | -0.084% | -11.7% | 1111 |
| NFLX@2004-01-02 | NFLX | 0.083% | 11.6% | 968 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00526 | 106.0% | 0.5570% | 7.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00258 | 199.7% | -0.5160% | -7.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00382 | 130.4% | -0.4983% | -6.9% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00847 | -53.9% | -0.4564% | -6.4% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.00784 | 57.4% | -0.4500% | -6.3% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.00726 | 59.3% | -0.4306% | -6.0% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.00782 | -53.5% | 0.4185% | 5.8% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00700 | -59.5% | -0.4164% | -5.8% |  |
| 2019-09-05 | GIII@2004-01-02 | GIII | -0.01534 | 26.5% | -0.4070% | -5.7% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.00867 | 46.6% | 0.4045% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.12 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **87,831**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
