# r2_fc31_cfo_resid_10q__fcf_h5

__fcf (free cash flow residualised on e) at DECAY 5.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.99** |
| Sharpe, gross, unsmoothed | 1.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.97 / 1.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.07 / 2.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 22% / 7% |
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 4.79 |
| IC t-stat (Newey-West, 10 lags) | 8.42 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0259 / 9.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.02 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -6.30 |
| annual return, net of 5 bps | 1.20% |
| daily turnover | 33.7% |
| cost-model cost a year | 29.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.78% / 1.77% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.99 | 1.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.99 | 1.87 |
| residual Sharpe after momentum and reversal | 1.97 | 1.93 |
| Sharpe, gross, returns clipped at ±30% | 2.07 | 1.99 |
| rank IC x 100 | 0.65 | 0.71 |
| IC t-stat | 8.42 | 9.28 |
| P&L t-stat, gross, unsmoothed | 6.02 | 5.38 |
| Sharpe, gross, best-net half-life | 1.99 | 1.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.45 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.99 | **1.97** | 0.03 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.99 | 1.97 | 0.03 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.12 | 0.05 | -0.03 | -0.02 | -0.05 | 0.03 | -0.03 | -0.04 | 0.07 | -0.03 | -0.03 | -0.03 | -0.05 | 0.05 | 0.04 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.43 | 1.99 | 1.20% | 4.25% | 33.7% |
| 2 | 0.36 | 1.50 | 0.85% | 2.59% | 20.6% |
| 5 | -0.12 | 1.12 | -0.18% | 1.72% | 13.7% |
| 10 | -0.33 | 0.83 | -0.45% | 1.37% | 10.8% |
| 20 | 0.06 | 0.70 | 0.08% | 0.64% | 5.1% |
| 40 | 0.12 | 0.61 | 0.18% | 0.46% | 3.6% |
| 60 | 0.12 | 0.57 | 0.19% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.41 | 0.34 | 0.23 | 0.27 | 0.21 | 0.21 | 0.22 | 0.12 | 0.13 | 0.16 | 0.07 | 0.06 | 0.06 | 0.02 | -0.03 | 0.02 | 0.14 | 0.03 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 2.03 | -0.12 | 2.03 | -0.12 | 2.03 | -0.12 |
| 2013 | 0.98 | 3.58 | 0.99 | 3.58 | 0.99 | 3.58 | 0.99 |
| 2014 | 0.29 | 1.77 | -0.10 | 1.77 | -0.10 | 1.77 | -0.10 |
| 2015 | 0.75 | 2.87 | 0.90 | 2.87 | 0.90 | 2.87 | 0.90 |
| 2016 | 0.82 | 3.19 | 1.30 | 3.19 | 1.30 | 3.19 | 1.30 |
| 2017 | 1.35 | 3.94 | 1.84 | 3.94 | 1.84 | 3.94 | 1.84 |
| 2018 | 0.87 | 2.21 | 0.54 | 2.21 | 0.54 | 2.21 | 0.54 |
| 2019 | 0.54 | 1.55 | -0.32 | 1.55 | -0.32 | 1.55 | -0.32 |
| 2020 | 0.24 | 1.50 | 0.62 | 1.50 | 0.62 | 1.50 | 0.62 |
| 2021 | 0.06 | 0.88 | -0.69 | 0.88 | -0.69 | 0.88 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.99

- Top 1% of name-days: 34% of the gross P&L (22% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 2.07 (return a year 5.63% against 5.55%).
- Against the market: long side 3.78% a year (Sharpe 1.68), short side 1.77% (Sharpe 0.75; positive = its names lagged the market); long share 68%. Raw: long 4.65%, short 0.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 3.65% | 1.80 | 0.12 |
| mid | 22% | 1.24% | 0.64 | 0.13 |
| high | 12% | 0.66% | 0.42 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.210% | 3.8% | 105 |
| CTRN@2005-05-18 | CTRN | 0.185% | 3.3% | 78 |
| AXSM@2015-11-19 | AXSM | -0.173% | -3.1% | 34 |
| DOMO@2018-06-29 | DOMO | 0.153% | 2.8% | 12 |
| CMTL@2004-01-02 | CMTL | 0.146% | 2.6% | 107 |
| NAV@2004-01-02 | NAV | 0.138% | 2.5% | 89 |
| BNFT@2013-09-18 | BNFT | 0.133% | 2.4% | 113 |
| MRVL@2004-01-02 | MRVL | -0.131% | -2.4% | 95 |
| FRAN@2011-07-22 | FRAN | -0.129% | -2.3% | 63 |
| LE@2014-04-07 | LE | -0.125% | -2.3% | 77 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.07725 | -29.9% | -2.3083% | -4.2% |  |
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.05078 | -32.2% | 1.6372% | 3.0% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.03123 | 46.8% | -1.4626% | -2.6% |  |
| 2020-03-18 | TROX@2012-06-18 | TROX | 0.05805 | -19.2% | -1.1161% | -2.0% |  |
| 2020-03-19 | HDS@2013-06-27 | HDS | -0.04615 | 23.6% | -1.0902% | -2.0% |  |
| 2020-03-18 | TRMR@2013-06-27 | TLRA | -0.04741 | -20.7% | 0.9809% | 1.8% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.04691 | 20.8% | 0.9774% | 1.8% |  |
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.04565 | 21.4% | -0.9769% | -1.8% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | -0.03654 | -26.6% | 0.9718% | 1.8% |  |
| 2018-03-20 | ARNA@2004-01-02 | ARNA | 0.03295 | 28.7% | 0.9449% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.05 | 0.46 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **74,769**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
