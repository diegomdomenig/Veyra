# r2_an57_bk_skill_rc__ls_d21

As ls, DECAY over 21 sessions.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.68 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.68 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 28% / 28% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 11.4% |
| cost-model cost a year | 3.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.61 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.44 | 0.37 |
| residual Sharpe after momentum and reversal | 0.68 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.63 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 1.47 | 1.30 |
| P&L t-stat, gross, unsmoothed | 1.49 | 1.25 |
| Sharpe, gross, best-net half-life | 0.66 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.22 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.66 | **0.68** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.44 | 0.44 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.04 | -0.05 | 0.02 | -0.03 | 0.01 | 0.01 | -0.00 | 0.03 | -0.01 | -0.04 | -0.01 | 0.02 | -0.05 | 0.01 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.44 | -2.19% | 3.01% | 23.9% |
| 2 | -0.42 | 0.60 | -0.91% | 1.95% | 15.5% |
| 5 | -0.23 | 0.66 | -0.43% | 1.44% | 11.4% |
| 10 | -0.36 | 0.42 | -0.61% | 1.06% | 8.5% |
| 20 | -0.63 | 0.04 | -0.95% | 0.76% | 6.0% |
| 40 | -0.89 | -0.31 | -1.24% | 0.56% | 4.4% |
| 60 | -0.98 | -0.44 | -1.34% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.06 | 0.08 | 0.03 | 0.09 | 0.08 | 0.06 | 0.06 | 0.06 | 0.06 | 0.03 | 0.03 | -0.02 | -0.01 | 0.01 | 0.00 | -0.02 | 0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.80 | -0.01 | 0.42 | -0.92 | 0.80 | -0.01 |
| 2013 | 0.31 | 0.74 | -0.25 | 1.79 | 0.19 | 0.74 | -0.25 |
| 2014 | -0.15 | 1.02 | 0.07 | 0.66 | -0.81 | 1.02 | 0.07 |
| 2015 | 0.18 | 1.38 | 0.38 | 2.32 | 0.78 | 1.38 | 0.38 |
| 2016 | -0.05 | 0.33 | -0.56 | -0.42 | -1.74 | 0.33 | -0.56 |
| 2017 | 0.05 | 0.53 | -0.41 | 0.10 | -1.42 | 0.53 | -0.41 |
| 2018 | 0.06 | -0.28 | -1.30 | -0.50 | -2.00 | -0.28 | -1.30 |
| 2019 | -0.08 | -0.06 | -0.90 | -0.51 | -1.83 | -0.06 | -0.90 |
| 2020 | 0.10 | 0.89 | 0.12 | 1.04 | 0.04 | 0.89 | 0.12 |
| 2021 | 0.06 | 1.21 | 0.40 | -0.23 | -1.40 | 1.21 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.66

- Top 1% of name-days: 102% of the gross P&L (28% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.24% against 1.26%).
- Against the market: long side 1.11% a year (Sharpe 0.65), short side 0.17% (Sharpe 0.10; positive = its names lagged the market); long share 87%. Raw: long 8.97%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.19% | 0.20 | 0.16 |
| mid | 26% | 0.33% | 0.26 | 0.31 |
| high | 59% | 0.74% | 0.53 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.113% | 9.0% | 2256 |
| FOLD@2007-05-31 | FOLD | 0.094% | 7.5% | 1565 |
| JWN@2004-01-02 | JWN | 0.082% | 6.5% | 2517 |
| DK@2006-05-04 | DK | -0.081% | -6.4% | 2517 |
| MWK@2019-06-12 | ATER | 0.081% | 6.4% | 169 |
| PTEN@2004-01-02 | PTEN | -0.075% | -6.0% | 2096 |
| XEC@2004-01-02 |  | 0.070% | 5.5% | 2475 |
| ATHN@2007-09-20 |  | -0.069% | -5.5% | 1801 |
| OIS@2004-01-02 | OIS | 0.069% | 5.4% | 2075 |
| RAX@2008-08-08 |  | 0.067% | 5.3% | 1238 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.00852 | -53.5% | 0.4560% | 3.6% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00663 | 62.4% | 0.4135% | 3.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00547 | 74.6% | 0.4081% | 3.2% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00569 | 70.5% | 0.4010% | 3.2% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00606 | -66.0% | 0.3998% | 3.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00355 | 112.4% | -0.3995% | -3.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00373 | 106.0% | 0.3950% | 3.1% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.00721 | -51.5% | -0.3708% | -2.9% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00618 | 54.5% | -0.3368% | -2.7% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | 0.00678 | 47.2% | 0.3200% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -5% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.17% against 1.07%).
- Against the market: long side 1.41% a year (Sharpe 0.67), short side -0.32% (Sharpe -0.15; positive = its names lagged the market); long share 130%. Raw: long 9.28%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.14% | 0.11 | 0.16 |
| mid | -24% | -0.25% | -0.16 | 0.30 |
| high | 110% | 1.18% | 0.66 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.117% | -10.9% | 519 |
| AVII@2004-01-02 | SRPT | 0.100% | 9.4% | 627 |
| X@2004-01-02 | X | 0.093% | 8.7% | 1158 |
| HAL@2004-01-02 | HAL | -0.092% | -8.6% | 940 |
| PTCT@2013-06-20 | PTCT | -0.088% | -8.2% | 420 |
| JWN@2004-01-02 | JWN | 0.086% | 8.0% | 860 |
| W@2014-10-02 | W | 0.084% | 7.9% | 697 |
| FOLD@2007-05-31 | FOLD | 0.084% | 7.9% | 196 |
| VRX@2004-01-02 | BHC | -0.083% | -7.8% | 611 |
| EXXI@2007-08-01 | EXXI | 0.081% | 7.6% | 148 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00462 | 134.8% | -0.6226% | -5.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00825 | 74.6% | 0.6150% | 5.8% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.01026 | -54.2% | 0.5558% | 5.2% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00838 | -66.0% | 0.5528% | 5.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00487 | 106.0% | 0.5163% | 4.8% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00810 | 62.4% | 0.5052% | 4.7% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00841 | -59.5% | 0.5007% | 4.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00428 | 112.4% | -0.4817% | -4.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00537 | 87.0% | -0.4672% | -4.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.00907 | -51.5% | -0.4670% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.02 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **93,725**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
