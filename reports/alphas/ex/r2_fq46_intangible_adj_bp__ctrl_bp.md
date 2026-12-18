# r2_fq46_intangible_adj_bp__ctrl_bp

Control: plain book-to-price across industries, equity / market cap.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.20** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.00 / -0.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.15 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 13% / 72% |
| rank IC (1 session ahead), mean | -0.0051 |
| IC information ratio, annualised | -0.95 |
| IC t-stat (Newey-West, 10 lags) | -2.90 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0051 / -2.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.60 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -1.36% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.82% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.20 | 0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.20 | 0.03 |
| residual Sharpe after momentum and reversal | -0.00 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | 0.05 |
| rank IC x 100 | -0.51 | -0.58 |
| IC t-stat | -2.90 | -2.73 |
| P&L t-stat, gross, unsmoothed | -0.60 | 0.09 |
| Sharpe, gross, best-net half-life | -0.20 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.85 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.20 | **-0.00** | -0.59 | 0.11 | 0.61 |
| unsmoothed (h0) | -0.20 | -0.00 | -0.59 | 0.11 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.21 | -0.30 | -0.04 | 0.08 | -0.09 | -0.71 | -0.12 | -0.50 | -0.06 | 0.43 | 0.65 | 0.47 | 0.40 | -0.38 | 0.85 | -1.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | -0.20 | -1.36% | 0.43% | 3.4% |
| 2 | -0.41 | -0.25 | -1.43% | 0.31% | 2.4% |
| 5 | -0.45 | -0.29 | -1.54% | 0.28% | 2.2% |
| 10 | -0.48 | -0.33 | -1.63% | 0.27% | 2.1% |
| 20 | -0.51 | -0.36 | -1.73% | 0.26% | 2.1% |
| 40 | -0.54 | -0.38 | -1.78% | 0.26% | 2.1% |
| 60 | -0.56 | -0.40 | -1.80% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.51 | -0.52 | -0.52 | -0.53 | -0.53 | -0.53 | -0.54 | -0.54 | -0.54 | -0.53 | -0.53 | -0.53 | -0.54 | -0.55 | -0.54 | -0.55 | -0.55 | -0.56 | -0.56 | -0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.70 | 0.41 | 0.70 | 0.41 | 0.70 | 0.41 |
| 2013 | -0.03 | -0.44 | -0.78 | -0.44 | -0.78 | -0.44 | -0.78 |
| 2014 | -0.04 | -0.23 | -0.52 | -0.23 | -0.52 | -0.23 | -0.52 |
| 2015 | -1.25 | -0.95 | -1.14 | -0.95 | -1.14 | -0.95 | -1.14 |
| 2016 | 0.59 | 1.66 | 1.44 | 1.66 | 1.44 | 1.66 | 1.44 |
| 2017 | -1.15 | -2.13 | -2.39 | -2.13 | -2.39 | -2.13 | -2.39 |
| 2018 | -1.31 | -1.47 | -1.70 | -1.47 | -1.70 | -1.47 | -1.70 |
| 2019 | -0.63 | 0.20 | 0.02 | 0.20 | 0.02 | 0.20 | 0.02 |
| 2020 | -1.31 | -0.75 | -0.88 | -0.75 | -0.88 | -0.75 | -0.88 |
| 2021 | 0.06 | 1.22 | 1.03 | 1.22 | 1.03 | 1.22 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.20

- Top 1% of name-days: -11% of the gross P&L (13% of the absolute contributions); top 10 names: 72%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.53% against -0.68%).
- Against the market: long side 0.14% a year (Sharpe 0.07), short side -0.82% (Sharpe -0.48; positive = its names lagged the market); long share -20%. Raw: long 8.02%, short -8.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -131% | 0.89% | 0.62 | 0.34 |
| mid | 127% | -0.86% | -0.52 | 0.33 |
| high | 104% | -0.71% | -0.50 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.056% | 8.3% | 565 |
| CD@2004-01-02 | CAR | -0.055% | 8.1% | 2517 |
| LNG@2004-01-02 | LNG | -0.054% | 7.9% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.053% | 7.8% | 2517 |
| UBNT@2011-10-14 | UI | -0.048% | 7.0% | 2307 |
| DPZ@2004-07-13 | DPZ | -0.047% | 6.9% | 2517 |
| W@2014-10-02 | W | -0.047% | 6.9% | 1574 |
| POOL@2004-01-02 | POOL | -0.046% | 6.7% | 2517 |
| IMMU@2004-01-02 |  | -0.044% | 6.5% | 921 |
| TSLA@2010-06-29 | TSLA | -0.043% | 6.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00127 | 168.1% | -0.2130% | 3.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00074 | 281.1% | -0.2082% | 3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00132 | 151.2% | -0.1997% | 2.9% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00196 | 85.2% | -0.1671% | 2.5% |  |
| 2020-03-27 | CRC@2014-12-01 | CRC | -0.00308 | -46.6% | 0.1436% | -2.1% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | -0.00278 | 50.1% | -0.1394% | 2.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00095 | 140.1% | -0.1336% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00066 | 199.7% | -0.1325% | 1.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00149 | 87.7% | 0.1307% | -1.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00149 | 83.0% | 0.1239% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.48 | -0.82 |

## Trials

Trials in this window, every evaluation counted: **47,336**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
