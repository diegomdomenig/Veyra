# r2_sh26_svr_deretailed_proxy__1530_vol125_noret_large

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; __1530_vol125_noret in the more liquid half only (gated).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.74** |
| Sharpe, gross, unsmoothed | 1.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.63 / 1.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.77 / 1.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 23% / 4% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.27 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | 0.0092 / 5.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.54 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 7.7% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / -0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.74 | 1.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.74 | 1.61 |
| residual Sharpe after momentum and reversal | 1.63 | 1.56 |
| Sharpe, gross, returns clipped at ±30% | 1.77 | 1.64 |
| rank IC x 100 | 0.11 | 0.15 |
| IC t-stat | 1.27 | 1.67 |
| P&L t-stat, gross, unsmoothed | 5.42 | 5.17 |
| Sharpe, gross, best-net half-life | 0.15 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.74 | **1.63** | 0.01 | 0.10 | 0.03 |
| unsmoothed (h0) | 1.74 | 1.63 | 0.01 | 0.10 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | -0.13 | 0.01 | 0.03 | -0.14 | 0.03 | -0.24 | 0.07 | 0.10 | -0.09 | 0.02 | 0.00 | 0.03 | 0.06 | 0.15 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.54 | 1.74 | -13.50% | 17.48% | 138.7% |
| 2 | -2.70 | 0.98 | -5.19% | 6.82% | 54.1% |
| 5 | -1.72 | 0.64 | -2.95% | 3.80% | 30.1% |
| 10 | -1.23 | 0.42 | -2.01% | 2.45% | 19.5% |
| 20 | -0.97 | 0.22 | -1.55% | 1.64% | 13.0% |
| 40 | -0.74 | 0.14 | -1.19% | 1.16% | 9.2% |
| 60 | -0.60 | 0.15 | -0.98% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | -0.11 | 0.13 | -0.06 | 0.06 | 0.19 | 0.09 | 0.08 | 0.02 | 0.00 | 0.05 | -0.06 | -0.07 | -0.21 | 0.04 | -0.03 | -0.09 | -0.04 | -0.08 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 3.54 | -4.90 | 3.54 | -4.90 | 1.28 | 0.28 |
| 2013 | 0.37 | 1.86 | -6.87 | 1.86 | -6.87 | 0.03 | -0.98 |
| 2014 | 0.24 | 3.26 | -5.41 | 3.26 | -5.41 | 0.86 | -0.11 |
| 2015 | 0.35 | 3.77 | -4.76 | 3.77 | -4.76 | 0.51 | -0.41 |
| 2016 | -0.26 | 1.96 | -5.38 | 1.96 | -5.38 | 0.36 | -0.49 |
| 2017 | 0.58 | 1.94 | -6.22 | 1.94 | -6.22 | 0.71 | -0.28 |
| 2018 | -0.28 | 0.18 | -7.20 | 0.18 | -7.20 | -0.54 | -1.54 |
| 2019 | -0.17 | -0.12 | -6.64 | -0.12 | -6.64 | -0.24 | -1.02 |
| 2020 | 0.32 | 2.42 | -2.99 | 2.42 | -2.99 | -0.49 | -0.91 |
| 2021 | -0.19 | -0.19 | -6.43 | -0.19 | -6.43 | -0.01 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.74

- Top 1% of name-days: 51% of the gross P&L (23% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.77 (return a year 4.22% against 4.23%).
- Against the market: long side 2.51% a year (Sharpe 1.01), short side 1.71% (Sharpe 0.68; positive = its names lagged the market); long share 59%. Raw: long 10.40%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.22 | 0.00 |
| mid | 44% | 1.85% | 1.06 | 0.35 |
| high | 56% | 2.38% | 1.20 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.148% | -3.5% | 839 |
| RAD@2004-01-02 | RAD | 0.114% | 2.7% | 1149 |
| ISIS@2004-01-02 | IONS | 0.114% | 2.7% | 2228 |
| INCY@2004-01-02 | INCY | -0.113% | -2.7% | 2517 |
| CIEN@2004-01-02 | CIEN | 0.098% | 2.3% | 2517 |
| MUR@2004-01-02 | MUR | 0.092% | 2.2% | 2517 |
| YELP@2012-03-02 | YELP | 0.087% | 2.1% | 1802 |
| OAS@2010-06-17 | OAS | -0.086% | -2.0% | 1907 |
| HP@2004-01-02 | HP | 0.083% | 2.0% | 2226 |
| TLRY@2018-07-19 | TLRY | -0.079% | -1.9% | 554 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | RAD@2004-01-02 | RAD | 0.05816 | 18.9% | 1.0990% | 2.6% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | -0.04997 | -16.0% | 0.8018% | 1.9% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.02133 | -27.8% | 0.5926% | 1.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00570 | 99.8% | 0.5684% | 1.3% |  |
| 2018-11-26 | OSTK@2004-01-02 | OSTK | 0.03481 | -16.1% | -0.5605% | -1.3% |  |
| 2012-11-26 | MBI@2004-01-02 | MBI | -0.09033 | 5.7% | -0.5186% | -1.2% |  |
| 2012-11-26 | BBY@2004-01-02 | BBY | 0.07707 | 6.7% | 0.5138% | 1.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00483 | -86.4% | 0.4168% | 1.0% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00555 | 74.6% | -0.4143% | -1.0% |  |
| 2019-12-02 | ARWR@2004-09-03 | ARWR | 0.03026 | -13.3% | -0.4012% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.22 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **66,201**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
