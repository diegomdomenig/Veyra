# r2_an52_pt_batch_relative__e_xind

As e with batches across all industries (one broker-session, at least 6 companies).

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 25% / -31% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 2.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 9.0% |
| cost-model cost a year | 4.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.09% / -0.56% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.42 |
| residual Sharpe after momentum and reversal | 0.40 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.44 |
| rank IC x 100 | 0.06 | 0.07 |
| IC t-stat | 1.04 | 1.11 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.25 |
| Sharpe, gross, best-net half-life | 0.47 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.10 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.40** | -0.03 | 0.10 | 0.02 |
| unsmoothed (h0) | 0.47 | 0.40 | -0.03 | 0.10 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.07 | 0.01 | -0.08 | 0.07 | 0.03 | -0.04 | -0.12 | 0.01 | -0.10 | -0.01 | 0.02 | -0.03 | -0.01 | 0.02 | 0.04 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.47 | 0.25% | 1.14% | 9.0% |
| 2 | 0.06 | 0.36 | 0.18% | 0.83% | 6.6% |
| 5 | -0.12 | 0.13 | -0.40% | 0.66% | 5.3% |
| 10 | -0.17 | 0.06 | -0.53% | 0.54% | 4.3% |
| 20 | -0.29 | -0.09 | -0.91% | 0.46% | 3.7% |
| 40 | -0.29 | -0.09 | -0.82% | 0.39% | 3.1% |
| 60 | -0.26 | -0.04 | -0.65% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.06 | 0.06 | 0.02 | 0.04 | 0.02 | 0.04 | 0.06 | 0.01 | 0.01 | 0.01 | 0.00 | 0.03 | 0.01 | 0.02 | 0.02 | 0.02 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | -0.10 | -0.35 | -0.10 | -0.35 | -0.10 | -0.35 |
| 2013 | 0.05 | -0.55 | -1.43 | -0.55 | -1.43 | -0.55 | -1.43 |
| 2014 | 0.16 | 1.05 | 0.82 | 1.05 | 0.82 | 1.05 | 0.82 |
| 2015 | 0.02 | 0.63 | 0.56 | 0.63 | 0.56 | 0.63 | 0.56 |
| 2016 | 0.07 | 0.34 | 0.20 | 0.34 | 0.20 | 0.34 | 0.20 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.14 | -0.64 | -1.19 | -0.64 | -1.19 | -0.64 | -1.19 |
| 2019 | 0.05 | 0.96 | 0.39 | 0.96 | 0.39 | 0.96 | 0.39 |
| 2020 | -0.03 | 1.44 | 0.83 | 1.44 | 0.83 | 1.44 | 0.83 |
| 2021 | -0.09 | 0.99 | 0.09 | 0.99 | 0.09 | 0.99 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: 75% of the gross P&L (25% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.52% against 1.54%).
- Against the market: long side 2.09% a year (Sharpe 0.53), short side -0.56% (Sharpe -0.14; positive = its names lagged the market); long share 136%. Raw: long 8.70%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.49% | 0.42 | 0.05 |
| mid | 58% | 0.89% | 0.42 | 0.14 |
| high | 11% | 0.16% | 0.06 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BRCM@2004-01-02 | BRCM | -0.408% | -26.6% | 270 |
| NOG@2008-03-26 | NOG | -0.404% | -26.3% | 114 |
| BCEI@2011-12-15 |  | 0.395% | 25.7% | 435 |
| REXX@2007-07-25 | REXX | 0.336% | 21.9% | 39 |
| AXL@2004-01-02 | AXL | -0.298% | -19.4% | 141 |
| HAR@2004-01-02 | HAR | 0.250% | 16.3% | 40 |
| VC@2011-01-10 | VC | -0.182% | -11.8% | 462 |
| LSI@2004-01-02 | LSI | -0.180% | -11.7% | 40 |
| LCC@2005-09-27 | AAL | 0.174% | 11.3% | 622 |
| TWTR@2013-11-07 | TWTR | -0.162% | -10.6% | 599 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-24 | GNTX@2004-01-02 | GNTX | 0.08916 | -29.1% | -2.5905% | -16.9% |  |
| 2014-06-02 | BRCM@2004-01-02 | BRCM | -0.26537 | 9.3% | -2.4730% | -16.1% |  |
| 2014-12-19 | PVA@2004-01-02 | PVA | 0.08953 | 19.2% | 1.7148% | 11.2% |  |
| 2014-03-26 | FRAN@2011-07-22 | FRAN | 0.09042 | -17.5% | -1.5822% | -10.3% |  |
| 2014-12-17 | PVA@2004-01-02 | PVA | 0.08298 | 15.1% | 1.2499% | 8.1% |  |
| 2015-02-03 | NOG@2008-03-26 | NOG | -0.10551 | 10.7% | -1.1272% | -7.3% |  |
| 2014-12-09 | PVA@2004-01-02 | PVA | 0.07626 | 14.4% | 1.0969% | 7.1% |  |
| 2014-12-19 | CRK@2004-01-02 | CRK | -0.04721 | 22.5% | -1.0642% | -6.9% |  |
| 2014-12-08 | REXX@2007-07-25 | REXX | -0.05826 | -18.2% | 1.0609% | 6.9% |  |
| 2014-12-17 | CRK@2004-01-02 | CRK | -0.04267 | 23.6% | -1.0089% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.18 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **93,347**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
