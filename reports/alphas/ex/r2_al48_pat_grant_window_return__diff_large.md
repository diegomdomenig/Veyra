# r2_al48_pat_grant_window_return__diff_large

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against non-grant Tuesdays over 26 weeks; E_pat names in the upper half of the universe by dollar volume only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.08** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.12 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.06 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -502% / 12% / 151% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.32 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 22% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.80% / -1.64% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | 0.15 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.07 | 0.11 |
| residual Sharpe after momentum and reversal | 0.12 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.12 |
| rank IC x 100 | 0.12 | 0.16 |
| IC t-stat | 1.32 | 1.74 |
| P&L t-stat, gross, unsmoothed | 0.23 | 0.36 |
| Sharpe, gross, best-net half-life | 0.08 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.23 |
| best-net half-life | 5 | 40 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.08 | **0.12** | -0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.07 | 0.10 | -0.03 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | -0.07 | 0.05 | -0.01 | 0.01 | -0.10 | 0.05 | -0.04 | 0.05 | -0.00 | 0.03 | 0.05 | 0.05 | -0.04 | 0.02 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.07 | -1.06% | 0.95% | 7.5% |
| 2 | -0.44 | 0.05 | -0.82% | 0.67% | 5.3% |
| 5 | -0.34 | 0.08 | -0.63% | 0.53% | 4.2% |
| 10 | -0.38 | 0.00 | -0.71% | 0.46% | 3.6% |
| 20 | -0.42 | -0.08 | -0.80% | 0.41% | 3.2% |
| 40 | -0.34 | -0.03 | -0.68% | 0.37% | 2.9% |
| 60 | -0.37 | -0.07 | -0.75% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.12 | 0.10 | 0.13 | 0.13 | 0.12 | 0.11 | 0.12 | 0.10 | 0.10 | 0.07 | 0.09 | 0.07 | 0.11 | 0.12 | 0.11 | 0.10 | 0.10 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.69 | 0.27 | 0.62 | -0.05 | 0.69 | 0.27 |
| 2013 | 0.68 | 0.89 | 0.43 | 0.93 | 0.20 | 0.89 | 0.43 |
| 2014 | 0.49 | 1.65 | 1.21 | 1.82 | 1.17 | 1.65 | 1.21 |
| 2015 | -0.07 | -0.65 | -1.06 | -0.23 | -0.85 | -0.65 | -1.06 |
| 2016 | 0.02 | -0.01 | -0.41 | -0.64 | -1.25 | -0.01 | -0.41 |
| 2017 | -0.17 | -0.45 | -0.90 | -0.62 | -1.33 | -0.45 | -0.90 |
| 2018 | 0.29 | 0.44 | 0.01 | 0.52 | -0.14 | 0.44 | 0.01 |
| 2019 | -0.00 | -1.30 | -1.70 | -1.53 | -2.16 | -1.30 | -1.70 |
| 2020 | -0.46 | -0.29 | -0.72 | -0.34 | -0.96 | -0.29 | -0.72 |
| 2021 | 0.13 | 0.16 | -0.22 | 0.45 | -0.13 | 0.16 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.08

- Top 1% of name-days: -502% of the gross P&L (12% of the absolute contributions); top 10 names: 151%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.11% against 0.15%).
- Against the market: long side 1.80% a year (Sharpe 0.59), short side -1.64% (Sharpe -0.53; positive = its names lagged the market); long share 1129%. Raw: long 9.65%, short -9.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.01% | -0.72 | 0.00 |
| mid | 76% | 0.11% | 0.09 | 0.29 |
| high | 32% | 0.05% | 0.03 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.161% | -106.7% | 1294 |
| AVII@2004-01-02 | SRPT | 0.151% | 100.0% | 2237 |
| TSLA@2010-06-29 | TSLA | 0.145% | 96.0% | 2517 |
| ARRY@2004-01-02 |  | -0.113% | -74.7% | 650 |
| PANL@2004-01-02 | OLED | 0.111% | 73.3% | 2128 |
| MRNA@2018-12-07 | MRNA | 0.095% | 62.7% | 524 |
| REGN@2004-01-02 | REGN | 0.090% | 59.7% | 2517 |
| MYGN@2004-01-02 | MYGN | -0.090% | -59.6% | 1372 |
| EXAS@2004-01-02 | EXAS | 0.089% | 58.9% | 1803 |
| PBYI@2012-10-19 | PBYI | -0.089% | -58.8% | 1310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00172 | 295.4% | 0.5070% | 33.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00205 | 199.7% | 0.4090% | 27.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00329 | 112.2% | -0.3694% | -24.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00534 | 68.6% | 0.3667% | 24.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00374 | 97.6% | 0.3651% | 24.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00517 | 67.6% | -0.3495% | -23.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00473 | 73.9% | 0.3491% | 23.1% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00485 | 68.7% | -0.3329% | -22.0% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00571 | 54.5% | -0.3110% | -20.6% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | 0.00506 | 59.0% | 0.2981% | 19.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -515% of the gross P&L (11% of the absolute contributions); top 10 names: 187%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.10% against 0.14%).
- Against the market: long side 1.69% a year (Sharpe 0.54), short side -1.55% (Sharpe -0.50; positive = its names lagged the market); long share 1208%. Raw: long 9.54%, short -9.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 2% | 0.00% | 0.00 | 0.28 |
| high | 98% | 0.13% | 0.09 | 0.72 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.163% | 118.6% | 2225 |
| MNK@2013-07-01 | MNK | -0.143% | -103.5% | 1284 |
| TSLA@2010-06-29 | TSLA | 0.112% | 81.0% | 2517 |
| PANL@2004-01-02 | OLED | 0.108% | 78.1% | 2083 |
| MRNA@2018-12-07 | MRNA | 0.101% | 73.2% | 524 |
| REGN@2004-01-02 | REGN | 0.099% | 71.8% | 2517 |
| ARRY@2004-01-02 |  | -0.097% | -70.5% | 638 |
| EXAS@2004-01-02 | EXAS | 0.087% | 63.4% | 1783 |
| PBYI@2012-10-19 | PBYI | -0.087% | -62.9% | 1250 |
| AVGO@2009-08-06 | AVGO | -0.086% | -62.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00223 | 295.4% | 0.6587% | 47.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00216 | 199.7% | 0.4321% | 31.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00375 | 97.6% | 0.3664% | 26.6% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00534 | 67.6% | -0.3610% | -26.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00314 | 112.2% | -0.3523% | -25.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00488 | 68.6% | 0.3348% | 24.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00439 | 73.9% | 0.3239% | 23.5% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00563 | 54.5% | -0.3068% | -22.3% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.00553 | -54.9% | 0.3031% | 22.0% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | 0.00497 | 59.0% | 0.2929% | 21.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.08 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **44,578**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
