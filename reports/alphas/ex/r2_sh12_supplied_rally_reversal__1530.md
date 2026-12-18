# r2_sh12_supplied_rally_reversal__1530

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; 15:30 form: up = max(industry-relative return from the close of t-1 to 15:30 of t / sigma (through t-1), 0); A = a of d = t-1 (the latest FINRA file).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.62** |
| Sharpe, gross, unsmoothed | 1.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.58 / 1.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.70 / 1.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 21% / -1% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | 0.0028 / 3.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.88 |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -2.18 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 10.7% |
| cost-model cost a year | 4.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.62 | 1.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.62 | 1.52 |
| residual Sharpe after momentum and reversal | 1.58 | 1.49 |
| Sharpe, gross, returns clipped at ±30% | 1.70 | 1.59 |
| rank IC x 100 | 0.13 | 0.18 |
| IC t-stat | 1.81 | 2.59 |
| P&L t-stat, gross, unsmoothed | 4.67 | 4.46 |
| Sharpe, gross, best-net half-life | 0.60 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.62 | **1.58** | 0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 1.62 | 1.58 | 0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | -0.05 | 0.04 | -0.01 | -0.00 | 0.11 | -0.14 | -0.04 | 0.19 | -0.05 | -0.01 | 0.03 | 0.03 | 0.03 | 0.10 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.88 | 1.62 | -16.99% | 19.52% | 154.9% |
| 2 | -4.61 | 1.06 | -6.07% | 7.21% | 57.2% |
| 5 | -2.71 | 0.72 | -3.35% | 3.98% | 31.6% |
| 10 | -1.68 | 0.67 | -2.06% | 2.63% | 20.9% |
| 20 | -1.05 | 0.64 | -1.33% | 1.89% | 15.0% |
| 40 | -0.62 | 0.62 | -0.86% | 1.49% | 11.8% |
| 60 | -0.44 | 0.60 | -0.68% | 1.35% | 10.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.07 | 0.07 | -0.10 | -0.12 | -0.02 | -0.05 | 0.02 | -0.10 | -0.15 | 0.09 | -0.08 | 0.09 | 0.14 | 0.03 | 0.06 | 0.05 | 0.06 | 0.21 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 3.94 | -9.83 | 3.94 | -9.83 | 1.85 | 0.51 |
| 2013 | 0.25 | 2.33 | -11.81 | 2.33 | -11.81 | 0.83 | -0.51 |
| 2014 | 0.48 | 4.08 | -9.20 | 4.08 | -9.20 | 1.62 | 0.43 |
| 2015 | 0.17 | 1.82 | -11.02 | 1.82 | -11.02 | 0.44 | -0.85 |
| 2016 | 0.11 | 1.74 | -10.73 | 1.74 | -10.73 | 1.32 | -0.03 |
| 2017 | 0.00 | 2.09 | -11.67 | 2.09 | -11.67 | 0.43 | -0.90 |
| 2018 | -0.15 | 0.13 | -14.06 | 0.13 | -14.06 | -0.75 | -2.08 |
| 2019 | 0.01 | 0.38 | -11.44 | 0.38 | -11.44 | -0.34 | -1.50 |
| 2020 | 0.40 | 1.02 | -6.83 | 1.02 | -6.83 | -0.00 | -0.82 |
| 2021 | -0.16 | 0.32 | -8.16 | 0.32 | -8.16 | 0.87 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.62

- Top 1% of name-days: 58% of the gross P&L (21% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.70 (return a year 2.77% against 2.78%).
- Against the market: long side 1.39% a year (Sharpe 0.64), short side 1.39% (Sharpe 0.66; positive = its names lagged the market); long share 50%. Raw: long 9.27%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.15% | 1.01 | 0.32 |
| mid | 49% | 1.37% | 1.26 | 0.34 |
| high | 10% | 0.27% | 0.30 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.063% | -2.3% | 2153 |
| UNFI@2004-01-02 | UNFI | 0.054% | 2.0% | 2517 |
| TLRY@2018-07-19 | TLRY | -0.054% | -1.9% | 588 |
| UIS@2004-01-02 | UIS | 0.054% | 1.9% | 2517 |
| SAVE@2011-05-26 | SAVE | -0.049% | -1.8% | 2412 |
| STRP@2013-08-01 |  | -0.049% | -1.8% | 559 |
| VPRT@2005-09-30 | CMPR | 0.042% | 1.5% | 2516 |
| AXK@2004-01-02 | AXDX | 0.041% | 1.5% | 1302 |
| YELP@2012-03-02 | YELP | 0.040% | 1.4% | 2226 |
| MGNX@2013-10-10 | MGNX | -0.040% | -1.4% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00268 | 151.2% | -0.4059% | -1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00130 | 281.1% | -0.3666% | -1.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00383 | 85.8% | -0.3287% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00191 | 168.1% | -0.3211% | -1.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00360 | 87.7% | 0.3156% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00227 | 134.8% | 0.3060% | 1.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00348 | -86.4% | 0.3009% | 1.1% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00116 | 230.9% | -0.2674% | -1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00270 | 92.7% | 0.2506% | 0.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00276 | -89.9% | -0.2476% | -0.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.19 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **34,498**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
