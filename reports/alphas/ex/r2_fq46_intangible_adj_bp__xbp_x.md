# r2_fq46_intangible_adj_bp__xbp_x

Across industries: the main ratio without ind() at equal plain book-to-price without ind().

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 12% / 20% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.96 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.46 |
| residual Sharpe after momentum and reversal | 0.89 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.36 |
| rank IC x 100 | -0.07 | -0.36 |
| IC t-stat | -0.96 | -2.97 |
| P&L t-stat, gross, unsmoothed | 2.43 | 1.45 |
| Sharpe, gross, best-net half-life | 0.75 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.21 |
| best-net half-life | 60 | 2 |
| style R² | 0.22 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.89** | 0.02 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.79 | 0.89 | 0.02 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.02 | 0.15 | 0.02 | 0.05 | -0.02 | 0.03 | 0.18 | 0.05 | -0.04 | -0.07 | -0.10 | -0.26 | -0.34 | 0.05 | 0.22 | 1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.79 | 0.57% | 0.44% | 3.5% |
| 2 | 0.42 | 0.76 | 0.67% | 0.28% | 2.2% |
| 5 | 0.43 | 0.75 | 0.67% | 0.26% | 2.0% |
| 10 | 0.42 | 0.74 | 0.67% | 0.25% | 1.9% |
| 20 | 0.42 | 0.74 | 0.66% | 0.24% | 1.9% |
| 40 | 0.43 | 0.74 | 0.66% | 0.24% | 1.9% |
| 60 | 0.43 | 0.75 | 0.66% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.08 | -0.08 | -0.09 | -0.08 | -0.08 | -0.09 | -0.09 | -0.09 | -0.09 | -0.09 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -0.34 | -0.96 | -0.34 | -0.96 | -0.47 | -0.89 |
| 2013 | -0.43 | 0.65 | -0.01 | 0.65 | -0.01 | 0.91 | 0.44 |
| 2014 | 0.19 | 1.16 | 0.59 | 1.16 | 0.59 | 0.91 | 0.51 |
| 2015 | -0.30 | 0.66 | 0.11 | 0.66 | 0.11 | 0.41 | 0.02 |
| 2016 | 0.08 | -0.01 | -0.44 | -0.01 | -0.44 | 0.08 | -0.24 |
| 2017 | -0.20 | -0.12 | -0.61 | -0.12 | -0.61 | -0.15 | -0.51 |
| 2018 | 0.42 | 2.87 | 2.38 | 2.87 | 2.38 | 2.94 | 2.59 |
| 2019 | -0.58 | -0.89 | -1.37 | -0.89 | -1.37 | -0.72 | -1.08 |
| 2020 | 0.01 | 1.36 | 1.09 | 1.36 | 1.09 | 1.12 | 0.90 |
| 2021 | 0.36 | 2.00 | 1.58 | 2.00 | 1.58 | 2.03 | 1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 75% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.18% against 1.25%).
- Against the market: long side 1.16% a year (Sharpe 1.27), short side 0.09% (Sharpe 0.08; positive = its names lagged the market); long share 93%. Raw: long 9.05%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.68% | 0.68 | 0.33 |
| mid | 3% | 0.04% | 0.03 | 0.34 |
| high | 43% | 0.53% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.052% | -4.2% | 1471 |
| AVII@2004-01-02 | SRPT | 0.050% | 4.0% | 2327 |
| MED@2004-01-02 | MED | 0.049% | 3.9% | 2517 |
| COKE@2004-01-02 | COKE | 0.044% | 3.5% | 2517 |
| PCS@2007-04-19 | TMUS | 0.044% | 3.5% | 2517 |
| GNRC@2010-02-11 | GNRC | -0.043% | -3.4% | 2517 |
| TASR@2004-01-02 | AXON | 0.041% | 3.3% | 2266 |
| HEES@2006-01-31 | HEES | 0.039% | 3.1% | 2412 |
| WWE@2004-01-02 | WWE | 0.039% | 3.1% | 2517 |
| KFRC@2004-01-02 | KFRC | 0.038% | 3.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00206 | 114.4% | -0.2351% | -1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00063 | 281.1% | -0.1761% | -1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00074 | 199.7% | 0.1484% | 1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00085 | 170.8% | 0.1450% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00095 | 145.0% | -0.1376% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00059 | 230.9% | 0.1360% | 1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00095 | 140.1% | -0.1328% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00065 | 193.5% | 0.1260% | 1.0% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00173 | 70.5% | -0.1220% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00040 | 295.4% | -0.1170% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.02 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **49,982**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
