# r2_fq88_qmj_legs__pay

PAY leg alone: -equity issued / market cap, uncapped net payout yield (FQ58b), 3-year net payout / 3-year gross profit (variant c).

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.02 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.21 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 12% / 41% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -1.17% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / -0.85% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.22 | -0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.22 | -0.17 |
| residual Sharpe after momentum and reversal | 0.02 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.21 | -0.09 |
| rank IC x 100 | -0.01 | 0.36 |
| IC t-stat | -0.04 | 2.06 |
| P&L t-stat, gross, unsmoothed | -0.68 | -0.51 |
| Sharpe, gross, best-net half-life | -0.23 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.31 |
| best-net half-life | 2 | 2 |
| style R² | 0.73 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.22 | **0.02** | -0.37 | 0.01 | 0.42 |
| unsmoothed (h0) | -0.22 | 0.02 | -0.37 | 0.01 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.13 | -0.37 | 0.01 | 0.01 | -0.12 | -0.61 | 0.03 | -0.51 | 0.03 | 0.52 | 0.42 | 0.51 | 0.39 | -0.43 | 0.73 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | -0.22 | -1.21% | 0.39% | 3.1% |
| 2 | -0.45 | -0.23 | -1.17% | 0.31% | 2.5% |
| 5 | -0.46 | -0.25 | -1.18% | 0.29% | 2.3% |
| 10 | -0.46 | -0.26 | -1.19% | 0.27% | 2.2% |
| 20 | -0.48 | -0.28 | -1.22% | 0.26% | 2.1% |
| 40 | -0.51 | -0.31 | -1.27% | 0.26% | 2.0% |
| 60 | -0.53 | -0.32 | -1.27% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.00 | -0.01 | -0.00 | -0.00 | 0.00 | 0.00 | -0.00 | -0.00 | -0.00 | 0.00 | 0.00 | 0.01 | 0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | -0.44 | -0.98 | -0.44 | -0.98 | -0.50 | -0.98 |
| 2013 | 0.13 | -1.48 | -2.04 | -1.48 | -2.04 | -1.57 | -2.06 |
| 2014 | 0.31 | -0.30 | -0.69 | -0.30 | -0.69 | -0.37 | -0.71 |
| 2015 | -0.29 | -0.87 | -1.14 | -0.87 | -1.14 | -0.86 | -1.10 |
| 2016 | 0.72 | 1.86 | 1.61 | 1.86 | 1.61 | 1.82 | 1.60 |
| 2017 | -0.30 | -1.11 | -1.42 | -1.11 | -1.42 | -1.11 | -1.38 |
| 2018 | -0.30 | -0.86 | -1.17 | -0.86 | -1.17 | -0.87 | -1.14 |
| 2019 | -0.25 | -0.09 | -0.33 | -0.09 | -0.33 | -0.06 | -0.28 |
| 2020 | -0.96 | -1.16 | -1.31 | -1.16 | -1.31 | -1.23 | -1.36 |
| 2021 | 0.63 | 1.19 | 0.99 | 1.19 | 0.99 | 1.25 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.22

- Top 1% of name-days: -14% of the gross P&L (12% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.54% against -0.57%).
- Against the market: long side 0.25% a year (Sharpe 0.17), short side -0.82% (Sharpe -0.50; positive = its names lagged the market); long share -43%. Raw: long 8.13%, short -8.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | -0.08% | -0.09 | 0.30 |
| mid | 92% | -0.53% | -0.47 | 0.33 |
| high | -7% | 0.04% | 0.03 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.084% | 14.7% | 2478 |
| DXCM@2005-04-14 | DXCM | -0.051% | 9.0% | 2479 |
| AMZN@2004-01-02 | AMZN | -0.048% | 8.4% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.046% | 8.1% | 2517 |
| REGN@2004-01-02 | REGN | -0.045% | 8.0% | 2516 |
| CDN@2004-01-02 | CDNS | -0.045% | 7.8% | 2517 |
| MANH@2004-01-02 | MANH | 0.044% | -7.8% | 2480 |
| MXB@2007-11-15 | MSCI | 0.039% | -6.9% | 2517 |
| KFRC@2004-01-02 | KFRC | 0.037% | -6.6% | 2470 |
| BOOT@2014-10-30 | BOOT | -0.037% | 6.5% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00106 | 281.1% | -0.2966% | 5.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 230.9% | -0.1944% | 3.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00133 | 124.5% | 0.1650% | -2.9% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00174 | 76.2% | 0.1329% | -2.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00114 | 114.4% | -0.1304% | 2.3% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00173 | 75.0% | 0.1296% | -2.3% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00195 | 66.2% | 0.1290% | -2.3% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00205 | 62.4% | 0.1276% | -2.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00173 | 71.9% | 0.1245% | -2.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00147 | 83.0% | 0.1219% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.14 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **85,458**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
