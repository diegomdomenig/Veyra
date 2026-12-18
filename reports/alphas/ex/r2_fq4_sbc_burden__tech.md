# r2_fq4_sbc_burden__tech

The main score within technology and health care (2-digit SIC 28, 35, 36, 38, 73; names outside at 0).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.35** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.20 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.29 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 12% / -15% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.06 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.06 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -2.50% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / -2.01% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.35 | -0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.35 | -0.19 |
| residual Sharpe after momentum and reversal | -0.20 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.29 | -0.11 |
| rank IC x 100 | -0.17 | 0.13 |
| IC t-stat | -1.06 | 0.74 |
| P&L t-stat, gross, unsmoothed | -1.06 | -0.59 |
| Sharpe, gross, best-net half-life | -0.36 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.26 |
| best-net half-life | 2 | 0 |
| style R² | 0.69 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.35 | **-0.20** | -0.55 | 0.02 | 0.22 |
| unsmoothed (h0) | -0.35 | -0.20 | -0.55 | 0.02 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.06 | -0.43 | -0.00 | 0.02 | -0.21 | -0.42 | -0.00 | -0.41 | 0.13 | 0.43 | 0.45 | 0.58 | 0.51 | -0.40 | 0.69 | -1.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | -0.35 | -2.53% | 0.44% | 3.5% |
| 2 | -0.47 | -0.36 | -2.50% | 0.35% | 2.8% |
| 5 | -0.48 | -0.37 | -2.51% | 0.33% | 2.6% |
| 10 | -0.49 | -0.38 | -2.55% | 0.31% | 2.5% |
| 20 | -0.51 | -0.40 | -2.61% | 0.31% | 2.4% |
| 40 | -0.53 | -0.42 | -2.67% | 0.31% | 2.5% |
| 60 | -0.54 | -0.43 | -2.72% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.18 | -0.17 | -0.17 | -0.16 | -0.16 | -0.17 | -0.16 | -0.16 | -0.16 | -0.17 | -0.16 | -0.16 | -0.16 | -0.15 | -0.16 | -0.16 | -0.16 | -0.15 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 0.85 | 0.60 | 0.85 | 0.60 | 0.84 | 0.63 |
| 2013 | 0.47 | 0.52 | 0.26 | 0.52 | 0.26 | 0.50 | 0.28 |
| 2014 | -0.55 | -1.97 | -2.16 | -1.97 | -2.16 | -1.99 | -2.15 |
| 2015 | -0.57 | -1.24 | -1.37 | -1.24 | -1.37 | -1.25 | -1.36 |
| 2016 | 0.52 | 1.77 | 1.65 | 1.77 | 1.65 | 1.73 | 1.62 |
| 2017 | -0.32 | -0.56 | -0.71 | -0.56 | -0.71 | -0.54 | -0.67 |
| 2018 | -0.75 | -1.61 | -1.76 | -1.61 | -1.76 | -1.61 | -1.74 |
| 2019 | -0.32 | -0.21 | -0.34 | -0.21 | -0.34 | -0.24 | -0.36 |
| 2020 | -1.08 | -1.40 | -1.48 | -1.40 | -1.48 | -1.40 | -1.48 |
| 2021 | 0.46 | 0.83 | 0.71 | 0.83 | 0.71 | 0.82 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.35

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -1.51% against -1.84%).
- Against the market: long side 0.10% a year (Sharpe 0.05), short side -1.98% (Sharpe -0.40; positive = its names lagged the market); long share -5%. Raw: long 7.97%, short -9.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -49% | 0.89% | 0.38 | 0.35 |
| mid | 69% | -1.26% | -0.55 | 0.33 |
| high | 80% | -1.47% | -0.79 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HEES@2006-01-31 | HEES | 0.134% | -7.3% | 2412 |
| SGMS@2004-01-02 | SGMS | 0.132% | -7.2% | 2358 |
| UBNT@2011-10-14 | UI | 0.131% | -7.1% | 2307 |
| DXCM@2005-04-14 | DXCM | -0.115% | 6.2% | 2480 |
| MPWR@2004-11-19 | MPWR | -0.107% | 5.8% | 2468 |
| BLNK@2018-02-14 | BLNK | 0.102% | -5.5% | 85 |
| WHR@2004-01-02 | WHR | 0.102% | -5.5% | 2517 |
| PANW@2012-07-20 | PANW | -0.101% | 5.5% | 2081 |
| NBIX@2004-01-02 | NBIX | -0.095% | 5.2% | 2454 |
| MELI@2007-08-10 | MELI | 0.094% | -5.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00168 | 230.9% | -0.3885% | 2.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00392 | 87.7% | 0.3435% | -1.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00349 | 98.0% | -0.3423% | 1.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00495 | 68.6% | 0.3396% | -1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00198 | 170.8% | -0.3386% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00193 | 168.1% | -0.3248% | 1.8% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.00445 | -71.8% | -0.3195% | 1.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00312 | 101.1% | -0.3153% | 1.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00342 | 89.7% | -0.3065% | 1.7% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00628 | -48.6% | -0.3051% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.24 | -0.44 |

## Trials

Trials in this window, every evaluation counted: **55,932**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
