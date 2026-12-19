# r2_an57_bk_skill_rc__ls_dn

As ls on downgrades only: short the good brokers' downgrades, long the poor brokers' downgrades.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.17 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.18 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 14% / 127% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.40 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -1.26% |
| daily turnover | 10.0% |
| cost-model cost a year | 3.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / -0.39% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.12 |
| residual Sharpe after momentum and reversal | 0.17 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.17 |
| rank IC x 100 | -0.02 | -0.01 |
| IC t-stat | -0.40 | -0.30 |
| P&L t-stat, gross, unsmoothed | 0.45 | 0.39 |
| Sharpe, gross, best-net half-life | 0.10 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.44 |
| best-net half-life | 2 | 5 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.17** | -0.02 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.13 | 0.17 | -0.02 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | 0.02 | -0.03 | -0.01 | -0.03 | -0.02 | 0.03 | -0.04 | 0.02 | 0.04 | -0.01 | 0.02 | 0.04 | -0.07 | 0.01 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.13 | -1.70% | 1.81% | 14.4% |
| 2 | -0.50 | 0.10 | -1.26% | 1.26% | 10.0% |
| 5 | -0.51 | 0.02 | -1.21% | 1.01% | 8.0% |
| 10 | -0.63 | -0.15 | -1.37% | 0.80% | 6.4% |
| 20 | -0.73 | -0.28 | -1.41% | 0.62% | 4.9% |
| 40 | -0.76 | -0.33 | -1.30% | 0.48% | 3.8% |
| 60 | -0.76 | -0.35 | -1.24% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.05 | -0.03 | -0.02 | -0.04 | -0.04 | -0.07 | -0.09 | -0.12 | -0.09 | -0.11 | -0.11 | -0.10 | -0.13 | -0.11 | -0.10 | -0.07 | -0.08 | -0.05 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.82 | 0.05 | 0.82 | 0.05 | 1.07 | 0.47 |
| 2013 | -0.21 | 0.44 | -0.54 | 0.44 | -0.54 | 0.24 | -0.53 |
| 2014 | 0.01 | 0.46 | -0.51 | 0.46 | -0.51 | 0.39 | -0.37 |
| 2015 | 0.06 | 0.96 | 0.21 | 0.96 | 0.21 | 0.52 | -0.06 |
| 2016 | 0.10 | -0.09 | -0.96 | -0.09 | -0.96 | 0.13 | -0.54 |
| 2017 | 0.23 | -0.12 | -0.98 | -0.12 | -0.98 | -0.37 | -1.03 |
| 2018 | -0.31 | -1.17 | -2.09 | -1.17 | -2.09 | -1.58 | -2.29 |
| 2019 | -0.00 | -0.32 | -1.08 | -0.32 | -1.08 | 0.11 | -0.48 |
| 2020 | -0.16 | -0.44 | -1.00 | -0.44 | -1.00 | -0.66 | -1.12 |
| 2021 | -0.01 | 0.75 | 0.13 | 0.75 | 0.13 | 0.98 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: 74% of the gross P&L (14% of the absolute contributions); top 10 names: 127%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.46% against 0.36%).
- Against the market: long side 0.68% a year (Sharpe 0.28), short side -0.29% (Sharpe -0.12; positive = its names lagged the market); long share 175%. Raw: long 8.53%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 178% | 0.64% | 0.46 | 0.17 |
| mid | -3% | -0.01% | -0.01 | 0.31 |
| high | -74% | -0.27% | -0.14 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MWK@2019-06-12 | ATER | 0.140% | 39.0% | 42 |
| FOLD@2007-05-31 | FOLD | 0.128% | 35.7% | 126 |
| PCG@2004-01-02 | PCG | 0.126% | 35.0% | 685 |
| GEB@2004-01-02 | INO | -0.110% | -30.7% | 309 |
| GME@2004-01-02 | GME | -0.098% | -27.2% | 579 |
| ARIA@2004-01-02 |  | 0.093% | 26.0% | 186 |
| X@2004-01-02 | X | 0.093% | 25.8% | 1191 |
| HAL@2004-01-02 | HAL | -0.089% | -24.7% | 964 |
| EXXI@2007-08-01 | EXXI | 0.088% | 24.5% | 148 |
| CLVS@2011-11-16 | CLVS | 0.083% | 23.3% | 422 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.01626 | -53.5% | 0.8705% | 24.3% |  |
| 2020-10-05 | EIDX@2018-06-20 | EIDX | -0.01858 | 41.6% | -0.7726% | -21.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00968 | 74.6% | 0.7219% | 20.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00821 | 87.0% | -0.7143% | -19.9% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00995 | 70.5% | 0.7010% | 19.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00525 | 130.4% | -0.6852% | -19.1% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | 0.01329 | 47.2% | 0.6276% | 17.5% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.01044 | 59.3% | 0.6194% | 17.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00449 | 134.8% | -0.6053% | -16.9% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00843 | 62.4% | 0.5256% | 14.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.05 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **93,823**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
