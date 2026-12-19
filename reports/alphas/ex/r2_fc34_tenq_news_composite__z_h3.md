# r2_fc34_tenq_news_composite__z_h3

__h3 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.56** |
| Sharpe, gross, unsmoothed | 1.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.57 / 1.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.65 / 1.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 16% / -4% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 3.58 |
| IC t-stat (Newey-West, 10 lags) | 5.06 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0191 / 5.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / -0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.56 | 1.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.56 | 1.17 |
| residual Sharpe after momentum and reversal | 1.57 | 1.17 |
| Sharpe, gross, returns clipped at ±30% | 1.65 | 1.24 |
| rank IC x 100 | 0.51 | 0.48 |
| IC t-stat | 5.06 | 4.75 |
| P&L t-stat, gross, unsmoothed | 4.36 | 3.40 |
| Sharpe, gross, best-net half-life | 0.65 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.56 | **1.57** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.56 | 1.57 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.10 | 0.02 | -0.01 | -0.03 | -0.03 | 0.07 | -0.20 | 0.02 | 0.09 | 0.04 | 0.10 | 0.08 | 0.06 | 0.08 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 1.56 | -0.78% | 3.56% | 28.3% |
| 2 | -0.17 | 1.17 | -0.25% | 1.95% | 15.5% |
| 5 | -0.25 | 0.99 | -0.35% | 1.63% | 13.0% |
| 10 | -0.34 | 0.79 | -0.51% | 1.55% | 12.3% |
| 20 | -0.12 | 0.81 | -0.20% | 1.30% | 10.3% |
| 40 | 0.25 | 0.65 | 0.42% | 0.41% | 3.2% |
| 60 | 0.28 | 0.65 | 0.49% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.31 | 0.20 | 0.14 | -0.01 | 0.03 | 0.03 | 0.18 | 0.17 | 0.01 | 0.05 | -0.06 | -0.05 | 0.07 | 0.01 | 0.03 | -0.06 | -0.06 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.08 | -2.05 | 0.08 | -2.05 | 2.13 | 1.75 |
| 2013 | 0.07 | 0.42 | -1.59 | 0.42 | -1.59 | 1.09 | 0.62 |
| 2014 | -0.03 | 0.66 | -1.48 | 0.66 | -1.48 | 1.29 | 0.82 |
| 2015 | 0.54 | 2.37 | 0.05 | 2.37 | 0.05 | 1.84 | 1.44 |
| 2016 | 0.54 | 1.51 | -0.49 | 1.51 | -0.49 | 0.23 | -0.17 |
| 2017 | 1.59 | 4.33 | 2.48 | 4.33 | 2.48 | 0.58 | 0.23 |
| 2018 | 0.89 | 2.37 | 0.64 | 2.37 | 0.64 | 1.44 | 1.08 |
| 2019 | 0.44 | 0.99 | -1.14 | 0.99 | -1.14 | -0.22 | -0.60 |
| 2020 | 0.36 | 0.54 | -1.12 | 0.54 | -1.12 | -2.07 | -2.38 |
| 2021 | 0.58 | 2.27 | 0.21 | 2.27 | 0.21 | 1.39 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.56

- Top 1% of name-days: 18% of the gross P&L (16% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.65 (return a year 2.95% against 2.84%).
- Against the market: long side 2.03% a year (Sharpe 1.36), short side 0.82% (Sharpe 0.53; positive = its names lagged the market); long share 71%. Raw: long 3.03%, short -0.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.67% | 1.37 | 0.07 |
| mid | 20% | 0.57% | 0.49 | 0.08 |
| high | 21% | 0.60% | 0.59 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VNDA@2006-04-12 | VNDA | -0.124% | -4.4% | 98 |
| CREE@2004-01-02 | WOLF | -0.095% | -3.3% | 43 |
| DO@2004-01-02 | DO | -0.087% | -3.0% | 93 |
| ACXM@2004-01-02 | RAMP | -0.084% | -3.0% | 86 |
| BRKS@2004-01-02 | BRKS | 0.080% | 2.8% | 74 |
| ENTA@2013-03-21 | ENTA | 0.075% | 2.6% | 60 |
| BMRN@2004-01-02 | BMRN | 0.068% | 2.4% | 114 |
| RIG@2004-01-02 | RIG | -0.068% | -2.4% | 90 |
| LRCX@2004-01-02 | LRCX | 0.065% | 2.3% | 62 |
| STMP@2004-01-02 | STMP | 0.065% | 2.3% | 82 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.01276 | 95.9% | -1.2237% | -4.3% |  |
| 2020-04-29 | CLB@2004-01-02 | CLB | -0.04074 | 16.4% | -0.6691% | -2.4% |  |
| 2019-02-15 | DO@2004-01-02 | DO | -0.08291 | 7.8% | -0.6478% | -2.3% |  |
| 2020-03-06 | GCI@2004-01-02 | TGNA | -0.02283 | 26.5% | -0.6047% | -2.1% |  |
| 2020-04-29 | CROX@2006-02-08 | CROX | -0.05112 | 10.4% | -0.5304% | -1.9% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.02884 | -18.3% | -0.5292% | -1.9% |  |
| 2019-10-28 | ASPS@2009-08-10 | ASPS | -0.07061 | -7.5% | 0.5280% | 1.9% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.01625 | 31.1% | 0.5047% | 1.8% |  |
| 2015-10-28 | MXIM@2004-01-02 | MXIM | 0.05298 | 9.3% | 0.4905% | 1.7% |  |
| 2014-03-18 | AFOP@2004-01-02 | AFOP | 0.04979 | 9.0% | 0.4470% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.47 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **83,323**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
