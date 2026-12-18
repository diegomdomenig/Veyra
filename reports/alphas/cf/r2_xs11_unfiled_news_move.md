# r2_xs11_unfiled_news_move

Part (ii): a non-LIST hard-channel (CORP) article on session k, |z[k]| >= 1.5, not an earnings day, and no 8-K accepted from k through the fourth session after k: -z[k] held 10 sessions from k+5 (catalogue).

Family XS, catalogue idea XS11; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.41** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.43 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.61 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 106% / 47% / 10% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0116 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.01 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 16.7% |
| cost-model cost a year | 8.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.78% / -0.54% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.32 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | -0.01 | 0.32 |
| residual Sharpe after momentum and reversal | 0.43 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.44 |
| rank IC x 100 | 0.12 | 0.29 |
| IC t-stat | 1.10 | 2.58 |
| P&L t-stat, gross, unsmoothed | -0.01 | 0.39 |
| Sharpe, gross, best-net half-life | 0.41 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.10 |
| best-net half-life | 5 | 0 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.41 | **0.43** | -0.14 | 0.05 | 0.01 |
| unsmoothed (h0) | -0.01 | -0.03 | 0.07 | 0.14 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.12 | 0.07 | 0.07 | -0.08 | 0.08 | -0.06 | -0.04 | 0.10 | -0.07 | -0.01 | 0.04 | -0.01 | 0.02 | 0.06 | 0.04 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | -0.01 | -7.04% | 6.68% | 53.0% |
| 2 | -0.09 | 0.26 | -0.96% | 3.39% | 26.9% |
| 5 | 0.09 | 0.41 | 0.69% | 2.11% | 16.7% |
| 10 | 0.04 | 0.33 | 0.25% | 1.40% | 11.1% |
| 20 | -0.14 | 0.12 | -0.61% | 0.92% | 7.3% |
| 40 | -0.33 | -0.08 | -1.20% | 0.67% | 5.3% |
| 60 | -0.33 | -0.08 | -1.12% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.05 | 0.05 | 0.04 | -0.02 | -0.07 | 0.01 | 0.02 | -0.01 | -0.03 | -0.16 | -0.13 | -0.04 | -0.04 | -0.07 | 0.09 | 0.11 | 0.07 | 0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.12 | 0.56 | 0.27 | -0.41 | -0.95 | 0.56 | 0.27 |
| 2023 | 0.11 | 0.23 | -0.12 | 0.56 | -0.15 | 0.23 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.41

- Top 1% of name-days: 106% of the gross P&L (47% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 4.32% against 3.05%).
- Against the market: long side 3.78% a year (Sharpe 0.63), short side -0.54% (Sharpe -0.09; positive = its names lagged the market); long share 117%. Raw: long 4.52%, short -1.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.98% | 0.27 | 0.20 |
| mid | 121% | 3.69% | 0.87 | 0.29 |
| high | -53% | -1.61% | -0.27 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -2.222% | -72.8% | 501 |
| PTIE@2004-01-02 | SAVA | 2.059% | 67.4% | 501 |
| MRTX@2013-07-15 | MRTX | 1.484% | 48.6% | 501 |
| SBNY@2004-03-23 |  | -1.194% | -39.1% | 294 |
| GME@2004-01-02 | GME | 1.064% | 34.9% | 408 |
| SGML@2021-09-13 | SGML | 0.996% | 32.6% | 101 |
| TDSC@2004-01-02 | DDD | -0.985% | -32.3% | 439 |
| QTWO@2014-03-20 | QTWO | 0.966% | 31.6% | 402 |
| AFRM@2021-01-13 | AFRM | -0.953% | -31.2% | 500 |
| COUP@2016-10-06 |  | -0.910% | -29.8% | 60 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.08173 | 49.3% | -4.0321% | -66.4% |  |
| 2022-12-12 | COUP@2016-10-06 | COUP | -0.06978 | 26.7% | -1.8611% | -30.7% |  |
| 2023-05-15 | AVII@2004-01-02 | SRPT | 0.05859 | 30.8% | 1.8030% | 29.7% |  |
| 2022-08-17 | PTIE@2004-01-02 | SAVA | 0.05607 | 27.3% | 1.5286% | 25.2% |  |
| 2022-02-25 | SQ@2015-11-19 | SQ | 0.05703 | 26.1% | 1.4908% | 24.6% |  |
| 2022-12-07 | MRTX@2013-07-15 | MRTX | -0.04546 | -30.7% | 1.3941% | 23.0% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | 0.02259 | -55.0% | -1.2422% | -20.5% |  |
| 2023-08-07 | MANU@2012-08-10 | MANU | 0.07725 | 14.5% | 1.1165% | 18.4% |  |
| 2022-06-06 | QTWO@2014-03-20 | QTWO | -0.06338 | -16.3% | 1.0346% | 17.0% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.01572 | 65.7% | -1.0334% | -17.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 6997% of the gross P&L (14% of the absolute contributions); top 10 names: -569%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 1.18% against -0.12%).
- Against the market: long side 5.48% a year (Sharpe 0.65), short side -5.29% (Sharpe -0.56; positive = its names lagged the market); long share 2874%. Raw: long 2.08%, short -2.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 531% | -0.66% | -0.11 | 0.18 |
| mid | -6248% | 7.77% | 1.14 | 0.26 |
| high | 5817% | -7.23% | -0.82 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTIE@2004-01-02 | SAVA | 4.482% | -3604.4% | 55 |
| ALNY@2004-05-28 | ALNY | -3.264% | 2624.8% | 46 |
| ALLO@2018-10-11 | ALLO | -2.331% | 1874.4% | 30 |
| GME@2004-01-02 | GME | 2.163% | -1739.1% | 10 |
| VNDA@2006-04-12 | VNDA | -2.077% | 1670.3% | 10 |
| NVAX@2004-01-02 | NVAX | -1.990% | 1600.1% | 63 |
| MRTX@2013-07-15 | MRTX | 1.942% | -1561.9% | 10 |
| SSYS@2004-01-02 | SSYS | 1.744% | -1402.2% | 107 |
| LYFT@2019-03-29 | LYFT | 1.708% | -1373.4% | 29 |
| FHC@2007-07-09 | VERU | -1.670% | 1342.7% | 27 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.13256 | 49.3% | -6.5398% | 2645.1% |  |
| 2022-12-13 | VNDA@2006-04-12 | VNDA | 0.12404 | -31.1% | -3.8625% | 1562.2% |  |
| 2022-06-17 | ALLO@2018-10-11 | ALLO | -0.20750 | 16.3% | -3.3922% | 1372.0% |  |
| 2022-12-12 | COUP@2016-10-06 | COUP | -0.10538 | 26.7% | -2.8107% | 1136.8% |  |
| 2022-08-24 | HUGO@2004-01-02 | TRQ | 0.10012 | 23.8% | 2.3784% | -962.0% |  |
| 2022-08-17 | PTIE@2004-01-02 | SAVA | 0.07957 | 27.3% | 2.1692% | -877.4% |  |
| 2022-09-19 | FHC@2007-07-09 | VERU | 0.11534 | -18.1% | -2.0920% | 846.1% |  |
| 2022-06-06 | QTWO@2014-03-20 | QTWO | -0.12410 | -16.3% | 2.0259% | -819.4% |  |
| 2023-11-02 | PTIE@2004-01-02 | SAVA | 0.15370 | 12.5% | 1.9185% | -776.0% |  |
| 2022-07-27 | MARA@2014-07-28 | MARA | -0.08411 | 21.9% | -1.8386% | 743.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.22 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **1,184**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
