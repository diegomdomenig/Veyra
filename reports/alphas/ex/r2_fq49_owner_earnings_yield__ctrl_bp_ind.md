# r2_fq49_owner_earnings_yield__ctrl_bp_ind

Control: book-to-price within industry, ind(equity / market cap); ex-financials.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.10 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.09 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 12% / 76% |
| rank IC (1 session ahead), mean | -0.0044 |
| IC information ratio, annualised | -0.90 |
| IC t-stat (Newey-West, 10 lags) | -2.76 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0044 / -2.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.40 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -1.14% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / -0.48% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | 0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.13 | 0.06 |
| residual Sharpe after momentum and reversal | 0.10 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | 0.07 |
| rank IC x 100 | -0.44 | -0.54 |
| IC t-stat | -2.76 | -2.70 |
| P&L t-stat, gross, unsmoothed | -0.40 | 0.19 |
| Sharpe, gross, best-net half-life | -0.13 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.10 |
| best-net half-life | 0 | 0 |
| style R² | 0.82 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.13 | **0.10** | -0.54 | 0.09 | 0.59 |
| unsmoothed (h0) | -0.13 | 0.10 | -0.54 | 0.09 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.19 | -0.29 | -0.04 | 0.09 | -0.11 | -0.70 | -0.10 | -0.49 | -0.05 | 0.42 | 0.63 | 0.47 | 0.38 | -0.37 | 0.82 | -1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | -0.13 | -1.14% | 0.46% | 3.6% |
| 2 | -0.37 | -0.19 | -1.19% | 0.32% | 2.5% |
| 5 | -0.41 | -0.24 | -1.31% | 0.29% | 2.3% |
| 10 | -0.43 | -0.27 | -1.39% | 0.28% | 2.2% |
| 20 | -0.45 | -0.29 | -1.44% | 0.27% | 2.1% |
| 40 | -0.47 | -0.31 | -1.47% | 0.27% | 2.1% |
| 60 | -0.48 | -0.31 | -1.48% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.44 | -0.44 | -0.45 | -0.47 | -0.47 | -0.47 | -0.47 | -0.47 | -0.48 | -0.47 | -0.47 | -0.47 | -0.48 | -0.48 | -0.48 | -0.49 | -0.49 | -0.50 | -0.50 | -0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.39 | 0.07 | 0.39 | 0.07 | 0.39 | 0.07 |
| 2013 | 0.01 | -0.10 | -0.44 | -0.10 | -0.44 | -0.10 | -0.44 |
| 2014 | -0.09 | -0.16 | -0.47 | -0.16 | -0.47 | -0.16 | -0.47 |
| 2015 | -1.17 | -0.94 | -1.14 | -0.94 | -1.14 | -0.94 | -1.14 |
| 2016 | 0.49 | 1.52 | 1.28 | 1.52 | 1.28 | 1.52 | 1.28 |
| 2017 | -0.92 | -1.98 | -2.26 | -1.98 | -2.26 | -1.98 | -2.26 |
| 2018 | -1.00 | -1.30 | -1.55 | -1.30 | -1.55 | -1.30 | -1.55 |
| 2019 | -0.55 | 0.13 | -0.07 | 0.13 | -0.07 | 0.13 | -0.07 |
| 2020 | -1.04 | -0.53 | -0.68 | -0.53 | -0.68 | -0.53 | -0.68 |
| 2021 | 0.02 | 1.32 | 1.12 | 1.32 | 1.12 | 1.32 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.13

- Top 1% of name-days: -26% of the gross P&L (12% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.30% against -0.43%).
- Against the market: long side 0.05% a year (Sharpe 0.02), short side -0.48% (Sharpe -0.27; positive = its names lagged the market); long share -11%. Raw: long 7.93%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -243% | 1.06% | 0.72 | 0.31 |
| mid | 179% | -0.78% | -0.48 | 0.34 |
| high | 164% | -0.71% | -0.57 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.072% | 16.7% | 2517 |
| STRP@2013-08-01 |  | -0.064% | 14.7% | 565 |
| CD@2004-01-02 | CAR | -0.053% | 12.1% | 2517 |
| IMMU@2004-01-02 |  | -0.049% | 11.4% | 921 |
| UBNT@2011-10-14 | UI | -0.049% | 11.3% | 2307 |
| MU@2004-01-02 | MU | 0.049% | -11.3% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.046% | 10.6% | 2479 |
| W@2014-10-02 | W | -0.044% | 10.2% | 1574 |
| WLL@2004-01-02 | WLL | -0.043% | 9.9% | 2077 |
| KMRT@2004-01-02 | SHLD | 0.043% | -9.9% | 1490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00095 | 281.1% | -0.2673% | 6.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00141 | 168.1% | -0.2372% | 5.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00152 | 151.2% | -0.2306% | 5.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00092 | 199.7% | -0.1829% | 4.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00170 | 84.4% | -0.1438% | 3.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00142 | 92.5% | -0.1312% | 3.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00116 | 108.0% | -0.1255% | 2.9% |  |
| 2020-03-17 | DBD@2004-01-02 | DBD | -0.00252 | 49.4% | -0.1245% | 2.9% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00145 | 85.2% | -0.1237% | 2.9% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00195 | 62.4% | -0.1216% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.43 | -0.67 |

## Trials

Trials in this window, every evaluation counted: **57,458**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
