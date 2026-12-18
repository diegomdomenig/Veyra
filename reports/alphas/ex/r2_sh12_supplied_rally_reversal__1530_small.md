# r2_sh12_supplied_rally_reversal__1530_small

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; 15:30 form, less liquid half only (63-session dollar volume through t-1).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.45** |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.42 / 1.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.59 / 1.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 21% / 4% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.39 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.04 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -2.58 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 10.4% |
| cost-model cost a year | 5.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.45 | 1.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.45 | 1.33 |
| residual Sharpe after momentum and reversal | 1.42 | 1.31 |
| Sharpe, gross, returns clipped at ±30% | 1.59 | 1.46 |
| rank IC x 100 | 0.10 | 0.07 |
| IC t-stat | 1.39 | 1.00 |
| P&L t-stat, gross, unsmoothed | 4.39 | 4.00 |
| Sharpe, gross, best-net half-life | 0.54 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.45 | **1.42** | 0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 1.45 | 1.42 | 0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.12 | -0.07 | 0.06 | -0.02 | -0.02 | 0.03 | -0.08 | -0.02 | 0.12 | 0.01 | 0.02 | 0.04 | 0.08 | -0.00 | 0.04 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.04 | 1.45 | -15.59% | 19.08% | 151.4% |
| 2 | -2.92 | 0.90 | -5.72% | 7.23% | 57.4% |
| 5 | -1.82 | 0.57 | -3.27% | 4.04% | 32.0% |
| 10 | -1.18 | 0.52 | -2.03% | 2.67% | 21.2% |
| 20 | -0.74 | 0.53 | -1.24% | 1.89% | 15.0% |
| 40 | -0.43 | 0.55 | -0.75% | 1.46% | 11.6% |
| 60 | -0.30 | 0.54 | -0.55% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.12 | 0.01 | -0.09 | -0.04 | -0.05 | -0.12 | 0.07 | -0.09 | -0.14 | 0.08 | 0.04 | 0.05 | 0.17 | -0.01 | 0.05 | 0.08 | 0.12 | 0.17 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 3.58 | -5.53 | 3.58 | -5.53 | 0.87 | -0.11 |
| 2013 | 0.08 | 2.02 | -6.97 | 2.02 | -6.97 | -0.13 | -1.10 |
| 2014 | 0.23 | 2.63 | -5.38 | 2.63 | -5.38 | 2.42 | 1.63 |
| 2015 | 0.20 | 1.42 | -6.40 | 1.42 | -6.40 | 0.05 | -0.82 |
| 2016 | -0.02 | 0.54 | -7.47 | 0.54 | -7.47 | 1.13 | 0.08 |
| 2017 | -0.03 | 1.29 | -6.51 | 1.29 | -6.51 | 0.13 | -0.82 |
| 2018 | -0.06 | 0.35 | -7.39 | 0.35 | -7.39 | -0.06 | -0.97 |
| 2019 | 0.14 | 1.07 | -6.61 | 1.07 | -6.61 | -0.53 | -1.40 |
| 2020 | 0.31 | 0.88 | -4.44 | 0.88 | -4.44 | 1.32 | 0.71 |
| 2021 | 0.04 | 1.50 | -5.32 | 1.50 | -5.32 | -0.19 | -0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.45

- Top 1% of name-days: 82% of the gross P&L (21% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.59 (return a year 3.85% against 3.74%).
- Against the market: long side 1.58% a year (Sharpe 0.61), short side 2.16% (Sharpe 0.81; positive = its names lagged the market); long share 42%. Raw: long 9.46%, short -5.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 2.52% | 1.21 | 0.64 |
| mid | 33% | 1.24% | 0.77 | 0.36 |
| high | -1% | -0.03% | -0.26 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UIS@2004-01-02 | UIS | 0.113% | 3.0% | 2501 |
| ASPS@2009-08-10 | ASPS | -0.105% | -2.8% | 1842 |
| STRP@2013-08-01 |  | -0.098% | -2.6% | 490 |
| UNFI@2004-01-02 | UNFI | 0.092% | 2.5% | 1524 |
| ICPT@2012-10-11 | ICPT | -0.080% | -2.2% | 302 |
| PTLA@2013-05-22 | PTLA | 0.078% | 2.1% | 706 |
| AXK@2004-01-02 | AXDX | 0.078% | 2.1% | 1301 |
| VPRT@2005-09-30 | CMPR | 0.075% | 2.0% | 2164 |
| ALLK@2018-07-19 | ALLK | -0.075% | -2.0% | 484 |
| GSM@2009-07-30 | GSM | 0.074% | 2.0% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00347 | 281.1% | -0.9756% | -2.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00503 | 151.2% | -0.7610% | -2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00695 | 87.7% | 0.6094% | 1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00331 | 168.1% | -0.5556% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00391 | 130.0% | 0.5078% | 1.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00555 | -89.9% | -0.4991% | -1.3% | yes |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00663 | 72.4% | 0.4800% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00204 | 230.9% | -0.4703% | -1.3% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00744 | 61.6% | 0.4584% | 1.2% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00847 | 53.2% | -0.4506% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | -0.01 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **35,590**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
