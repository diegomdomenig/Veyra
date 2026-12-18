# r2_ea24_surp_carry_next_window__z

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA1's SZ in W(3), z-scored.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.72** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.71 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 18% / 12% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.48% / -0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.52 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.12 | -0.36 |
| residual Sharpe after momentum and reversal | 0.71 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.56 |
| rank IC x 100 | -0.04 | 0.06 |
| IC t-stat | -0.56 | 0.95 |
| P&L t-stat, gross, unsmoothed | -0.36 | -1.18 |
| Sharpe, gross, best-net half-life | 0.72 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.72 | **0.71** | 0.14 | -0.04 | 0.15 |
| unsmoothed (h0) | -0.12 | -0.09 | 0.01 | -0.14 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | -0.08 | 0.03 | -0.01 | -0.05 | 0.32 | 0.09 | 0.13 | 0.08 | -0.19 | -0.18 | -0.02 | -0.14 | 0.14 | 0.17 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | -0.12 | -7.27% | 5.77% | 45.8% |
| 2 | -0.78 | -0.37 | -5.82% | 2.92% | 23.1% |
| 5 | -0.76 | -0.27 | -2.89% | 1.69% | 13.4% |
| 10 | -0.38 | 0.17 | -0.83% | 1.01% | 8.0% |
| 20 | 0.18 | 0.62 | 0.33% | 0.61% | 4.9% |
| 40 | 0.33 | 0.71 | 0.58% | 0.46% | 3.6% |
| 60 | 0.37 | 0.72 | 0.65% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.06 | 0.02 | 0.05 | -0.04 | -0.07 | -0.04 | -0.06 | -0.03 | -0.03 | 0.05 | 0.12 | 0.12 | 0.08 | 0.13 | 0.15 | 0.18 | 0.11 | 0.11 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.23 | -0.15 | -0.46 | 0.18 | -0.21 | -0.15 | -0.46 |
| 2014 | -0.01 | 1.42 | 0.93 | -0.42 | -1.12 | 1.42 | 0.93 |
| 2015 | -0.09 | 1.34 | 0.97 | -1.46 | -2.13 | 1.34 | 0.97 |
| 2016 | -0.03 | -1.43 | -1.83 | -0.84 | -1.44 | -1.43 | -1.83 |
| 2017 | -0.10 | 0.62 | 0.29 | -1.07 | -1.75 | 0.62 | 0.29 |
| 2018 | -0.24 | 1.13 | 0.71 | 0.79 | 0.17 | 1.13 | 0.71 |
| 2019 | -0.02 | 0.07 | -0.37 | 2.13 | 1.71 | 0.07 | -0.37 |
| 2020 | 0.03 | 1.33 | 1.02 | -0.71 | -1.29 | 1.33 | 1.02 |
| 2021 | 0.22 | 2.27 | 1.90 | -0.81 | -1.44 | 2.27 | 1.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.72

