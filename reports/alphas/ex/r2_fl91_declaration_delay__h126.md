# r2_fl91_declaration_delay__h126

FL91 dividend declaration delay: for regular payers (>= 6 dated regular declarations in the last 630 sessions, SD of year-over-year date shifts under 6 days), E = the same quarter's declaration date last year + 364 days; with no new dividend record known, -1 from the first session after E + 7 days and -2 after E + 30, ending when a record is known or 126 sessions after the flag starts; members only, others 0, sessions with no live name NaN.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -49% / 37% / 84% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.11 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0069 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.40% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.89% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.36 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.36 |
| residual Sharpe after momentum and reversal | 0.46 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.34 |
| rank IC x 100 | 0.47 | -0.06 |
| IC t-stat | 2.11 | -0.34 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.21 |
| Sharpe, gross, best-net half-life | 0.55 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.46** | 0.29 | -0.02 | 0.14 |
| unsmoothed (h0) | 0.53 | 0.52 | 0.25 | -0.10 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.11 | 0.07 | -0.04 | 0.06 | -0.08 | 0.35 | 0.02 | 0.20 | 0.01 | -0.19 | -0.19 | -0.13 | -0.14 | 0.17 | 0.16 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.53 | 0.03% | 2.12% | 16.8% |
| 2 | 0.20 | 0.51 | 0.87% | 1.15% | 9.1% |
| 5 | 0.25 | 0.48 | 1.06% | 0.82% | 6.5% |
| 10 | 0.30 | 0.50 | 1.25% | 0.62% | 4.9% |
| 20 | 0.34 | 0.52 | 1.34% | 0.48% | 3.8% |
| 40 | 0.36 | 0.51 | 1.32% | 0.38% | 3.0% |
| 60 | 0.40 | 0.55 | 1.40% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.32 | 0.25 | 0.20 | 0.25 | 0.20 | 0.25 | 0.31 | 0.37 | 0.38 | 0.42 | 0.30 | 0.41 | 0.43 | 0.41 | 0.39 | 0.45 | 0.30 | 0.37 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.53 | 2.14 | 2.02 | 1.88 | 1.31 | 2.14 | 2.02 |
| 2015 | 0.22 | 0.69 | 0.44 | 1.92 | 1.19 | 0.69 | 0.44 |
| 2016 | 0.85 | 0.62 | 0.35 | 1.21 | 0.38 | 0.62 | 0.35 |
| 2017 | 1.40 | 0.16 | 0.01 | -0.23 | -0.80 | 0.16 | 0.01 |
| 2018 | 0.43 | 0.28 | 0.07 | 0.50 | -0.25 | 0.28 | 0.07 |
| 2019 | -1.41 | -0.33 | -0.52 | 0.19 | -0.39 | -0.33 | -0.52 |
| 2020 | 0.42 | 0.74 | 0.60 | 0.20 | -0.10 | 0.74 | 0.60 |
| 2021 | 1.31 | 0.02 | -0.25 | 0.48 | -0.32 | 0.02 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -49% of the gross P&L (37% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.75% against 1.93%).
- Against the market: long side 1.01% a year (Sharpe 0.50), short side 0.89% (Sharpe 0.21; positive = its names lagged the market); long share 53%. Raw: long 6.28%, short -4.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 1.61% | 0.61 | 0.23 |
| mid | 30% | 0.58% | 0.30 | 0.26 |
| high | -13% | -0.25% | -0.16 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NTLS@2006-02-09 | NTLS | 0.890% | 46.0% | 153 |
| RLGY@2012-10-11 | RLGY | 0.495% | 25.6% | 1559 |
| GPRE@2006-03-15 | GPRE | 0.384% | 19.8% | 1642 |
| CHGO@2004-01-02 | BJRI | -0.200% | -10.3% | 1915 |
| GMRK@2004-01-02 | GLF | 0.181% | 9.4% | 405 |
| BYD@2004-01-02 | BYD | -0.158% | -8.2% | 1915 |
| RES@2004-01-02 | RES | 0.157% | 8.1% | 1391 |
| TEN@2004-01-02 | TEN | 0.142% | 7.4% | 1579 |
| FIC@2004-01-02 | FICO | -0.132% | -6.8% | 1915 |
| FCX@2004-01-02 | FCX | -0.127% | -6.5% | 1895 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-02 | NTLS@2006-02-09 | NTLS | -0.08836 | -45.1% | 3.9828% | 20.6% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | -0.05753 | -43.2% | 2.4824% | 12.9% |  |
| 2017-11-07 | KIND@2004-01-02 | KND | -0.05961 | 40.0% | -2.3844% | -12.3% |  |
| 2020-03-18 | RLGY@2012-10-11 | RLGY | -0.04751 | -35.3% | 1.6775% | 8.7% |  |
| 2020-03-19 | RLGY@2012-10-11 | RLGY | -0.04784 | 32.3% | -1.5458% | -8.0% |  |
| 2020-03-13 | GPRE@2006-03-15 | GPRE | -0.05352 | 26.1% | -1.3986% | -7.2% |  |
| 2020-03-16 | RLGY@2012-10-11 | RLGY | -0.04722 | -28.1% | 1.3283% | 6.9% |  |
| 2020-03-24 | GPRE@2006-03-15 | GPRE | -0.04879 | 23.8% | -1.1610% | -6.0% |  |
| 2014-12-22 | NTLS@2006-02-09 | NTLS | -0.07716 | -13.3% | 1.0247% | 5.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01371 | 74.6% | -1.0225% | -5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: -67% of the gross P&L (49% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 2.30% against 2.34%).
- Against the market: long side 1.20% a year (Sharpe 0.45), short side 0.93% (Sharpe 0.17; positive = its names lagged the market); long share 56%. Raw: long 6.54%, short -4.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.09% | 0.36 | 0.23 |
| mid | 24% | 0.57% | 0.17 | 0.25 |
| high | 29% | 0.69% | 0.30 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NTLS@2006-02-09 | NTLS | 0.541% | 23.1% | 151 |
| RLGY@2012-10-11 | RLGY | 0.454% | 19.4% | 1557 |
| MTSC@2004-01-02 |  | -0.305% | -13.0% | 1744 |
| GVA@2004-01-02 | GVA | 0.299% | 12.8% | 1913 |
| GNC@2011-04-01 | GNC | -0.293% | -12.5% | 906 |
| RES@2004-01-02 | RES | 0.221% | 9.4% | 1389 |
| CWH@2016-10-07 | CWH | -0.214% | -9.1% | 1070 |
| GPRE@2006-03-15 | GPRE | -0.204% | -8.7% | 1640 |
| RAVN@2004-01-02 |  | -0.195% | -8.3% | 1892 |
| BID@2004-01-02 |  | -0.194% | -8.3% | 1368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.12335 | 24.7% | -3.0497% | -13.0% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.05627 | 43.0% | -2.4187% | -10.3% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.05529 | -36.5% | 2.0190% | 8.6% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.05496 | 35.3% | -1.9392% | -8.3% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.05053 | -38.2% | 1.9297% | 8.2% |  |
| 2014-12-02 | NTLS@2006-02-09 | NTLS | -0.03995 | -45.1% | 1.8006% | 7.7% |  |
| 2020-03-19 | RLGY@2012-10-11 | RLGY | -0.05411 | 32.3% | -1.7486% | -7.5% |  |
| 2020-12-09 | MTSC@2004-01-02 | MTSC | -0.03355 | 51.8% | -1.7393% | -7.4% |  |
| 2020-03-18 | RLGY@2012-10-11 | RLGY | -0.04789 | -35.3% | 1.6911% | 7.2% |  |
| 2017-11-07 | KIND@2004-01-02 | KND | -0.04069 | 40.0% | -1.6278% | -7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.34 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **75,966**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
