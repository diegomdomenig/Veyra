# r2_an57_bk_skill_rc__ls3

Thirds: x = a for the top third of brokers, -a for the bottom third, 0 between, DECAY 42.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 12% / 13% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 1.08 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 9.5% |
| cost-model cost a year | 2.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / -0.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.49 |
| residual Sharpe after momentum and reversal | 0.64 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.56 |
| rank IC x 100 | 0.04 | 0.03 |
| IC t-stat | 1.08 | 0.81 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.67 |
| Sharpe, gross, best-net half-life | 0.51 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.28 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.64** | 0.00 | -0.04 | 0.00 |
| unsmoothed (h0) | 0.59 | 0.64 | 0.00 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.02 | -0.03 | 0.00 | -0.03 | 0.01 | 0.06 | -0.01 | 0.04 | -0.01 | -0.05 | -0.04 | 0.01 | -0.07 | 0.02 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.59 | -0.75% | 1.71% | 13.5% |
| 2 | -0.25 | 0.51 | -0.47% | 1.20% | 9.5% |
| 5 | -0.35 | 0.32 | -0.63% | 0.97% | 7.7% |
| 10 | -0.60 | 0.01 | -1.02% | 0.78% | 6.2% |
| 20 | -0.85 | -0.30 | -1.31% | 0.60% | 4.8% |
| 40 | -1.05 | -0.54 | -1.47% | 0.47% | 3.7% |
| 60 | -1.10 | -0.60 | -1.48% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.02 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 | -0.00 | -0.01 | -0.01 | -0.03 | -0.04 | -0.02 | -0.02 | -0.01 | -0.06 | -0.05 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.52 | -0.38 | 0.52 | -0.38 | 0.71 | 0.01 |
| 2013 | -0.03 | 0.64 | -0.50 | 0.64 | -0.50 | 0.34 | -0.55 |
| 2014 | 0.05 | 1.03 | 0.02 | 1.03 | 0.02 | 0.90 | 0.11 |
| 2015 | 0.15 | 1.78 | 0.75 | 1.78 | 0.75 | 1.35 | 0.51 |
| 2016 | 0.04 | 0.05 | -0.96 | 0.05 | -0.96 | 0.30 | -0.50 |
| 2017 | 0.24 | 0.51 | -0.62 | 0.51 | -0.62 | 0.45 | -0.41 |
| 2018 | -0.04 | -0.31 | -1.36 | -0.31 | -1.36 | -0.23 | -1.05 |
| 2019 | -0.05 | -0.26 | -1.14 | -0.26 | -1.14 | 0.01 | -0.69 |
| 2020 | 0.12 | 1.57 | 0.79 | 1.57 | 0.79 | 0.91 | 0.26 |
| 2021 | 0.05 | 0.24 | -0.59 | 0.24 | -0.59 | 0.37 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: 62% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.26% against 1.20%).
- Against the market: long side 1.23% a year (Sharpe 0.69), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 9.09%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.46% | 0.44 | 0.16 |
| mid | 7% | 0.09% | 0.07 | 0.30 |
| high | 54% | 0.65% | 0.44 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.092% | 7.6% | 862 |
| HAL@2004-01-02 | HAL | -0.092% | -7.6% | 1168 |
| X@2004-01-02 | X | 0.087% | 7.2% | 1268 |
| DK@2006-05-04 | DK | -0.079% | -6.6% | 983 |
| XEC@2004-01-02 |  | 0.075% | 6.3% | 1168 |
| OIS@2004-01-02 | OIS | 0.075% | 6.2% | 622 |
| AVII@2004-01-02 | SRPT | 0.071% | 5.9% | 835 |
| PHM@2004-01-02 | PHM | -0.070% | -5.8% | 1275 |
| GME@2004-01-02 | GME | -0.067% | -5.6% | 655 |
| RAX@2008-08-08 | RAX | 0.067% | 5.6% | 597 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00735 | 74.6% | 0.5482% | 4.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00407 | 130.4% | -0.5308% | -4.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00580 | -87.3% | -0.5064% | -4.2% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00405 | 106.0% | 0.4290% | 3.6% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00549 | 70.5% | 0.3867% | 3.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00279 | 134.8% | -0.3756% | -3.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00447 | 83.4% | 0.3727% | 3.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00426 | 87.0% | -0.3709% | -3.1% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00588 | 62.4% | 0.3665% | 3.1% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00647 | 54.5% | -0.3524% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.02 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **93,753**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
