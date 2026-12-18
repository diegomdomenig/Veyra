# r2_fq46_intangible_adj_bp__ctrl_bp_xtech

Control: plain book-to-price within industry, outside technology and health care only.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.02** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.02 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1498% / 12% / -1047% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.82 |
| IC t-stat (Newey-West, 10 lags) | -2.51 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0033 / -2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.06 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / 0.12% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.02 | 0.27 |
| residual Sharpe after momentum and reversal | 0.22 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.26 |
| rank IC x 100 | -0.26 | -0.26 |
| IC t-stat | -2.51 | -2.04 |
| P&L t-stat, gross, unsmoothed | 0.06 | 0.85 |
| Sharpe, gross, best-net half-life | 0.02 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | 0.10 |
| best-net half-life | 0 | 0 |
| style R² | 0.73 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.02 | **0.22** | -0.41 | 0.12 | 0.51 |
| unsmoothed (h0) | 0.02 | 0.22 | -0.41 | 0.12 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.26 | -0.16 | -0.05 | 0.07 | 0.00 | -0.63 | -0.16 | -0.42 | -0.10 | 0.37 | 0.66 | 0.34 | 0.34 | -0.29 | 0.73 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.02 | -0.65% | 0.45% | 3.6% |
| 2 | -0.27 | -0.06 | -0.71% | 0.30% | 2.4% |
| 5 | -0.32 | -0.12 | -0.83% | 0.27% | 2.1% |
| 10 | -0.35 | -0.15 | -0.91% | 0.26% | 2.0% |
| 20 | -0.38 | -0.19 | -0.99% | 0.25% | 2.0% |
| 40 | -0.42 | -0.23 | -1.06% | 0.24% | 1.9% |
| 60 | -0.46 | -0.26 | -1.12% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.26 | -0.27 | -0.27 | -0.28 | -0.28 | -0.29 | -0.29 | -0.28 | -0.28 | -0.27 | -0.28 | -0.28 | -0.27 | -0.28 | -0.28 | -0.29 | -0.29 | -0.29 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.16 | 0.83 | 1.16 | 0.83 | 1.16 | 0.83 |
| 2013 | -0.23 | -0.67 | -1.07 | -0.67 | -1.07 | -0.67 | -1.07 |
| 2014 | -0.07 | -0.50 | -0.88 | -0.50 | -0.88 | -0.50 | -0.88 |
| 2015 | -0.66 | -1.09 | -1.34 | -1.09 | -1.34 | -1.09 | -1.34 |
| 2016 | 0.36 | 1.25 | 0.95 | 1.25 | 0.95 | 1.25 | 0.95 |
| 2017 | -0.71 | -2.17 | -2.54 | -2.17 | -2.54 | -2.17 | -2.54 |
| 2018 | -0.57 | -0.86 | -1.16 | -0.86 | -1.16 | -0.86 | -1.16 |
| 2019 | -0.32 | 0.31 | 0.06 | 0.31 | 0.06 | 0.31 | 0.06 |
| 2020 | -0.51 | 0.20 | 0.01 | 0.20 | 0.01 | 0.20 | 0.01 |
| 2021 | 0.12 | 1.28 | 1.03 | 1.28 | 1.03 | 1.28 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.02

- Top 1% of name-days: 1498% of the gross P&L (12% of the absolute contributions); top 10 names: -1047%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.06% against 0.05%).
- Against the market: long side -0.07% a year (Sharpe -0.02), short side 0.12% (Sharpe 0.06; positive = its names lagged the market); long share -135%. Raw: long 7.82%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1499% | 0.79% | 0.73 | 0.33 |
| mid | -750% | -0.39% | -0.33 | 0.33 |
| high | -649% | -0.34% | -0.25 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.085% | -161.0% | 565 |
| CD@2004-01-02 | CAR | -0.078% | -147.3% | 2517 |
| W@2014-10-02 | W | -0.073% | -138.9% | 1574 |
| LNG@2004-01-02 | LNG | -0.068% | -129.1% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.068% | -128.7% | 2517 |
| MOH@2004-01-02 | MOH | -0.062% | -117.1% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.060% | -113.1% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.059% | -111.7% | 903 |
| KMRT@2004-01-02 | SHLD | 0.056% | 105.6% | 1490 |
| IHP@2004-01-02 | DIN | -0.055% | -105.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00202 | 151.2% | -0.3049% | -58.0% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00258 | 85.2% | -0.2201% | -41.9% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00418 | 37.3% | 0.1558% | 29.6% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | -0.00310 | 50.1% | -0.1552% | -29.5% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.00296 | 52.1% | -0.1541% | -29.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00169 | 86.9% | 0.1465% | 27.9% |  |
| 2020-03-19 | EAT@2004-01-02 | EAT | -0.00329 | 44.2% | -0.1454% | -27.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00134 | 108.3% | -0.1447% | -27.5% |  |
| 2020-03-18 | TGI@2004-01-02 | TGI | -0.00394 | -36.6% | 0.1441% | 27.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00094 | 146.0% | 0.1367% | 26.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.27 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **48,582**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
