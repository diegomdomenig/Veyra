# r2_ma26_aday_beta_spread__e

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: the slope of the residual e (market and SIC2 industry removed, 252-session fit through s-1) on the market, A-days minus other sessions, 750-session window.

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.54 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.46 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -84% / 12% / -41% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 0.87 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.10 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / -0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.38 |
| best-gross half-life | 20 | 2 |
| Sharpe, gross, unsmoothed | 0.33 | 0.12 |
| residual Sharpe after momentum and reversal | 0.54 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.38 |
| rank IC x 100 | 0.14 | -0.00 |
| IC t-stat | 0.87 | -0.02 |
| P&L t-stat, gross, unsmoothed | 1.10 | 0.40 |
| Sharpe, gross, best-net half-life | 0.46 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.05 |
| best-net half-life | 20 | 10 |
| style R² | 0.10 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.46 | **0.54** | 0.01 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.33 | 0.36 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.00 | -0.09 | -0.01 | 0.07 | -0.23 | 0.04 | 0.10 | 0.01 | 0.01 | -0.01 | -0.03 | -0.06 | -0.08 | -0.12 | 0.10 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.04 | 0.33 | -2.85% | 2.98% | 23.6% |
| 2 | -1.91 | 0.42 | -1.91% | 2.19% | 17.3% |
| 5 | -0.66 | 0.36 | -0.80% | 1.01% | 8.0% |
| 10 | 0.04 | 0.46 | 0.04% | 0.26% | 2.0% |
| 20 | 0.05 | 0.46 | 0.06% | 0.24% | 1.9% |
| 40 | 0.02 | 0.43 | 0.03% | 0.23% | 1.9% |
| 60 | 0.03 | 0.43 | 0.04% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.35 | 0.19 | 0.14 | 0.20 | 0.27 | 0.03 | 0.25 | -0.09 | 0.14 | -0.02 | 0.36 | 0.66 | 0.29 | 0.19 | 0.11 | 0.24 | 0.30 | -0.10 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.61 | 0.16 | 0.80 | -5.96 | 0.61 | 0.16 |
| 2013 | 0.40 | -0.34 | -0.87 | 0.27 | -6.85 | -0.34 | -0.87 |
| 2014 | -0.07 | 0.78 | 0.24 | 0.16 | -6.15 | 0.78 | 0.24 |
| 2015 | -0.64 | 1.09 | 0.58 | -1.31 | -6.43 | 1.09 | 0.58 |
| 2016 | -0.14 | -0.25 | -0.66 | 0.01 | -4.48 | -0.25 | -0.66 |
| 2017 | 0.36 | -0.25 | -0.72 | 0.81 | -5.13 | -0.25 | -0.72 |
| 2018 | 0.20 | 1.91 | 1.51 | 0.80 | -6.32 | 1.91 | 1.51 |
| 2019 | 0.78 | 0.73 | 0.28 | 1.19 | -5.98 | 0.73 | 0.28 |
| 2020 | 0.46 | 0.42 | 0.09 | 0.91 | -2.45 | 0.42 | 0.09 |
| 2021 | 0.08 | 0.10 | -0.24 | -0.29 | -5.03 | 0.10 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.46

- Top 1% of name-days: -84% of the gross P&L (12% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.54% against 0.55%).
- Against the market: long side 0.81% a year (Sharpe 0.65), short side -0.26% (Sharpe -0.25; positive = its names lagged the market); long share 148%. Raw: long 8.69%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 120% | 0.66% | 0.72 | 0.31 |
| mid | -64% | -0.35% | -0.35 | 0.32 |
| high | 44% | 0.24% | 0.32 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALGN@2004-01-02 | ALGN | -0.047% | -8.6% | 2517 |
| PLUG@2004-01-02 | PLUG | -0.044% | -8.0% | 379 |
| NVAX@2004-01-02 | NVAX | -0.044% | -8.0% | 974 |
| POOL@2004-01-02 | POOL | 0.035% | 6.4% | 2517 |
| TDG@2006-03-15 | TDG | 0.034% | 6.3% | 2517 |
| BYD@2004-01-02 | BYD | -0.034% | -6.2% | 2517 |
| ISIS@2004-01-02 | IONS | -0.033% | -6.0% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.032% | -5.8% | 2174 |
| SNPS@2004-01-02 | SNPS | -0.031% | -5.7% | 2517 |
| MPWR@2004-11-19 | MPWR | -0.031% | -5.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00057 | 230.9% | 0.1312% | 2.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00102 | 114.4% | -0.1169% | -2.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00168 | -64.1% | -0.1080% | -2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 130.4% | 0.1036% | 1.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00078 | 130.0% | 0.1018% | 1.9% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00147 | 64.9% | -0.0953% | -1.7% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.00249 | -38.2% | 0.0952% | 1.7% |  |
| 2019-06-17 | BID@2004-01-02 | BID | -0.00162 | 58.6% | -0.0950% | -1.7% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.00252 | -36.5% | 0.0922% | 1.7% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00254 | 35.9% | -0.0912% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: 46% of the gross P&L (11% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.15% against 0.15%).
- Against the market: long side -0.01% a year (Sharpe -0.02), short side 0.16% (Sharpe 0.42; positive = its names lagged the market); long share -5%. Raw: long 2.08%, short -1.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | 0.18% | 0.57 | 0.04 |
| mid | 35% | 0.05% | 0.18 | 0.04 |
| high | -51% | -0.08% | -0.29 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | -0.015% | -9.9% | 253 |
| OXY@2004-01-02 | OXY | 0.015% | 9.6% | 310 |
| EGY@2004-07-21 | EGY | 0.014% | 9.0% | 95 |
| SNCR@2006-06-15 | SNCR | -0.012% | -7.5% | 199 |
| KBH@2004-01-02 | KBH | 0.010% | 6.7% | 310 |
| CWEI@2004-01-02 | CWEI | -0.010% | -6.7% | 165 |
| GME@2004-01-02 | GME | -0.010% | -6.4% | 284 |
| MSG@2010-02-10 |  | -0.010% | -6.4% | 258 |
| RCII@2004-01-02 | RCII | -0.010% | -6.3% | 310 |
| LXU@2004-01-02 | LXU | 0.009% | 5.9% | 195 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00137 | 51.7% | 0.0710% | 4.6% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00099 | 61.9% | -0.0615% | -4.0% |  |
| 2015-08-07 | LXU@2004-01-02 | LXU | -0.00171 | -34.4% | 0.0590% | 3.8% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00161 | 35.9% | -0.0578% | -3.7% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00092 | 62.5% | -0.0573% | -3.7% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00125 | -42.8% | 0.0536% | 3.5% |  |
| 2021-12-10 | EVBG@2016-09-16 | EVBG | -0.00115 | -45.4% | 0.0523% | 3.4% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00110 | 46.3% | 0.0508% | 3.3% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00085 | 59.0% | -0.0504% | -3.3% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00096 | 50.1% | 0.0482% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.15 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **63,562**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
