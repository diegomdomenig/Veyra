# r2_sh26_svr_deretailed_proxy__1530_vola125_ctrl

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; Control: as __1530_vola_ctrl (SH9's a, both sides), volume at least 1.25 times normal (the SH9-equivalent of __1530_vol125_noret).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **3.00** |
| Sharpe, gross, unsmoothed | 3.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.92 / 2.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 3.14 / 3.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 23% / -2% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 4.17 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 72% |
| event IC (scored names only), mean / t-stat | 0.0090 / 8.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 8.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.29 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 8.1% |
| cost-model cost a year | 2.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 3.00 | 3.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 3.00 | 3.00 |
| residual Sharpe after momentum and reversal | 2.92 | 2.95 |
| Sharpe, gross, returns clipped at ±30% | 3.14 | 3.12 |
| rank IC x 100 | 0.39 | 0.47 |
| IC t-stat | 4.17 | 5.60 |
| P&L t-stat, gross, unsmoothed | 8.73 | 8.94 |
| Sharpe, gross, best-net half-life | 0.85 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 3.00 | **2.92** | -0.00 | 0.07 | 0.02 |
| unsmoothed (h0) | 3.00 | 2.92 | -0.00 | 0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.18 | -0.18 | 0.00 | 0.04 | -0.10 | -0.10 | -0.27 | -0.00 | 0.16 | -0.03 | 0.04 | 0.06 | 0.09 | -0.02 | 0.19 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.29 | 3.00 | -12.07% | 17.56% | 139.4% |
| 2 | -2.60 | 2.01 | -3.97% | 6.79% | 53.9% |
| 5 | -1.45 | 1.39 | -2.05% | 3.78% | 30.0% |
| 10 | -0.88 | 1.10 | -1.20% | 2.45% | 19.5% |
| 20 | -0.53 | 0.89 | -0.72% | 1.67% | 13.2% |
| 40 | -0.22 | 0.83 | -0.31% | 1.20% | 9.5% |
| 60 | -0.06 | 0.85 | -0.09% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.11 | 0.04 | 0.16 | -0.05 | 0.08 | -0.01 | 0.05 | -0.05 | -0.14 | 0.05 | -0.11 | 0.13 | 0.06 | -0.06 | 0.09 | -0.03 | 0.03 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 6.06 | -5.31 | 6.06 | -5.31 | 3.66 | 2.45 |
| 2013 | 0.59 | 3.80 | -7.83 | 3.80 | -7.83 | 1.30 | 0.02 |
| 2014 | 0.77 | 4.61 | -6.13 | 4.61 | -6.13 | 3.91 | 2.63 |
| 2015 | 0.70 | 4.64 | -4.63 | 4.64 | -4.63 | 1.23 | 0.13 |
| 2016 | 0.10 | 4.56 | -4.87 | 4.56 | -4.87 | 1.77 | 0.75 |
| 2017 | 0.40 | 3.62 | -6.42 | 3.62 | -6.42 | 0.97 | -0.29 |
| 2018 | 0.34 | 0.80 | -10.39 | 0.80 | -10.39 | 0.50 | -0.60 |
| 2019 | 0.55 | 2.67 | -6.43 | 2.67 | -6.43 | 0.64 | -0.28 |
| 2020 | 0.64 | 2.11 | -4.43 | 2.11 | -4.43 | -0.88 | -1.41 |
| 2021 | -0.28 | -0.84 | -8.89 | -0.84 | -8.89 | -0.72 | -1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 3.00

- Top 1% of name-days: 58% of the gross P&L (23% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 3.14 (return a year 5.77% against 5.75%).
- Against the market: long side 4.03% a year (Sharpe 2.50), short side 1.72% (Sharpe 1.15; positive = its names lagged the market); long share 70%. Raw: long 11.91%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 1.54% | 1.24 | 0.35 |
| mid | 52% | 2.99% | 2.48 | 0.34 |
| high | 21% | 1.22% | 1.20 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.068% | -1.2% | 2176 |
| TGI@2004-01-02 | TGI | -0.066% | -1.1% | 2517 |
| INCY@2004-01-02 | INCY | -0.061% | -1.1% | 2517 |
| ISIS@2004-01-02 | IONS | 0.057% | 1.0% | 2515 |
| STRP@2013-08-01 |  | -0.056% | -1.0% | 560 |
| MSTR@2004-01-02 | MSTR | 0.055% | 0.9% | 2478 |
| GSM@2009-07-30 | GSM | 0.053% | 0.9% | 1742 |
| MLNX@2007-02-08 |  | 0.051% | 0.9% | 2093 |
| MGNX@2013-10-10 | MGNX | -0.046% | -0.8% | 1742 |
| YELL@2004-01-02 | YRCW | -0.046% | -0.8% | 1386 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00424 | 151.2% | -0.6412% | -1.1% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.00658 | -57.4% | 0.3776% | 0.7% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | -0.01947 | -16.0% | 0.3124% | 0.5% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00345 | 86.9% | 0.3000% | 0.5% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.01110 | 26.4% | 0.2926% | 0.5% |  |
| 2018-11-26 | OSTK@2004-01-02 | OSTK | 0.01798 | -16.1% | -0.2896% | -0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00289 | 99.8% | 0.2881% | 0.5% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.00923 | -27.8% | 0.2564% | 0.4% |  |
| 2015-12-28 | MVSN@2004-01-02 | ROVI | -0.02163 | 11.7% | -0.2523% | -0.4% |  |
| 2015-06-15 | TRAK@2005-12-13 | TRAK | 0.00419 | 58.0% | 0.2432% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.62 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **66,005**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
