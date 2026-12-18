# r2_sh26_svr_deretailed_proxy__1530_vol_adev

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; as __1530_vol on a ⟂ the day's deviations of the proxies from the stock's own normal (__adev's split).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.42** |
| Sharpe, gross, unsmoothed | 2.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.37 / 2.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.63 / 2.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 28% / 1% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 2.02 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0108 / 7.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 7.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.09 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -1.47 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.42 | 2.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.42 | 2.42 |
| residual Sharpe after momentum and reversal | 2.37 | 2.39 |
| Sharpe, gross, returns clipped at ±30% | 2.63 | 2.62 |
| rank IC x 100 | 0.22 | 0.29 |
| IC t-stat | 2.02 | 2.91 |
| P&L t-stat, gross, unsmoothed | 7.21 | 7.32 |
| Sharpe, gross, best-net half-life | 0.52 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.42 | **2.37** | -0.01 | 0.05 | 0.01 |
| unsmoothed (h0) | 2.42 | 2.37 | -0.01 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.10 | -0.11 | -0.01 | 0.04 | -0.07 | -0.11 | -0.21 | -0.02 | 0.06 | -0.03 | 0.05 | 0.04 | 0.07 | -0.00 | 0.11 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.09 | 2.42 | -12.68% | 18.44% | 146.4% |
| 2 | -2.40 | 1.59 | -4.39% | 7.05% | 56.0% |
| 5 | -1.41 | 1.13 | -2.26% | 3.83% | 30.4% |
| 10 | -0.97 | 0.84 | -1.43% | 2.43% | 19.3% |
| 20 | -0.70 | 0.62 | -0.98% | 1.61% | 12.8% |
| 40 | -0.47 | 0.52 | -0.65% | 1.14% | 9.1% |
| 60 | -0.33 | 0.52 | -0.47% | 0.96% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | -0.01 | 0.09 | 0.04 | -0.07 | 0.03 | -0.01 | -0.06 | -0.11 | -0.01 | -0.06 | -0.14 | 0.15 | -0.09 | 0.10 | -0.07 | -0.05 | -0.02 | 0.04 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 4.78 | -4.48 | 4.78 | -4.48 | 1.98 | 0.88 |
| 2013 | 0.31 | 2.73 | -6.77 | 2.73 | -6.77 | 0.45 | -0.66 |
| 2014 | 0.59 | 3.80 | -5.45 | 3.80 | -5.45 | 2.49 | 1.22 |
| 2015 | 0.66 | 3.95 | -4.14 | 3.95 | -4.14 | 0.96 | -0.05 |
| 2016 | 0.11 | 2.95 | -4.76 | 2.95 | -4.76 | 0.64 | -0.37 |
| 2017 | 0.36 | 3.23 | -4.25 | 3.23 | -4.25 | 1.27 | 0.20 |
| 2018 | 0.57 | 2.69 | -5.89 | 2.69 | -5.89 | 0.77 | -0.25 |
| 2019 | -0.26 | 1.83 | -5.28 | 1.83 | -5.28 | 0.23 | -0.52 |
| 2020 | 0.47 | 1.85 | -3.68 | 1.85 | -3.68 | -0.33 | -0.84 |
| 2021 | -0.75 | -1.29 | -7.33 | -1.29 | -7.33 | -0.93 | -1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.42

- Top 1% of name-days: 66% of the gross P&L (28% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 2.63 (return a year 6.20% against 6.02%).
- Against the market: long side 4.40% a year (Sharpe 2.15), short side 1.61% (Sharpe 0.77; positive = its names lagged the market); long share 73%. Raw: long 12.29%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.79% | 1.11 | 0.35 |
| mid | 45% | 2.70% | 1.70 | 0.34 |
| high | 25% | 1.53% | 1.13 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.106% | -1.8% | 559 |
| OSTK@2004-01-02 | OSTK | -0.103% | -1.7% | 2173 |
| GSM@2009-07-30 | GSM | 0.076% | 1.3% | 1742 |
| MLNX@2007-02-08 |  | 0.075% | 1.3% | 2093 |
| GEB@2004-01-02 | INO | 0.074% | 1.2% | 1303 |
| CONN@2004-01-02 | CONN | 0.073% | 1.2% | 1969 |
| GCO@2004-01-02 | GCO | -0.072% | -1.2% | 2516 |
| OLG@2004-01-02 | BRS | 0.067% | 1.1% | 1739 |
| AMC@2013-12-18 | AMC | -0.065% | -1.1% | 1489 |
| UNFI@2004-01-02 | UNFI | 0.065% | 1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00703 | 151.2% | -1.0637% | -1.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00547 | 92.4% | -0.5052% | -0.8% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | -0.03070 | -16.0% | 0.4926% | 0.8% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00857 | 57.0% | -0.4883% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00285 | 170.8% | -0.4862% | -0.8% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.01724 | -27.8% | 0.4790% | 0.8% |  |
| 2015-12-28 | MVSN@2004-01-02 | ROVI | -0.03949 | 11.7% | -0.4606% | -0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00615 | 74.6% | -0.4587% | -0.8% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.01719 | 26.4% | 0.4532% | 0.8% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.00890 | -49.5% | 0.4402% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.40 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **65,452**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
