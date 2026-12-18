# r2_fs88_line_item_withdrawal__h252

As the main score, events known in the last 252 sessions (10-Ks against the previous two 10-Ks, for the look-back cap).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.14 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.11 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2454% / 23% / -205% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.46 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0024 / 0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.09 | -0.08 |
| residual Sharpe after momentum and reversal | 0.14 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.10 |
| rank IC x 100 | 0.07 | -0.17 |
| IC t-stat | 0.46 | -1.27 |
| P&L t-stat, gross, unsmoothed | -0.29 | -0.28 |
| Sharpe, gross, best-net half-life | 0.06 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **0.14** | 0.00 | -0.05 | 0.01 |
| unsmoothed (h0) | -0.09 | 0.00 | 0.00 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | 0.01 | 0.04 | 0.04 | -0.08 | -0.04 | 0.01 | 0.13 | 0.12 | 0.01 | -0.02 | -0.06 | -0.08 | -0.07 | 0.03 | 0.06 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | -0.09 | -0.75% | 0.35% | 2.8% |
| 2 | -0.41 | -0.08 | -0.70% | 0.31% | 2.5% |
| 5 | -0.40 | -0.07 | -0.67% | 0.30% | 2.4% |
| 10 | -0.39 | -0.07 | -0.66% | 0.29% | 2.3% |
| 20 | -0.35 | -0.04 | -0.59% | 0.28% | 2.2% |
| 40 | -0.29 | 0.03 | -0.47% | 0.27% | 2.2% |
| 60 | -0.26 | 0.06 | -0.42% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.06 | 0.03 | 0.05 | 0.05 | 0.06 | 0.05 | 0.06 | 0.05 | 0.04 | 0.06 | 0.08 | 0.07 | 0.06 | 0.04 | 0.05 | 0.04 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.32 | -0.59 | 0.10 | -0.23 | -0.32 | -0.59 |
| 2013 | 0.34 | 0.96 | 0.66 | 0.98 | 0.62 | 0.96 | 0.66 |
| 2014 | 0.73 | -1.33 | -1.63 | -1.61 | -1.99 | -1.33 | -1.63 |
| 2015 | -1.05 | 1.22 | 0.85 | 1.35 | 0.96 | 1.22 | 0.85 |
| 2016 | -0.70 | -1.19 | -1.51 | -1.04 | -1.39 | -1.19 | -1.51 |
| 2017 | 0.40 | 0.06 | -0.24 | -0.17 | -0.49 | 0.06 | -0.24 |
| 2018 | 0.64 | 0.76 | 0.38 | 0.33 | -0.09 | 0.76 | 0.38 |
| 2019 | 0.14 | 0.33 | -0.01 | -0.45 | -0.86 | 0.33 | -0.01 |
| 2020 | 0.69 | 0.91 | 0.62 | 0.01 | -0.29 | 0.91 | 0.62 |
| 2021 | -0.40 | -0.83 | -1.16 | -0.39 | -0.76 | -0.83 | -1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: -2454% of the gross P&L (23% of the absolute contributions); top 10 names: -205%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.18% against 0.09%).
- Against the market: long side 0.05% a year (Sharpe 0.05), short side 0.05% (Sharpe 0.03; positive = its names lagged the market); long share 48%. Raw: long 7.31%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -200% | -0.19% | -0.18 | 0.26 |
| mid | 287% | 0.27% | 0.24 | 0.30 |
| high | 13% | 0.01% | 0.01 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AKS@2004-01-02 | AKS | 0.153% | 164.5% | 842 |
| SGMS@2004-01-02 | SGMS | -0.131% | -140.6% | 2478 |
| YHOO@2004-01-02 | AABA | -0.128% | -138.3% | 1388 |
| IMMU@2004-01-02 |  | -0.100% | -107.7% | 926 |
| UNXLD@2010-12-10 | UNXL | 0.097% | 104.0% | 423 |
| TASR@2004-01-02 | AXON | -0.083% | -89.3% | 2266 |
| MDR@2004-01-02 | MDR | 0.082% | 87.9% | 1537 |
| AVN@2004-01-02 |  | -0.081% | -87.5% | 189 |
| OIS@2004-01-02 | OIS | 0.078% | 84.2% | 2036 |
| STRP@2013-08-01 |  | -0.076% | -82.0% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00539 | 85.3% | -0.4598% | -49.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00303 | 151.2% | -0.4580% | -49.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00431 | 99.8% | -0.4305% | -46.4% |  |
| 2012-05-11 | MDR@2004-01-02 | MDR | -0.02680 | 15.0% | -0.4011% | -43.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00408 | 98.0% | -0.3998% | -43.1% |  |
| 2012-06-11 | AKS@2004-01-02 | AKS | -0.02486 | -14.0% | 0.3472% | 37.4% |  |
| 2012-11-13 | AKS@2004-01-02 | AKS | -0.01754 | -17.6% | 0.3084% | 33.3% |  |
| 2013-03-01 | MDR@2004-01-02 | MDR | -0.01632 | -15.9% | 0.2592% | 27.9% |  |
| 2012-08-03 | ITT@2004-01-02 | ITT | -0.02233 | 11.5% | -0.2567% | -27.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00309 | 81.4% | -0.2511% | -27.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 1901% of the gross P&L (25% of the absolute contributions); top 10 names: 264%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.10% against -0.15%).
- Against the market: long side 0.13% a year (Sharpe 0.13), short side -0.27% (Sharpe -0.15; positive = its names lagged the market); long share -89%. Raw: long 7.39%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 212% | -0.31% | -0.29 | 0.26 |
| mid | -232% | 0.34% | 0.29 | 0.31 |
| high | 119% | -0.17% | -0.16 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.146% | 100.8% | 2478 |
| AKS@2004-01-02 | AKS | 0.131% | -90.4% | 842 |
| UNXLD@2010-12-10 | UNXL | 0.123% | -85.1% | 423 |
| YHOO@2004-01-02 | AABA | -0.119% | 81.9% | 1388 |
| STRP@2013-08-01 |  | -0.106% | 72.7% | 565 |
| TRGP@2010-12-07 | TRGP | -0.092% | 63.5% | 2478 |
| GOOG@2004-08-19 | GOOG | -0.089% | 61.5% | 944 |
| IMMU@2004-01-02 |  | -0.087% | 59.9% | 926 |
| WFR@2004-01-02 | SUNE | 0.086% | -59.4% | 671 |
| OMI@2004-01-02 | OMI | -0.085% | 58.5% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00431 | 151.2% | -0.6520% | 45.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00389 | 99.8% | -0.3886% | 26.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00437 | 85.3% | -0.3728% | 25.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00363 | 98.0% | -0.3562% | 24.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00385 | -87.3% | 0.3366% | -23.2% | yes |
| 2012-05-11 | MDR@2004-01-02 | MDR | -0.02183 | 15.0% | -0.3267% | 22.6% |  |
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.01203 | -26.0% | 0.3127% | -21.6% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00373 | 81.4% | -0.3033% | 20.9% |  |
| 2012-06-11 | AKS@2004-01-02 | AKS | -0.02051 | -14.0% | 0.2864% | -19.8% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.01200 | -23.1% | 0.2773% | -19.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.14 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **49,016**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
