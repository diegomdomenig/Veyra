# r2_sh26_svr_deretailed_proxy__1530_vola125_large_ctrl

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; Control: __1530_vola125_ctrl in the more liquid half only (gated).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.90** |
| Sharpe, gross, unsmoothed | 1.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.80 / 1.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.93 / 1.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 22% / 6% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | 0.0092 / 6.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.51 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 7.7% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.90 | 1.94 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.90 | 1.94 |
| residual Sharpe after momentum and reversal | 1.80 | 1.87 |
| Sharpe, gross, returns clipped at ±30% | 1.93 | 1.97 |
| rank IC x 100 | 0.12 | 0.10 |
| IC t-stat | 1.34 | 1.12 |
| P&L t-stat, gross, unsmoothed | 6.10 | 6.39 |
| Sharpe, gross, best-net half-life | 0.30 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.90 | **1.80** | -0.01 | 0.12 | 0.03 |
| unsmoothed (h0) | 1.90 | 1.80 | -0.01 | 0.12 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.17 | -0.21 | -0.02 | 0.05 | -0.15 | -0.11 | -0.21 | 0.01 | 0.14 | -0.02 | 0.07 | 0.07 | 0.08 | -0.03 | 0.17 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.51 | 1.90 | -13.07% | 17.33% | 137.5% |
| 2 | -2.55 | 1.15 | -4.83% | 6.76% | 53.7% |
| 5 | -1.61 | 0.74 | -2.76% | 3.77% | 29.9% |
| 10 | -1.14 | 0.49 | -1.88% | 2.44% | 19.4% |
| 20 | -0.86 | 0.30 | -1.40% | 1.64% | 13.0% |
| 40 | -0.60 | 0.26 | -0.99% | 1.16% | 9.2% |
| 60 | -0.44 | 0.30 | -0.73% | 0.98% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.05 | 0.09 | 0.02 | -0.00 | 0.19 | 0.05 | 0.09 | 0.04 | -0.11 | 0.07 | -0.08 | 0.02 | -0.07 | -0.01 | -0.09 | -0.15 | -0.04 | -0.07 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 3.45 | -5.43 | 3.45 | -5.43 | 1.95 | 1.00 |
| 2013 | 0.47 | 1.51 | -7.55 | 1.51 | -7.55 | 0.90 | -0.04 |
| 2014 | 0.48 | 3.83 | -4.78 | 3.83 | -4.78 | 1.31 | 0.36 |
| 2015 | 0.40 | 4.25 | -4.41 | 4.25 | -4.41 | 0.71 | -0.15 |
| 2016 | -0.35 | 2.62 | -4.86 | 2.62 | -4.86 | 1.09 | 0.24 |
| 2017 | 0.22 | 2.17 | -5.84 | 2.17 | -5.84 | 0.37 | -0.68 |
| 2018 | 0.12 | 0.27 | -7.13 | 0.27 | -7.13 | -0.35 | -1.33 |
| 2019 | -0.09 | 0.50 | -6.94 | 0.50 | -6.94 | -0.08 | -0.86 |
| 2020 | 0.06 | 1.78 | -3.50 | 1.78 | -3.50 | -1.03 | -1.47 |
| 2021 | -0.16 | 0.05 | -6.17 | 0.05 | -6.17 | -0.07 | -0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.90

- Top 1% of name-days: 60% of the gross P&L (22% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.93 (return a year 4.49% against 4.51%).
- Against the market: long side 2.78% a year (Sharpe 1.11), short side 1.73% (Sharpe 0.70; positive = its names lagged the market); long share 62%. Raw: long 10.67%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.08 | 0.00 |
| mid | 53% | 2.40% | 1.46 | 0.36 |
| high | 47% | 2.12% | 1.09 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.125% | -2.8% | 903 |
| INCY@2004-01-02 | INCY | -0.111% | -2.5% | 2517 |
| ISIS@2004-01-02 | IONS | 0.095% | 2.1% | 2228 |
| CIEN@2004-01-02 | CIEN | 0.091% | 2.0% | 2517 |
| RIMM@2004-01-02 | BB | 0.090% | 2.0% | 2272 |
| GLNG@2004-01-02 | GLNG | 0.083% | 1.8% | 1559 |
| TCK@2006-06-29 | TECK | 0.079% | 1.7% | 2432 |
| OAS@2010-06-17 | OAS | -0.077% | -1.7% | 1907 |
| SQ@2015-11-19 | SQ | 0.077% | 1.7% | 1278 |
| SM@2004-01-02 | SM | 0.076% | 1.7% | 2287 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-27 | SQ@2015-11-19 | SQ | -0.05007 | -16.0% | 0.8034% | 1.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00586 | 99.8% | 0.5851% | 1.3% |  |
| 2018-11-26 | OSTK@2004-01-02 | OSTK | 0.03495 | -16.1% | -0.5627% | -1.2% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.01783 | -27.8% | 0.4954% | 1.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00505 | -86.4% | 0.4364% | 1.0% | yes |
| 2021-09-13 | MWK@2019-06-12 | ATER | 0.00748 | 52.4% | 0.3916% | 0.9% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00612 | 62.1% | -0.3803% | -0.8% |  |
| 2019-12-02 | ARWR@2004-09-03 | ARWR | 0.02751 | -13.3% | -0.3647% | -0.8% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.00939 | 38.3% | -0.3600% | -0.8% |  |
| 2020-11-30 | ARCT@2017-11-16 | ARCT | 0.01723 | 20.7% | 0.3573% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.27 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **66,285**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
