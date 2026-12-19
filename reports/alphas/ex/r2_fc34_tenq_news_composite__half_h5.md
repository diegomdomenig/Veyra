# r2_fc34_tenq_news_composite__half_h5

__half at DECAY 5; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.61** |
| Sharpe, gross, unsmoothed | 1.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.59 / 1.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.66 / 1.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 19% / 9% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 3.88 |
| IC t-stat (Newey-West, 10 lags) | 6.59 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0206 / 6.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.63 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.61 | 1.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.61 | 1.41 |
| residual Sharpe after momentum and reversal | 1.59 | 1.43 |
| Sharpe, gross, returns clipped at ±30% | 1.66 | 1.45 |
| rank IC x 100 | 0.55 | 0.52 |
| IC t-stat | 6.59 | 6.37 |
| P&L t-stat, gross, unsmoothed | 4.63 | 4.04 |
| Sharpe, gross, best-net half-life | 0.70 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.20 |
| best-net half-life | 40 | 40 |
| style R² | 0.09 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.61 | **1.59** | 0.03 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.61 | 1.59 | 0.03 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | -0.03 | 0.00 | -0.02 | -0.05 | 0.11 | 0.08 | -0.14 | 0.04 | 0.00 | -0.03 | 0.02 | 0.00 | 0.13 | 0.09 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 1.61 | 0.03% | 3.92% | 31.1% |
| 2 | 0.14 | 1.35 | 0.30% | 2.42% | 19.2% |
| 5 | -0.23 | 0.90 | -0.38% | 1.71% | 13.6% |
| 10 | -0.33 | 0.78 | -0.50% | 1.46% | 11.6% |
| 20 | 0.02 | 0.65 | 0.03% | 0.63% | 5.0% |
| 40 | 0.25 | 0.70 | 0.37% | 0.43% | 3.4% |
| 60 | 0.24 | 0.66 | 0.38% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | 0.33 | 0.22 | 0.12 | 0.12 | 0.13 | 0.15 | 0.04 | 0.12 | 0.15 | 0.14 | 0.12 | 0.13 | 0.08 | -0.02 | -0.03 | -0.04 | -0.01 | -0.03 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -0.15 | -2.13 | -0.15 | -2.13 | 2.10 | 1.72 |
| 2013 | 0.48 | 1.56 | -0.47 | 1.56 | -0.47 | 2.17 | 1.59 |
| 2014 | 0.54 | 1.58 | -0.42 | 1.58 | -0.42 | 1.23 | 0.68 |
| 2015 | 0.58 | 2.67 | 1.12 | 2.67 | 1.12 | 2.59 | 2.08 |
| 2016 | 0.59 | 2.05 | 0.18 | 2.05 | 0.18 | 0.54 | 0.02 |
| 2017 | 1.33 | 4.33 | 2.22 | 4.33 | 2.22 | 0.44 | -0.01 |
| 2018 | 0.90 | 2.60 | 1.19 | 2.60 | 1.19 | 1.01 | 0.54 |
| 2019 | 0.32 | 0.87 | -1.26 | 0.87 | -1.26 | -0.79 | -1.29 |
| 2020 | 0.32 | -0.03 | -0.96 | -0.03 | -0.96 | -2.79 | -3.19 |
| 2021 | 0.24 | 2.16 | 0.17 | 2.16 | 0.17 | 1.89 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.61

- Top 1% of name-days: 17% of the gross P&L (19% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.66 (return a year 4.04% against 4.04%).
- Against the market: long side 2.92% a year (Sharpe 1.43), short side 1.12% (Sharpe 0.54; positive = its names lagged the market); long share 72%. Raw: long 4.27%, short -0.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 2.68% | 1.62 | 0.11 |
| mid | 11% | 0.43% | 0.28 | 0.12 |
| high | 23% | 0.93% | 0.70 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | 0.187% | 4.6% | 64 |
| JWN@2004-01-02 | JWN | 0.164% | 4.0% | 90 |
| OMER@2009-10-08 | OMER | 0.158% | 3.9% | 133 |
| LE@2014-04-07 | LE | -0.139% | -3.4% | 62 |
| REVG@2017-01-27 | REVG | -0.122% | -3.0% | 27 |
| ENTA@2013-03-21 | ENTA | 0.119% | 2.9% | 107 |
| GMS@2016-05-26 | GMS | -0.118% | -2.9% | 31 |
| CLB@2004-01-02 | CLB | -0.114% | -2.8% | 145 |
| GES@2004-01-02 | GES | 0.114% | 2.8% | 91 |
| BNFT@2013-09-18 | BNFT | 0.111% | 2.8% | 111 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02613 | 46.8% | -1.2235% | -3.0% |  |
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.05538 | 21.4% | -1.1852% | -2.9% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.01625 | 72.0% | 1.1706% | 2.9% |  |
| 2020-03-13 | BXC@2004-12-14 | BXC | -0.04304 | 22.9% | -0.9867% | -2.4% |  |
| 2020-03-12 | BNFT@2013-09-18 | BNFT | -0.06350 | -12.2% | 0.7774% | 1.9% |  |
| 2020-06-09 | CLDR@2017-04-28 | CLDR | 0.04138 | 18.7% | 0.7736% | 1.9% |  |
| 2020-03-13 | KFY@2004-01-02 | KFY | 0.04716 | 15.6% | 0.7374% | 1.8% |  |
| 2020-03-12 | CAP@2007-05-16 | CAI | 0.04108 | -17.1% | -0.7018% | -1.7% |  |
| 2018-03-20 | ARNA@2004-01-02 | ARNA | 0.02329 | 28.7% | 0.6681% | 1.7% |  |
| 2020-04-29 | CLB@2004-01-02 | CLB | -0.03948 | 16.4% | -0.6482% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.83 | 0.43 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **83,603**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
