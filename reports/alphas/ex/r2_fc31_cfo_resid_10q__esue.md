# r2_fc31_cfo_resid_10q__esue

SUR(cfo_q / A1) residualised on the release's EPS and revenue surprises (eps_sue, revenue_sue) instead of e; DECAY 20; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.11 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 21% / -7% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 2.31 |
| IC t-stat (Newey-West, 10 lags) | 6.28 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0083 / 5.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 0.78 |
| residual Sharpe after momentum and reversal | 1.06 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.82 |
| rank IC x 100 | 0.33 | 0.33 |
| IC t-stat | 6.28 | 6.25 |
| P&L t-stat, gross, unsmoothed | 3.45 | 2.42 |
| Sharpe, gross, best-net half-life | 0.60 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.08 | **1.06** | 0.06 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.08 | 1.06 | 0.06 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | -0.00 | -0.01 | -0.00 | -0.12 | 0.39 | 0.00 | 0.07 | 0.10 | -0.11 | -0.14 | -0.02 | -0.08 | 0.20 | 0.21 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 1.08 | -0.83% | 3.35% | 26.6% |
| 2 | -0.64 | 0.42 | -1.40% | 2.07% | 16.5% |
| 5 | -0.69 | 0.26 | -1.14% | 1.33% | 10.6% |
| 10 | -0.32 | 0.49 | -0.43% | 0.84% | 6.7% |
| 20 | -0.11 | 0.50 | -0.15% | 0.58% | 4.6% |
| 40 | 0.10 | 0.60 | 0.14% | 0.47% | 3.7% |
| 60 | 0.15 | 0.60 | 0.22% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.22 | 0.21 | 0.19 | 0.20 | 0.18 | 0.17 | 0.17 | 0.15 | 0.16 | 0.14 | 0.15 | 0.17 | 0.17 | 0.15 | 0.14 | 0.16 | 0.15 | 0.16 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.81 | 0.44 | 1.81 | 0.44 | 1.95 | 1.52 |
| 2013 | 0.36 | 0.16 | -1.61 | 0.16 | -1.61 | 0.35 | -0.29 |
| 2014 | 0.36 | 1.05 | -0.59 | 1.05 | -0.59 | 1.27 | 0.74 |
| 2015 | 0.39 | 1.52 | -0.20 | 1.52 | -0.20 | 2.05 | 1.51 |
| 2016 | 0.41 | 1.37 | 0.07 | 1.37 | 0.07 | -0.01 | -0.55 |
| 2017 | 0.45 | 3.25 | 1.74 | 3.25 | 1.74 | 0.31 | -0.13 |
| 2018 | 0.41 | 1.00 | -0.48 | 1.00 | -0.48 | 2.63 | 2.13 |
| 2019 | 0.13 | 0.00 | -1.63 | 0.00 | -1.63 | -1.45 | -1.96 |
| 2020 | 0.02 | 0.40 | -0.55 | 0.40 | -0.55 | -1.81 | -2.14 |
| 2021 | 0.45 | 0.85 | -0.57 | 0.85 | -0.57 | 2.40 | 1.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.08

- Top 1% of name-days: 8% of the gross P&L (21% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 2.80% against 2.76%).
- Against the market: long side 0.63% a year (Sharpe 0.25), short side 2.09% (Sharpe 0.82; positive = its names lagged the market); long share 23%. Raw: long 8.00%, short -5.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.48% | 0.87 | 0.27 |
| mid | -13% | -0.35% | -0.23 | 0.30 |
| high | 59% | 1.63% | 0.99 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RAD@2004-01-02 | RAD | 0.164% | 6.0% | 366 |
| PETS@2004-01-23 | PETS | -0.133% | -4.8% | 677 |
| EXPR@2010-05-13 | EXPR | -0.126% | -4.6% | 463 |
| RH@2012-11-02 | RH | 0.126% | 4.6% | 551 |
| AIR@2004-01-02 | AIR | 0.123% | 4.5% | 702 |
| CMC@2004-01-02 | CMC | -0.116% | -4.2% | 559 |
| CPAA@2016-09-15 | SMPL | -0.115% | -4.2% | 152 |
| RSC@2004-01-02 | REX | -0.114% | -4.1% | 502 |
| PVH@2004-01-02 | PVH | -0.113% | -4.1% | 752 |
| JCP@2004-01-02 | JCP | 0.103% | 3.7% | 404 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01457 | 81.1% | -1.1811% | -4.3% |  |
| 2021-01-28 | PETS@2004-01-23 | PETS | 0.03965 | -26.4% | -1.0457% | -3.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00540 | 151.2% | 0.8160% | 3.0% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.02405 | 27.9% | 0.6706% | 2.4% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.01706 | 38.4% | 0.6546% | 2.4% |  |
| 2020-04-17 | LE@2014-04-07 | LE | 0.03323 | 18.8% | 0.6261% | 2.3% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.05093 | 12.2% | 0.6235% | 2.3% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.02179 | 27.8% | -0.6053% | -2.2% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.02023 | 27.1% | 0.5481% | 2.0% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.02016 | 24.8% | 0.5002% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.25 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **73,593**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
