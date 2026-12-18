# r2_fq53_multiple_residual_quality__gp

As the main score with ln(EV / TTM gross profit) as the multiple (gross profit > 0).

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 97% / 12% / -129% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -1.85 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0032 / -1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / -0.75% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.17 | 0.22 |
| residual Sharpe after momentum and reversal | 0.44 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.20 |
| rank IC x 100 | -0.32 | -0.50 |
| IC t-stat | -1.85 | -2.37 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.65 |
| Sharpe, gross, best-net half-life | 0.17 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.64 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.17 | **0.44** | -0.45 | 0.08 | 0.42 |
| unsmoothed (h0) | 0.17 | 0.44 | -0.45 | 0.08 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.07 | -0.33 | -0.07 | 0.09 | -0.01 | -0.62 | -0.08 | -0.47 | -0.03 | 0.38 | 0.40 | 0.48 | 0.39 | -0.27 | 0.64 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.17 | -0.25% | 0.55% | 4.4% |
| 2 | -0.10 | 0.09 | -0.33% | 0.37% | 2.9% |
| 5 | -0.15 | 0.03 | -0.48% | 0.33% | 2.6% |
| 10 | -0.18 | -0.00 | -0.57% | 0.31% | 2.4% |
| 20 | -0.18 | -0.01 | -0.58% | 0.29% | 2.3% |
| 40 | -0.20 | -0.03 | -0.62% | 0.29% | 2.3% |
| 60 | -0.18 | -0.01 | -0.56% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.34 | -0.36 | -0.38 | -0.39 | -0.39 | -0.41 | -0.41 | -0.42 | -0.42 | -0.42 | -0.43 | -0.45 | -0.46 | -0.46 | -0.46 | -0.46 | -0.46 | -0.46 | -0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.75 | 0.37 | 0.75 | 0.37 | 0.75 | 0.37 |
| 2013 | 0.55 | 1.46 | 1.04 | 1.46 | 1.04 | 1.46 | 1.04 |
| 2014 | 0.64 | 1.30 | 0.92 | 1.30 | 0.92 | 1.30 | 0.92 |
| 2015 | -0.71 | -0.15 | -0.48 | -0.15 | -0.48 | -0.15 | -0.48 |
| 2016 | 0.68 | 2.15 | 1.83 | 2.15 | 1.83 | 2.15 | 1.83 |
| 2017 | -0.80 | -1.08 | -1.40 | -1.08 | -1.40 | -1.08 | -1.40 |
| 2018 | -1.25 | -1.40 | -1.65 | -1.40 | -1.65 | -1.40 | -1.65 |
| 2019 | -1.03 | -0.03 | -0.24 | -0.03 | -0.24 | -0.03 | -0.24 |
| 2020 | -1.48 | -1.14 | -1.32 | -1.14 | -1.32 | -1.14 | -1.32 |
| 2021 | 0.09 | 1.45 | 1.29 | 1.45 | 1.29 | 1.45 | 1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.17

- Top 1% of name-days: 97% of the gross P&L (12% of the absolute contributions); top 10 names: -129%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.60% against 0.55%).
- Against the market: long side 1.31% a year (Sharpe 0.78), short side -0.75% (Sharpe -0.29; positive = its names lagged the market); long share 235%. Raw: long 9.19%, short -8.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 137% | 0.76% | 0.69 | 0.33 |
| mid | 13% | 0.07% | 0.05 | 0.34 |
| high | -50% | -0.28% | -0.18 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.112% | -20.3% | 565 |
| MPWR@2004-11-19 | MPWR | -0.077% | -13.9% | 2468 |
| EXAS@2004-01-02 | EXAS | -0.075% | -13.5% | 1882 |
| TWP@2004-01-02 | TREX | -0.073% | -13.2% | 2471 |
| IMMU@2004-01-02 | IMMU | -0.072% | -13.0% | 662 |
| TSLA@2010-06-29 | TSLA | -0.065% | -11.7% | 2478 |
| DXCM@2005-04-14 | DXCM | -0.063% | -11.3% | 2479 |
| AAON@2004-01-02 | AAON | -0.062% | -11.1% | 2466 |
| LULU@2007-07-30 | LULU | -0.059% | -10.6% | 2517 |
| MELI@2007-08-10 | MELI | -0.056% | -10.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00224 | 172.2% | -0.3862% | -7.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00249 | 151.2% | -0.3757% | -6.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00242 | 97.6% | -0.2365% | -4.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00233 | 99.8% | -0.2321% | -4.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00126 | 170.8% | -0.2153% | -3.9% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00451 | 38.4% | -0.1734% | -3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00125 | 130.0% | 0.1629% | 2.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00142 | 114.4% | -0.1621% | -2.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00233 | 68.6% | -0.1601% | -2.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00170 | 92.8% | 0.1574% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.42 | -0.59 |

## Trials

Trials in this window, every evaluation counted: **67,937**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
