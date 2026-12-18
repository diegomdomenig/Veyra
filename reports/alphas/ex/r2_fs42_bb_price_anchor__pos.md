# r2_fs42_bb_price_anchor__pos

The main score only where the price is below the anchor (other names at 0).

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 13% / 24% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 11.0% |
| cost-model cost a year | 5.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.56% / -1.39% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.49.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.38 |
| residual Sharpe after momentum and reversal | 0.40 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.37 |
| rank IC x 100 | 0.01 | -0.03 |
| IC t-stat | 0.20 | -0.53 |
| P&L t-stat, gross, unsmoothed | 1.64 | 1.13 |
| Sharpe, gross, best-net half-life | 0.43 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.19 |
| best-net half-life | 5 | 60 |
| style R² | 0.09 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.40** | -0.20 | 0.31 | 0.09 |
| unsmoothed (h0) | 0.50 | 0.40 | -0.20 | 0.31 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.12 | 0.00 | -0.06 | -0.01 | 0.13 | -0.20 | -0.13 | -0.04 | -0.07 | 0.07 | 0.09 | 0.09 | 0.07 | -0.02 | 0.09 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.50 | -3.25% | 5.48% | 43.5% |
| 2 | -0.13 | 0.40 | -0.60% | 2.26% | 17.9% |
| 5 | 0.11 | 0.43 | 0.57% | 1.38% | 11.0% |
| 10 | 0.07 | 0.34 | 0.34% | 0.94% | 7.5% |
| 20 | -0.01 | 0.23 | -0.02% | 0.67% | 5.4% |
| 40 | 0.08 | 0.30 | 0.27% | 0.48% | 3.8% |
| 60 | 0.10 | 0.31 | 0.30% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | -0.01 | -0.02 | -0.05 | -0.02 | -0.03 | 0.03 | -0.02 | -0.04 | -0.00 | -0.00 | -0.03 | -0.06 | -0.04 | 0.02 | -0.02 | -0.03 | -0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.06 | -1.23 | 0.06 | -1.23 | 0.55 | 0.20 |
| 2013 | -0.03 | 0.39 | -0.82 | 0.39 | -0.82 | 1.45 | 1.05 |
| 2014 | -0.17 | 0.20 | -1.54 | 0.20 | -1.54 | 0.02 | -0.49 |
| 2015 | 0.16 | -0.23 | -1.74 | -0.23 | -1.74 | -0.13 | -0.58 |
| 2016 | 0.00 | 0.40 | -0.96 | 0.40 | -0.96 | 0.59 | 0.20 |
| 2017 | -0.12 | -0.10 | -0.99 | -0.10 | -0.99 | 0.03 | -0.30 |
| 2018 | 0.05 | 0.95 | -0.19 | 0.95 | -0.19 | -1.15 | -1.50 |
| 2019 | 0.17 | 1.67 | 0.43 | 1.67 | 0.43 | 1.13 | 0.75 |
| 2020 | 0.00 | 1.28 | 0.52 | 1.28 | 0.52 | 1.11 | 0.94 |
| 2021 | -0.02 | 0.26 | -1.10 | 0.26 | -1.10 | -0.10 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 67% of the gross P&L (13% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 2.33% against 2.47%).
- Against the market: long side 2.34% a year (Sharpe 0.52), short side 0.12% (Sharpe 0.03; positive = its names lagged the market); long share 95%. Raw: long 8.85%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.08% | -0.03 | 0.23 |
| mid | 47% | 1.17% | 0.37 | 0.29 |
| high | 56% | 1.38% | 0.37 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HIBB@2004-01-02 | HIBB | 0.260% | 10.5% | 430 |
| CLB@2004-01-02 | CLB | 0.253% | 10.3% | 873 |
| PAY@2005-04-29 | PAY | 0.228% | 9.2% | 79 |
| MYGN@2004-01-02 | MYGN | 0.220% | 8.9% | 410 |
| FBP@2004-01-02 | FBP | -0.220% | -8.9% | 395 |
| VRTS@2009-01-02 | VRTS | 0.213% | 8.6% | 678 |
| BBOX@2004-01-02 | BBOX | 0.199% | 8.1% | 181 |
| CRUS@2004-01-02 | CRUS | -0.187% | -7.6% | 336 |
| EAT@2004-01-02 | EAT | -0.186% | -7.5% | 621 |
| VLTR@2004-07-29 | VLTR | -0.186% | -7.5% | 189 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-02-14 | HIBB@2004-01-02 | HIBB | -0.29190 | -11.7% | 3.4238% | 13.9% |  |
| 2017-07-24 | HIBB@2004-01-02 | HIBB | 0.04877 | -33.5% | -1.6340% | -6.6% |  |
| 2017-02-09 | VSTO@2015-02-10 | VSTO | 0.08679 | -18.6% | -1.6151% | -6.6% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.02969 | 51.9% | 1.5397% | 6.2% |  |
| 2017-12-01 | AMWD@2004-01-02 | AMWD | -0.05220 | 28.2% | -1.4728% | -6.0% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | -0.10300 | 12.4% | -1.2771% | -5.2% |  |
| 2020-11-06 | DBX@2018-03-23 | DBX | -0.24576 | -4.8% | 1.1909% | 4.8% |  |
| 2013-04-10 | LSI@2004-01-02 | LSI | 0.12592 | 8.9% | 1.1184% | 4.5% |  |
| 2020-09-16 | LTR@2004-01-02 | L | 0.22846 | 4.7% | 1.0845% | 4.4% |  |
| 2020-09-21 | LTR@2004-01-02 | L | 0.20316 | -5.1% | -1.0355% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.10 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **57,080**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