- Top 1% of name-days: -7% of the gross P&L (18% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.22% against 1.26%).
- Against the market: long side 1.48% a year (Sharpe 1.27), short side -0.22% (Sharpe -0.16; positive = its names lagged the market); long share 118%. Raw: long 7.29%, short -6.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 1.01% | 0.90 | 0.28 |
| mid | 32% | 0.41% | 0.36 | 0.28 |
| high | -12% | -0.15% | -0.19 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSUR@2004-01-02 | OSUR | 0.095% | 7.5% | 1177 |
| ATHN@2007-09-20 |  | -0.094% | -7.5% | 1353 |
| STMP@2004-01-02 |  | 0.089% | 7.1% | 2022 |
| RFMD@2004-01-02 |  | -0.067% | -5.3% | 263 |
| ARRS@2004-01-02 |  | 0.063% | 5.0% | 1391 |
| CWEI@2004-01-02 |  | -0.063% | -5.0% | 807 |
| EQT@2004-01-02 | EQT | 0.062% | 4.9% | 2003 |
| ALGN@2004-01-02 | ALGN | 0.061% | 4.8% | 2070 |
| LPSN@2004-01-02 | LPSN | -0.060% | -4.8% | 2056 |
| APOL@2004-01-02 |  | 0.059% | 4.7% | 852 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | ATHN@2007-09-20 | ATHN | -0.03386 | 24.1% | -0.8143% | -6.5% |  |
| 2020-03-18 | ACMR@2017-11-03 | ACMR | 0.02201 | -28.2% | -0.6203% | -4.9% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | -0.01950 | 30.7% | -0.5980% | -4.7% |  |
| 2020-03-09 | ACMR@2017-11-03 | ACMR | 0.02779 | -15.7% | -0.4355% | -3.5% |  |
| 2017-05-04 | OSUR@2004-01-02 | OSUR | 0.02319 | 18.4% | 0.4266% | 3.4% |  |
| 2020-03-19 | ACMR@2017-11-03 | ACMR | 0.02070 | 18.8% | 0.3899% | 3.1% |  |
| 2013-10-23 | APOL@2004-01-02 | APOL | 0.01342 | 28.0% | 0.3755% | 3.0% |  |
| 2020-03-23 | ACMR@2017-11-03 | ACMR | 0.01828 | 18.8% | 0.3437% | 2.7% |  |
| 2020-03-17 | ACMR@2017-11-03 | ACMR | 0.02349 | 14.3% | 0.3366% | 2.7% |  |
| 2013-10-18 | ALGN@2004-01-02 | ALGN | 0.01145 | 26.2% | 0.3003% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 42% of the gross P&L (34% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -2.30% against -1.36%).
- Against the market: long side -0.80% a year (Sharpe -0.10), short side -0.60% (Sharpe -0.07; positive = its names lagged the market); long share 57%. Raw: long 5.10%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | 0.49% | 0.06 | 0.18 |
| mid | -165% | 2.24% | 0.35 | 0.18 |
| high | 302% | -4.09% | -0.76 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BGG@2004-01-02 | BGG | 1.292% | -95.2% | 115 |
| SFIX@2017-11-17 | SFIX | -0.855% | 63.0% | 29 |
| LE@2014-04-07 | LE | 0.732% | -54.0% | 71 |
| METH@2004-01-09 | MEI | -0.623% | 45.9% | 106 |
| CLDR@2017-04-28 | CLDR | 0.617% | -45.5% | 39 |
| ASPS@2009-08-10 | ASPS | -0.578% | 42.6% | 115 |
| VNCE@2013-11-22 | VNCE | -0.565% | 41.6% | 8 |
| FRAN@2011-07-22 | FRAN | 0.557% | -41.0% | 56 |
| GES@2004-01-02 | GES | 0.520% | -38.3% | 103 |
| CIEN@2004-01-02 | CIEN | -0.480% | 35.4% | 102 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-15 | BGG@2004-01-02 | BGG | -0.23430 | -44.5% | 10.4257% | -76.9% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.18472 | -32.8% | -6.0649% | 44.8% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | -0.12402 | -40.8% | 5.0596% | -37.3% |  |
| 2014-12-09 | CONN@2004-01-02 | CONN | -0.11075 | -40.6% | 4.5006% | -33.2% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.09819 | 39.2% | -3.8530% | 28.4% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | 0.08615 | -43.5% | -3.7454% | 27.6% |  |
| 2020-03-06 | ASPS@2009-08-10 | ASPS | 0.12579 | -27.7% | -3.4826% | 25.7% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | 0.10838 | 31.1% | 3.3695% | -24.9% |  |
| 2021-03-24 | GME@2004-01-02 | GME | -0.09700 | -33.8% | 3.2775% | -24.2% |  |
| 2017-06-06 | GIII@2004-01-02 | GIII | 0.21078 | 15.2% | 3.2110% | -23.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.04 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **61,210**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
