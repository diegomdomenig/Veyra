# r2_fq46_intangible_adj_bp__rdc

R&D capital only: ind((equity - goodwill + R&D capital) / market cap) (variant e).

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 12% / -20% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.81 |
| IC t-stat (Newey-West, 10 lags) | -2.45 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0024 / -2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.44 |
| residual Sharpe after momentum and reversal | 0.86 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.39 |
| rank IC x 100 | -0.24 | -0.43 |
| IC t-stat | -2.45 | -2.99 |
| P&L t-stat, gross, unsmoothed | 1.46 | 1.33 |
| Sharpe, gross, best-net half-life | 0.53 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.21 |
| best-net half-life | 0 | 0 |
| style R² | 0.55 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.86** | -0.23 | 0.03 | 0.35 |
| unsmoothed (h0) | 0.53 | 0.86 | -0.23 | 0.03 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.19 | -0.04 | -0.00 | 0.09 | -0.01 | -0.54 | -0.06 | -0.31 | -0.13 | 0.23 | 0.50 | 0.16 | 0.03 | -0.20 | 0.55 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.53 | 0.28% | 0.40% | 3.2% |
| 2 | 0.13 | 0.43 | 0.22% | 0.29% | 2.3% |
| 5 | 0.08 | 0.37 | 0.14% | 0.26% | 2.1% |
| 10 | 0.04 | 0.33 | 0.07% | 0.25% | 2.0% |
| 20 | 0.01 | 0.29 | 0.02% | 0.25% | 2.0% |
| 40 | -0.00 | 0.28 | -0.00% | 0.24% | 1.9% |
| 60 | -0.00 | 0.28 | -0.01% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.25 | -0.26 | -0.27 | -0.27 | -0.28 | -0.28 | -0.29 | -0.29 | -0.28 | -0.28 | -0.29 | -0.29 | -0.30 | -0.29 | -0.30 | -0.30 | -0.30 | -0.30 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 0.66 | 0.28 | 0.66 | 0.28 | 0.66 | 0.28 |
| 2013 | -0.39 | -0.16 | -0.60 | -0.16 | -0.60 | -0.16 | -0.60 |
| 2014 | 0.02 | 0.40 | -0.05 | 0.40 | -0.05 | 0.40 | -0.05 |
| 2015 | -0.82 | -0.47 | -0.78 | -0.47 | -0.78 | -0.47 | -0.78 |
| 2016 | 0.35 | 1.48 | 1.09 | 1.48 | 1.09 | 1.48 | 1.09 |
| 2017 | -0.55 | -0.81 | -1.29 | -0.81 | -1.29 | -0.81 | -1.29 |
| 2018 | -0.12 | 0.80 | 0.36 | 0.80 | 0.36 | 0.80 | 0.36 |
| 2019 | -0.67 | -0.17 | -0.52 | -0.17 | -0.52 | -0.17 | -0.52 |
| 2020 | -0.28 | 1.07 | 0.77 | 1.07 | 0.77 | 1.07 | 0.77 |
| 2021 | 0.17 | 1.99 | 1.63 | 1.99 | 1.63 | 1.99 | 1.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 96% of the gross P&L (12% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.91% against 0.93%).
- Against the market: long side 0.82% a year (Sharpe 0.52), short side 0.11% (Sharpe 0.09; positive = its names lagged the market); long share 89%. Raw: long 8.71%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 130% | 1.21% | 1.16 | 0.35 |
| mid | -41% | -0.38% | -0.31 | 0.33 |
| high | 12% | 0.11% | 0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.063% | -6.7% | 2517 |
| CD@2004-01-02 | CAR | -0.046% | -5.0% | 2517 |
| MU@2004-01-02 | MU | 0.042% | 4.5% | 2517 |
| MOH@2004-01-02 | MOH | -0.040% | -4.3% | 2517 |
| LNG@2004-01-02 | LNG | -0.040% | -4.3% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.039% | -4.2% | 1471 |
| AVII@2004-01-02 | SRPT | 0.037% | 4.0% | 2327 |
| UBNT@2011-10-14 | UI | -0.036% | -3.9% | 2307 |
| BAC@2004-01-02 | BAC | 0.036% | 3.8% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.035% | -3.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00072 | 281.1% | -0.2026% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1832% | 2.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00118 | 140.1% | -0.1652% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00084 | 193.5% | 0.1616% | 1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00131 | 114.4% | -0.1493% | -1.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00160 | -87.3% | 0.1397% | 1.5% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00084 | 145.0% | -0.1215% | -1.3% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00167 | 70.5% | -0.1176% | -1.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00133 | 85.8% | -0.1142% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 130.4% | 0.1122% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.19 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **47,210**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
