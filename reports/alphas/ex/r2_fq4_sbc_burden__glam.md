# r2_fq4_sbc_burden__glam

The main score among the most expensive third by sales / price (previous close; valuation FQC6: over-pricing should sit there; names outside at 0).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.07 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.04 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 13% / -110% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.18 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0030 / 1.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.24 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -1.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | -0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.08 | -0.15 |
| residual Sharpe after momentum and reversal | 0.07 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.07 |
| rank IC x 100 | 0.11 | 0.29 |
| IC t-stat | 1.18 | 1.93 |
| P&L t-stat, gross, unsmoothed | -0.24 | -0.46 |
| Sharpe, gross, best-net half-life | -0.13 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.26 |
| best-net half-life | 5 | 2 |
| style R² | 0.36 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.08 | **0.07** | -0.18 | -0.09 | 0.05 |
| unsmoothed (h0) | -0.08 | 0.07 | -0.18 | -0.09 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | -0.37 | 0.04 | 0.05 | -0.23 | -0.18 | 0.10 | -0.24 | 0.17 | 0.30 | 0.25 | 0.42 | 0.30 | -0.29 | 0.36 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | -0.08 | -1.31% | 0.74% | 5.9% |
| 2 | -0.32 | -0.13 | -1.18% | 0.46% | 3.7% |
| 5 | -0.30 | -0.13 | -1.13% | 0.39% | 3.1% |
| 10 | -0.31 | -0.14 | -1.13% | 0.36% | 2.8% |
| 20 | -0.33 | -0.17 | -1.19% | 0.33% | 2.7% |
| 40 | -0.35 | -0.19 | -1.21% | 0.32% | 2.6% |
| 60 | -0.36 | -0.19 | -1.22% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.10 | 0.11 | 0.10 | 0.11 | 0.12 | 0.12 | 0.13 | 0.10 | 0.11 | 0.11 | 0.12 | 0.10 | 0.12 | 0.11 | 0.10 | 0.10 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | -0.40 | -0.81 | -0.40 | -0.81 | -0.26 | -0.52 |
| 2013 | 0.34 | -0.19 | -0.59 | -0.19 | -0.59 | -0.23 | -0.48 |
| 2014 | -0.22 | -0.86 | -1.16 | -0.86 | -1.16 | -0.89 | -1.09 |
| 2015 | -0.13 | -0.56 | -0.85 | -0.56 | -0.85 | -0.60 | -0.79 |
| 2016 | 0.47 | 2.69 | 2.46 | 2.69 | 2.46 | 2.52 | 2.36 |
| 2017 | -0.16 | -0.40 | -0.68 | -0.40 | -0.68 | -0.37 | -0.54 |
| 2018 | -0.17 | -0.86 | -1.17 | -0.86 | -1.17 | -0.90 | -1.10 |
| 2019 | 0.36 | -0.02 | -0.35 | -0.02 | -0.35 | -0.27 | -0.49 |
| 2020 | -0.35 | -1.38 | -1.57 | -1.38 | -1.57 | -1.39 | -1.52 |
| 2021 | 0.76 | 0.79 | 0.58 | 0.79 | 0.58 | 0.75 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.08

- Top 1% of name-days: 50% of the gross P&L (13% of the absolute contributions); top 10 names: -110%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.13% against -0.31%).
- Against the market: long side 0.67% a year (Sharpe 0.17), short side -0.99% (Sharpe -0.17; positive = its names lagged the market); long share -215%. Raw: long 8.55%, short -8.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -427% | 1.33% | 0.75 | 0.24 |
| mid | 29% | -0.09% | -0.05 | 0.34 |
| high | 497% | -1.55% | -0.74 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.407% | -130.7% | 565 |
| TSLA@2010-06-29 | TSLA | -0.309% | 99.3% | 2232 |
| UBNT@2011-10-14 | UI | 0.267% | -85.8% | 2307 |
| BLNK@2018-02-14 | BLNK | 0.233% | -74.9% | 333 |
| MELI@2007-08-10 | MELI | 0.209% | -67.1% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.176% | 56.6% | 2479 |
| PANW@2012-07-20 | PANW | -0.146% | 46.9% | 2081 |
| MOXC@2016-11-15 | MOXC | -0.145% | 46.7% | 52 |
| CWEI@2004-01-02 |  | 0.134% | -43.0% | 358 |
| MPWR@2004-11-19 | MPWR | -0.132% | 42.3% | 2468 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00969 | 151.2% | 1.4653% | -47.1% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.01179 | -71.8% | -0.8468% | 27.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00450 | 168.1% | -0.7559% | 24.3% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01125 | 48.3% | 0.5435% | -17.5% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.00902 | 57.2% | 0.5158% | -16.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00483 | 101.1% | -0.4885% | 15.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00672 | 68.6% | 0.4612% | -14.8% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.01168 | -35.6% | -0.4164% | 13.4% |  |
| 2017-01-17 | CWEI@2004-01-02 | CWEI | 0.01036 | 39.7% | 0.4113% | -13.2% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00500 | 80.4% | -0.4022% | 12.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.07 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **20,218**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
