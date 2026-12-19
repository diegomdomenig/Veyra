# r2_an57_bk_skill_rc__ls_small

As ls, ranks 1,001-2,000 only.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 13% / 77% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 8.8% |
| cost-model cost a year | 5.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.01% / -0.79% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.32 |
| residual Sharpe after momentum and reversal | 0.39 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.34 |
| rank IC x 100 | 0.05 | 0.03 |
| IC t-stat | 1.10 | 0.78 |
| P&L t-stat, gross, unsmoothed | 1.19 | 1.02 |
| Sharpe, gross, best-net half-life | 0.35 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.07 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.39** | 0.00 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.37 | 0.39 | 0.00 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | -0.00 | -0.00 | -0.01 | -0.01 | 0.02 | 0.03 | 0.01 | 0.03 | -0.01 | -0.07 | -0.03 | -0.02 | -0.02 | 0.01 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.37 | -1.02% | 2.18% | 17.3% |
| 2 | -0.10 | 0.36 | -0.35% | 1.41% | 11.2% |
| 5 | -0.04 | 0.35 | -0.14% | 1.11% | 8.8% |
| 10 | -0.20 | 0.15 | -0.64% | 0.88% | 7.0% |
| 20 | -0.49 | -0.16 | -1.43% | 0.69% | 5.5% |
| 40 | -0.77 | -0.46 | -2.04% | 0.56% | 4.4% |
| 60 | -0.88 | -0.59 | -2.27% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.05 | 0.06 | 0.08 | 0.06 | 0.06 | 0.06 | 0.06 | 0.07 | 0.07 | 0.05 | 0.05 | 0.02 | -0.00 | 0.00 | -0.00 | 0.00 | 0.02 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -1.00 | -1.54 | -1.00 | -1.54 | -0.77 | -1.11 |
| 2013 | 0.03 | 0.11 | -0.66 | 0.11 | -0.66 | -0.45 | -0.93 |
| 2014 | 0.09 | 1.36 | 0.69 | 1.36 | 0.69 | 1.46 | 1.03 |
| 2015 | -0.03 | 0.37 | -0.33 | 0.37 | -0.33 | -0.36 | -0.79 |
| 2016 | 0.22 | 1.59 | 0.88 | 1.59 | 0.88 | 1.85 | 1.41 |
| 2017 | 0.07 | 0.42 | -0.26 | 0.42 | -0.26 | 0.71 | 0.28 |
| 2018 | 0.02 | 0.32 | -0.35 | 0.32 | -0.35 | 0.40 | -0.04 |
| 2019 | 0.01 | -0.47 | -1.06 | -0.47 | -1.06 | -0.27 | -0.63 |
| 2020 | 0.02 | 0.82 | 0.22 | 0.82 | 0.22 | 0.44 | 0.09 |
| 2021 | 0.15 | 0.48 | -0.08 | 0.48 | -0.08 | 0.81 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: 48% of the gross P&L (13% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.41% against 1.41%).
- Against the market: long side 2.86% a year (Sharpe 0.71), short side -1.44% (Sharpe -0.35; positive = its names lagged the market); long share 202%. Raw: long 10.74%, short -9.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 1.27% | 0.48 | 0.45 |
| mid | -70% | -1.00% | -0.35 | 0.47 |
| high | 81% | 1.14% | 0.62 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.236% | 16.7% | 678 |
| FOLD@2007-05-31 | FOLD | 0.226% | 16.0% | 363 |
| AVII@2004-01-02 | SRPT | 0.183% | 13.0% | 691 |
| ACIA@2016-05-13 | ACIA | 0.165% | 11.7% | 359 |
| CWEI@2004-01-02 | CWEI | -0.160% | -11.3% | 405 |
| X@2004-01-02 | X | 0.155% | 10.9% | 365 |
| ATW@2004-01-02 | ATW | 0.148% | 10.5% | 562 |
| AMRS@2010-09-28 | AMRS | -0.142% | -10.1% | 53 |
| MWK@2019-06-12 | ATER | 0.142% | 10.0% | 55 |
| EXXI@2007-08-01 | EXXI | 0.139% | 9.8% | 158 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.02302 | -53.5% | 1.2322% | 8.7% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.01877 | 62.4% | 1.1707% | 8.3% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.01788 | -59.5% | 1.0643% | 7.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00970 | 106.0% | 1.0278% | 7.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.01188 | 85.8% | -1.0193% | -7.2% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01727 | 54.5% | -0.9407% | -6.7% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.01737 | -54.2% | 0.9407% | 6.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00638 | 130.4% | -0.8317% | -5.9% |  |
| 2014-12-09 | GDP@2004-01-02 | GDP | -0.02044 | 38.2% | -0.7802% | -5.5% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01906 | -40.7% | 0.7750% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.01 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **93,795**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
