# r2_ea24_surp_carry_next_window__srw

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; the seasonal-random-walk surprise SRW (year-on-year street EPS change over the close before the release, over the std of the previous 8) in W(3), ranked.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.19 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.05 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -820% / 17% / -141% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.19 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0032 / 0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / -0.59% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | -0.09 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.14 | -0.09 |
| residual Sharpe after momentum and reversal | -0.19 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | -0.14 |
| rank IC x 100 | 0.08 | 0.14 |
| IC t-stat | 1.19 | 1.83 |
| P&L t-stat, gross, unsmoothed | -0.42 | -0.28 |
| Sharpe, gross, best-net half-life | 0.05 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.05 | **-0.19** | 0.21 | 0.03 | 0.23 |
| unsmoothed (h0) | -0.14 | -0.25 | 0.16 | 0.24 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | 0.01 | 0.05 | -0.03 | 0.02 | 0.42 | -0.07 | 0.25 | 0.10 | -0.23 | -0.22 | 0.01 | -0.14 | 0.31 | 0.30 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | -0.14 | -6.95% | 5.53% | 43.9% |
| 2 | -0.82 | -0.36 | -5.32% | 2.80% | 22.2% |
| 5 | -0.56 | -0.08 | -2.11% | 1.63% | 12.9% |
| 10 | -0.51 | -0.02 | -1.23% | 0.99% | 7.8% |
| 20 | -0.34 | 0.04 | -0.71% | 0.59% | 4.6% |
| 40 | -0.28 | 0.04 | -0.57% | 0.44% | 3.5% |
| 60 | -0.24 | 0.05 | -0.49% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | -0.02 | -0.02 | -0.01 | 0.06 | 0.02 | 0.02 | 0.14 | 0.13 | 0.13 | 0.19 | 0.16 | 0.17 | 0.14 | 0.15 | 0.15 | 0.12 | 0.15 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.04 | -0.95 | -1.06 | -0.49 | -0.93 | -0.95 | -1.06 |
| 2014 | 0.25 | -0.23 | -0.68 | 0.68 | -0.27 | -0.23 | -0.68 |
| 2015 | 0.41 | 1.56 | 1.19 | 0.17 | -0.57 | 1.56 | 1.19 |
| 2016 | -0.02 | -2.75 | -3.09 | -0.88 | -1.57 | -2.75 | -3.09 |
| 2017 | 0.09 | 0.85 | 0.47 | -1.12 | -1.85 | 0.85 | 0.47 |
| 2018 | -0.14 | 0.84 | 0.49 | 0.09 | -0.63 | 0.84 | 0.49 |
| 2019 | 0.01 | 0.10 | -0.37 | 0.97 | 0.45 | 0.10 | -0.37 |
| 2020 | -0.04 | 0.00 | -0.24 | -0.70 | -1.37 | 0.00 | -0.24 |
| 2021 | 0.11 | 1.56 | 1.22 | -0.51 | -1.29 | 1.56 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.05

