# r2_fq46_intangible_adj_bp__exfin

As the main score without financials (2-digit SIC 60-67).

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 120% / 12% / -43% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -1.00 |
| IC t-stat (Newey-West, 10 lags) | -2.95 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0034 / -2.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.88 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.28 |
| residual Sharpe after momentum and reversal | 0.71 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.22 |
| rank IC x 100 | -0.34 | -0.58 |
| IC t-stat | -2.95 | -3.45 |
| P&L t-stat, gross, unsmoothed | 0.88 | 0.83 |
| Sharpe, gross, best-net half-life | 0.32 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.08 |
| best-net half-life | 0 | 0 |
| style R² | 0.60 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.71** | -0.31 | 0.02 | 0.42 |
| unsmoothed (h0) | 0.32 | 0.71 | -0.31 | 0.02 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.13 | -0.14 | -0.03 | 0.11 | -0.11 | -0.61 | -0.02 | -0.41 | -0.09 | 0.32 | 0.50 | 0.27 | 0.13 | -0.28 | 0.60 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.32 | 0.03% | 0.42% | 3.3% |
| 2 | -0.01 | 0.25 | -0.01% | 0.30% | 2.4% |
| 5 | -0.05 | 0.20 | -0.10% | 0.27% | 2.2% |
| 10 | -0.08 | 0.16 | -0.17% | 0.26% | 2.1% |
| 20 | -0.10 | 0.14 | -0.21% | 0.26% | 2.0% |
| 40 | -0.10 | 0.14 | -0.21% | 0.25% | 2.0% |
| 60 | -0.10 | 0.14 | -0.21% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.34 | -0.35 | -0.36 | -0.36 | -0.36 | -0.37 | -0.37 | -0.37 | -0.37 | -0.37 | -0.37 | -0.38 | -0.39 | -0.38 | -0.39 | -0.39 | -0.40 | -0.40 | -0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.46 | 0.19 | -0.15 | 0.19 | -0.15 | 0.19 | -0.15 |
| 2013 | -0.34 | 0.02 | -0.38 | 0.02 | -0.38 | 0.02 | -0.38 |
| 2014 | -0.09 | 0.08 | -0.29 | 0.08 | -0.29 | 0.08 | -0.29 |
| 2015 | -0.97 | -0.73 | -0.99 | -0.73 | -0.99 | -0.73 | -0.99 |
| 2016 | 0.41 | 1.64 | 1.30 | 1.64 | 1.30 | 1.64 | 1.30 |
| 2017 | -0.60 | -1.40 | -1.80 | -1.40 | -1.80 | -1.40 | -1.80 |
| 2018 | -0.14 | 0.53 | 0.15 | 0.53 | 0.15 | 0.53 | 0.15 |
| 2019 | -0.76 | -0.27 | -0.57 | -0.27 | -0.57 | -0.27 | -0.57 |
| 2020 | -0.56 | 0.53 | 0.29 | 0.53 | 0.29 | 0.53 | 0.29 |
| 2021 | 0.11 | 2.16 | 1.86 | 2.16 | 1.86 | 2.16 | 1.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: 120% of the gross P&L (12% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.70% against 0.70%).
- Against the market: long side 0.56% a year (Sharpe 0.34), short side 0.14% (Sharpe 0.10; positive = its names lagged the market); long share 80%. Raw: long 8.45%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 196% | 1.37% | 1.04 | 0.32 |
| mid | -89% | -0.62% | -0.42 | 0.34 |
| high | -7% | -0.05% | -0.05 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.078% | -11.2% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.057% | -8.1% | 1471 |
| MU@2004-01-02 | MU | 0.055% | 7.8% | 2517 |
| NAV@2004-01-02 |  | -0.046% | -6.6% | 2391 |
| UBNT@2011-10-14 | UI | -0.046% | -6.5% | 2307 |
| LNG@2004-01-02 | LNG | -0.045% | -6.5% | 2517 |
| RH@2012-11-02 | RH | -0.045% | -6.4% | 2055 |
| PCS@2007-04-19 | TMUS | 0.044% | 6.3% | 2517 |
| STRP@2013-08-01 |  | -0.043% | -6.1% | 565 |
| DPZ@2004-07-13 | DPZ | -0.042% | -6.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00103 | 281.1% | -0.2893% | -4.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00147 | 140.1% | -0.2053% | -2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 230.9% | 0.2023% | 2.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00154 | 114.4% | -0.1766% | -2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00116 | 151.2% | -0.1761% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1753% | 2.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00114 | 145.0% | -0.1651% | -2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00054 | 295.4% | -0.1609% | -2.3% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00187 | 76.6% | -0.1435% | -2.1% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00199 | 70.5% | -0.1402% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.27 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **48,064**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
