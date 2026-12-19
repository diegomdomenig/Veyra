# r2_fc34_tenq_news_composite__h3

The main at DECAY 3 (from FC31-FC33, as __h5); other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.24** |
| Sharpe, gross, unsmoothed | 1.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.26 / 1.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.30 / 1.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 14% / -7% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 4.06 |
| IC t-stat (Newey-West, 10 lags) | 5.90 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0187 / 5.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.24 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.24 | 0.86 |
| residual Sharpe after momentum and reversal | 1.26 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 0.91 |
| rank IC x 100 | 0.54 | 0.51 |
| IC t-stat | 5.90 | 5.52 |
| P&L t-stat, gross, unsmoothed | 3.64 | 2.60 |
| Sharpe, gross, best-net half-life | 0.40 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.24 | **1.26** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.24 | 1.26 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.00 | -0.09 | 0.00 | -0.00 | -0.01 | -0.03 | 0.07 | -0.21 | 0.03 | 0.08 | 0.03 | 0.09 | 0.06 | 0.06 | 0.08 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 1.24 | -1.31% | 3.34% | 26.5% |
| 2 | -0.63 | 0.79 | -0.88% | 1.90% | 15.1% |
| 5 | -0.70 | 0.60 | -0.92% | 1.60% | 12.7% |
| 10 | -0.75 | 0.44 | -1.05% | 1.52% | 12.1% |
| 20 | -0.54 | 0.45 | -0.81% | 1.27% | 10.1% |
| 40 | -0.00 | 0.41 | -0.00% | 0.41% | 3.2% |
| 60 | 0.02 | 0.40 | 0.04% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.26 | 0.19 | 0.09 | 0.01 | -0.01 | 0.01 | 0.13 | 0.16 | 0.06 | 0.11 | -0.02 | -0.08 | 0.07 | 0.03 | 0.04 | -0.04 | -0.05 | 0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.15 | -1.80 | 0.15 | -1.80 | 1.27 | 0.87 |
| 2013 | 0.27 | 0.73 | -1.70 | 0.73 | -1.70 | 1.51 | 1.00 |
| 2014 | 0.08 | 0.11 | -2.09 | 0.11 | -2.09 | 1.12 | 0.60 |
| 2015 | 0.48 | 2.35 | 0.05 | 2.35 | 0.05 | 1.46 | 1.04 |
| 2016 | 0.72 | 0.86 | -1.19 | 0.86 | -1.19 | 0.32 | -0.10 |
| 2017 | 1.65 | 4.09 | 2.22 | 4.09 | 2.22 | 0.18 | -0.20 |
| 2018 | 0.89 | 1.73 | 0.00 | 1.73 | 0.00 | 0.98 | 0.61 |
| 2019 | 0.20 | 0.19 | -1.80 | 0.19 | -1.80 | -0.45 | -0.85 |
| 2020 | 0.54 | 0.53 | -1.13 | 0.53 | -1.13 | -2.26 | -2.58 |
| 2021 | 0.49 | 1.78 | -0.47 | 1.78 | -0.47 | 1.28 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.24

- Top 1% of name-days: -9% of the gross P&L (14% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 2.17% against 2.09%).
- Against the market: long side 1.67% a year (Sharpe 1.18), short side 0.44% (Sharpe 0.31; positive = its names lagged the market); long share 79%. Raw: long 2.66%, short -0.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.36% | 1.24 | 0.07 |
| mid | 14% | 0.30% | 0.28 | 0.08 |
| high | 21% | 0.44% | 0.46 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CREE@2004-01-02 | WOLF | -0.093% | -4.4% | 43 |
| ENTA@2013-03-21 | ENTA | 0.087% | 4.1% | 60 |
| DO@2004-01-02 | DO | -0.078% | -3.7% | 93 |
| BRKS@2004-01-02 | BRKS | 0.077% | 3.7% | 74 |
| SGMS@2004-01-02 | SGMS | -0.076% | -3.6% | 103 |
| CEMP@2012-02-03 | CEMP | -0.069% | -3.3% | 18 |
| HZNP@2011-07-28 | HZNP | -0.068% | -3.2% | 74 |
| BMRN@2004-01-02 | BMRN | 0.066% | 3.1% | 114 |
| LRCX@2004-01-02 | LRCX | 0.064% | 3.1% | 62 |
| VNDA@2006-04-12 | VNDA | -0.062% | -3.0% | 98 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00665 | 95.9% | -0.6378% | -3.1% |  |
| 2020-04-29 | CROX@2006-02-08 | CROX | -0.05272 | 10.4% | -0.5470% | -2.6% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.01683 | 31.1% | 0.5225% | 2.5% |  |
| 2019-02-15 | DO@2004-01-02 | DO | -0.06669 | 7.8% | -0.5210% | -2.5% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.06235 | -8.3% | 0.5202% | 2.5% |  |
| 2020-03-06 | GCI@2004-01-02 | TGNA | -0.01920 | 26.5% | -0.5086% | -2.4% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00876 | 57.2% | -0.5012% | -2.4% |  |
| 2014-02-18 | CRAY@2004-01-02 | CRAY | 0.03282 | -13.6% | -0.4467% | -2.1% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.02321 | -18.3% | -0.4259% | -2.0% |  |
| 2020-04-30 | LRCX@2004-01-02 | LRCX | -0.04635 | -8.8% | 0.4090% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.86 | 0.30 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **82,560**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