- Top 1% of name-days: -820% of the gross P&L (17% of the absolute contributions); top 10 names: -141%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.09% against 0.11%).
- Against the market: long side 0.70% a year (Sharpe 0.54), short side -0.59% (Sharpe -0.44; positive = its names lagged the market); long share 647%. Raw: long 6.43%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 399% | 0.43% | 0.46 | 0.26 |
| mid | -357% | -0.38% | -0.31 | 0.26 |
| high | 58% | 0.06% | 0.06 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APOL@2004-01-02 |  | -0.271% | -251.6% | 850 |
| NVAX@2004-01-02 | NVAX | 0.093% | 86.6% | 917 |
| GOOG@2004-08-19 | GOOG | -0.089% | -83.1% | 500 |
| MXL@2010-03-24 | MXL | 0.085% | 79.3% | 1552 |
| FNSR@2004-01-02 |  | 0.083% | 77.3% | 1467 |
| BIIB@2004-01-02 | BIIB | 0.075% | 69.6% | 2065 |
| DMN@2004-01-02 | PYX | -0.070% | -65.3% | 332 |
| BAC@2004-01-02 | BAC | -0.064% | -59.2% | 2069 |
| NBR@2004-01-02 | NBR | 0.063% | 58.5% | 1446 |
| INTC@2004-01-02 | INTC | -0.057% | -53.3% | 2069 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-23 | APOL@2004-01-02 | APOL | -0.06518 | 28.0% | -1.8240% | -169.8% |  |
| 2014-01-10 | FRAN@2011-07-22 | FRAN | 0.03174 | 24.4% | 0.7759% | 72.2% |  |
| 2018-11-08 | DMN@2004-01-02 | PYX | 0.02216 | -27.7% | -0.6147% | -57.2% |  |
| 2014-01-08 | APOL@2004-01-02 | APOL | -0.03933 | 14.2% | -0.5586% | -52.0% |  |
| 2015-11-04 | MXL@2010-03-24 | MXL | 0.01987 | 27.9% | 0.5538% | 51.5% |  |
| 2013-10-18 | GOOG@2004-08-19 | GOOG | -0.03711 | 13.8% | -0.5119% | -47.6% |  |
| 2014-01-21 | IRWD@2010-02-03 | IRWD | -0.02845 | 16.5% | -0.4697% | -43.7% |  |
| 2013-11-22 | BIIB@2004-01-02 | BIIB | 0.03389 | 13.1% | 0.4455% | 41.5% |  |
| 2013-10-24 | APOL@2004-01-02 | APOL | -0.06522 | 5.4% | -0.3529% | -32.8% |  |
| 2014-03-21 | SYMC@2004-01-02 | SYMC | 0.02703 | -12.9% | -0.3497% | -32.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 143% of the gross P&L (31% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -2.47% against -1.29%).
- Against the market: long side -0.58% a year (Sharpe -0.08), short side -0.77% (Sharpe -0.11; positive = its names lagged the market); long share 43%. Raw: long 5.11%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | -0.66% | -0.11 | 0.18 |
| mid | 53% | -0.69% | -0.11 | 0.17 |
| high | -5% | 0.06% | 0.01 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.767% | -59.6% | 74 |
| GES@2004-01-02 | GES | 0.729% | -56.7% | 106 |
| MW@2004-01-02 | TLRD | -0.697% | 54.2% | 65 |
| GME@2004-01-02 | GME | 0.665% | -51.7% | 105 |
| WGO@2004-01-02 | WGO | -0.634% | 49.3% | 72 |
| JWN@2004-01-02 | JWN | -0.571% | 44.4% | 132 |
| RH@2012-11-02 | RH | 0.538% | -41.8% | 68 |
| CIEN@2004-01-02 | CIEN | -0.491% | 38.2% | 86 |
| NAV@2004-01-02 | NAV | -0.482% | 37.5% | 79 |
| CSIQ@2006-11-09 | CSIQ | -0.442% | 34.4% | 152 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.11731 | -57.2% | 6.7062% | -52.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.03400 | 124.5% | 4.2326% | -33.0% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.05391 | 69.1% | 3.7261% | -29.0% |  |
| 2021-03-24 | GME@2004-01-02 | GME | -0.10075 | -33.8% | 3.4041% | -26.5% |  |
| 2015-11-13 | FOSL@2004-01-02 | FOSL | 0.09099 | -36.5% | -3.3213% | 25.9% |  |
| 2021-12-09 | CIEN@2004-01-02 | CIEN | -0.20293 | 15.6% | -3.1744% | 24.7% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.09661 | -32.8% | -3.1719% | 24.7% |  |
| 2019-08-15 | BGG@2004-01-02 | BGG | -0.06634 | -44.5% | 2.9520% | -23.0% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | 0.09404 | 31.1% | 2.9238% | -22.8% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | 0.08352 | -33.4% | -2.7908% | 21.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.01 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **61,350**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
