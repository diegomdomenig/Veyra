# r2_sh26_svr_deretailed_proxy__1530_vollow

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; 15:30: max(-Z_63(dsv) of d, 0) where today's 09:30-15:30 volume is at least 1.5 times its normal (mean log volume over t-63 .. t-1), 0 elsewhere; z transform (SH13's __1530_vollowa_ctrl on dsv).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.10** |
| Sharpe, gross, unsmoothed | 2.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.07 / 2.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.17 / 2.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 144% / 26% / 1% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0068 / 3.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.90 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 7.2% |
| cost-model cost a year | 2.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.05% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.10 | 1.94 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.10 | 1.94 |
| residual Sharpe after momentum and reversal | 2.07 | 1.95 |
| Sharpe, gross, returns clipped at ±30% | 2.17 | 2.00 |
| rank IC x 100 | 0.22 | 0.00 |
| IC t-stat | 1.57 | 0.01 |
| P&L t-stat, gross, unsmoothed | 6.00 | 5.66 |
| Sharpe, gross, best-net half-life | 0.51 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.10 | **2.07** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 2.10 | 2.07 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.17 | -0.25 | 0.09 | -0.04 | -0.05 | -0.18 | -0.16 | -0.04 | 0.42 | 0.01 | 0.07 | 0.15 | 0.15 | -0.04 | 0.30 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.90 | 2.10 | -9.31% | 14.07% | 111.6% |
| 2 | -1.66 | 1.45 | -2.98% | 5.32% | 42.2% |
| 5 | -1.02 | 0.96 | -1.70% | 3.06% | 24.3% |
| 10 | -0.76 | 0.65 | -1.25% | 2.06% | 16.3% |
| 20 | -0.55 | 0.49 | -0.90% | 1.45% | 11.5% |
| 40 | -0.33 | 0.48 | -0.54% | 1.06% | 8.4% |
| 60 | -0.20 | 0.51 | -0.32% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | -0.06 | -0.02 | -0.14 | -0.02 | 0.25 | 0.17 | 0.09 | 0.04 | -0.00 | 0.06 | -0.05 | 0.32 | -0.13 | 0.18 | 0.20 | 0.23 | -0.01 | 0.16 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 4.53 | -2.66 | 4.53 | -2.66 | 1.17 | 0.29 |
| 2013 | 0.46 | 2.54 | -5.36 | 2.54 | -5.36 | 0.08 | -0.87 |
| 2014 | 1.28 | 2.57 | -5.07 | 2.57 | -5.07 | 1.73 | 0.78 |
| 2015 | 0.96 | 3.45 | -3.10 | 3.45 | -3.10 | 0.42 | -0.30 |
| 2016 | -0.73 | 1.96 | -4.44 | 1.96 | -4.44 | 0.84 | 0.02 |
| 2017 | -0.53 | 1.97 | -5.08 | 1.97 | -5.08 | 0.47 | -0.39 |
| 2018 | -0.28 | 2.54 | -4.06 | 2.54 | -4.06 | 1.62 | 0.72 |
| 2019 | 0.41 | 3.99 | -2.08 | 3.99 | -2.08 | 0.86 | 0.12 |
| 2020 | -0.10 | -0.15 | -4.10 | -0.15 | -4.10 | -0.81 | -1.26 |
| 2021 | 0.23 | 0.40 | -4.36 | 0.40 | -4.36 | 0.44 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.10

- Top 1% of name-days: 144% of the gross P&L (26% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 2.17 (return a year 5.00% against 5.00%).
- Against the market: long side 4.98% a year (Sharpe 1.98), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 100%. Raw: long 12.87%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 2.15% | 1.49 | 0.36 |
| mid | 36% | 1.82% | 1.22 | 0.34 |
| high | 21% | 1.03% | 0.87 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.129% | -2.6% | 2109 |
| MSTR@2004-01-02 | MSTR | 0.105% | 2.1% | 2478 |
| RAD@2004-01-02 | RAD | 0.091% | 1.8% | 1421 |
| MLNX@2007-02-08 |  | 0.084% | 1.7% | 2093 |
| IMMU@2004-01-02 |  | 0.078% | 1.6% | 888 |
| CVM@2004-01-02 | CVM | -0.069% | -1.4% | 555 |
| BPA@2004-01-02 | ANIP | -0.069% | -1.4% | 1495 |
| TGI@2004-01-02 | TGI | -0.065% | -1.3% | 2517 |
| MRNA@2018-12-07 | MRNA | 0.063% | 1.3% | 492 |
| GCO@2004-01-02 | GCO | -0.062% | -1.2% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | RAD@2004-01-02 | RAD | 0.05492 | 18.9% | 1.0378% | 2.1% |  |
| 2018-11-26 | OSTK@2004-01-02 | OSTK | 0.05456 | -16.1% | -0.8785% | -1.8% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.02154 | 26.4% | 0.5677% | 1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00492 | 99.8% | 0.4908% | 1.0% |  |
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.01410 | 33.2% | 0.4682% | 0.9% |  |
| 2017-11-27 | BPA@2004-01-02 | ANIP | 0.04407 | -10.6% | -0.4658% | -0.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00442 | 103.9% | 0.4595% | 0.9% |  |
| 2019-12-02 | ARWR@2004-09-03 | ARWR | 0.03163 | -13.3% | -0.4193% | -0.8% |  |
| 2020-11-30 | ARCT@2017-11-16 | ARCT | 0.01997 | 20.7% | 0.4140% | 0.8% |  |
| 2020-11-30 | MRNA@2018-12-07 | MRNA | 0.02040 | 20.2% | 0.4130% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.19 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **64,766**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
