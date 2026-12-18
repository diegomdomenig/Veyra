# r2_sh26_svr_deretailed_proxy__1530_vol_noret

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; as __1530_vol, dsv from the regression on no return terms.

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.41** |
| Sharpe, gross, unsmoothed | 2.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.34 / 2.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.62 / 2.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 28% / -1% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.83 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0111 / 8.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 7.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.19 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -1.39 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 7.9% |
| cost-model cost a year | 2.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.41 | 2.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.41 | 2.33 |
| residual Sharpe after momentum and reversal | 2.34 | 2.28 |
| Sharpe, gross, returns clipped at ±30% | 2.62 | 2.53 |
| rank IC x 100 | 0.20 | 0.23 |
| IC t-stat | 1.83 | 2.26 |
| P&L t-stat, gross, unsmoothed | 7.05 | 6.88 |
| Sharpe, gross, best-net half-life | 0.54 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.41 | **2.34** | -0.00 | 0.07 | 0.01 |
| unsmoothed (h0) | 2.41 | 2.34 | -0.00 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.12 | -0.12 | 0.03 | 0.04 | -0.10 | -0.02 | -0.22 | 0.04 | 0.08 | -0.07 | 0.02 | 0.02 | 0.04 | 0.03 | 0.12 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.19 | 2.41 | -12.73% | 18.39% | 145.9% |
| 2 | -2.40 | 1.58 | -4.39% | 7.03% | 55.8% |
| 5 | -1.40 | 1.12 | -2.26% | 3.82% | 30.3% |
| 10 | -0.93 | 0.84 | -1.41% | 2.43% | 19.3% |
| 20 | -0.64 | 0.64 | -0.94% | 1.63% | 12.9% |
| 40 | -0.41 | 0.53 | -0.62% | 1.17% | 9.3% |
| 60 | -0.26 | 0.54 | -0.40% | 1.00% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | -0.03 | 0.12 | 0.00 | -0.01 | 0.03 | 0.07 | -0.03 | -0.11 | 0.05 | 0.01 | -0.11 | 0.13 | -0.08 | 0.10 | -0.01 | -0.07 | -0.03 | 0.03 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 4.99 | -4.35 | 4.99 | -4.35 | 1.93 | 0.87 |
| 2013 | 0.46 | 2.79 | -6.55 | 2.79 | -6.55 | 0.38 | -0.61 |
| 2014 | 0.45 | 3.11 | -5.85 | 3.11 | -5.85 | 2.93 | 1.82 |
| 2015 | 0.62 | 4.06 | -3.73 | 4.06 | -3.73 | 0.91 | -0.07 |
| 2016 | 0.02 | 3.17 | -4.60 | 3.17 | -4.60 | 0.96 | -0.01 |
| 2017 | 0.47 | 3.19 | -4.48 | 3.19 | -4.48 | 1.38 | 0.24 |
| 2018 | 0.46 | 2.46 | -6.15 | 2.46 | -6.15 | 1.25 | 0.21 |
| 2019 | -0.35 | 1.93 | -5.41 | 1.93 | -5.41 | 0.22 | -0.53 |
| 2020 | 0.38 | 1.64 | -3.95 | 1.64 | -3.95 | -0.46 | -0.93 |
| 2021 | -0.83 | -1.34 | -7.82 | -1.34 | -7.82 | -1.05 | -1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.41

- Top 1% of name-days: 59% of the gross P&L (28% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 2.62 (return a year 6.10% against 5.90%).
- Against the market: long side 4.31% a year (Sharpe 2.14), short side 1.59% (Sharpe 0.76; positive = its names lagged the market); long share 73%. Raw: long 12.19%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 1.66% | 1.03 | 0.36 |
| mid | 46% | 2.71% | 1.73 | 0.34 |
| high | 26% | 1.54% | 1.18 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.103% | -1.7% | 527 |
| OSTK@2004-01-02 | OSTK | -0.098% | -1.7% | 2110 |
| GSM@2009-07-30 | GSM | 0.078% | 1.3% | 1742 |
| MLNX@2007-02-08 |  | 0.073% | 1.2% | 2093 |
| TGI@2004-01-02 | TGI | -0.069% | -1.2% | 2517 |
| CONN@2004-01-02 | CONN | 0.069% | 1.2% | 1937 |
| IMGN@2004-01-02 | IMGN | 0.067% | 1.1% | 1474 |
| FLXN@2014-02-12 |  | -0.066% | -1.1% | 1198 |
| GCO@2004-01-02 | GCO | -0.064% | -1.1% | 2516 |
| MSTR@2004-01-02 | MSTR | 0.063% | 1.1% | 2478 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00692 | 151.2% | -1.0467% | -1.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00561 | 92.4% | -0.5187% | -0.9% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | -0.03148 | -16.0% | 0.5052% | 0.9% |  |
| 2015-12-28 | MVSN@2004-01-02 | ROVI | -0.04223 | 11.7% | -0.4926% | -0.8% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.01749 | -27.8% | 0.4861% | 0.8% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.00967 | -49.5% | 0.4783% | 0.8% |  |
| 2019-12-26 | RAD@2004-01-02 | RAD | 0.02478 | 18.9% | 0.4683% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00272 | 170.8% | -0.4645% | -0.8% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.01737 | 26.4% | 0.4580% | 0.8% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00556 | 80.4% | -0.4470% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.37 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **64,948**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
