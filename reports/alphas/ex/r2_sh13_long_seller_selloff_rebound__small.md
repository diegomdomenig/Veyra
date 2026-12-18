# r2_sh13_long_seller_selloff_rebound__small

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 3, traded in the less liquid half only (63-session dollar volume through t-1; catalogue: stronger in half S).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 215% / 19% / -12% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.52 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.60 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -1.61 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 8.9% |
| cost-model cost a year | 4.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.07% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.82 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.82 |
| residual Sharpe after momentum and reversal | 0.45 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.92 |
| rank IC x 100 | 0.06 | 0.17 |
| IC t-stat | 0.52 | 1.31 |
| P&L t-stat, gross, unsmoothed | 2.21 | 2.31 |
| Sharpe, gross, best-net half-life | 0.40 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.12 |
| best-net half-life | 40 | 20 |
| style R² | 0.34 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.45** | 0.02 | 0.50 | 0.40 |
| unsmoothed (h0) | 0.85 | 0.45 | 0.02 | 0.50 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.22 | 0.04 | -0.05 | 0.00 | 0.22 | -0.34 | -0.40 | -0.09 | -0.15 | 0.14 | 0.21 | 0.12 | 0.18 | -0.02 | 0.34 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.60 | 0.85 | -7.67% | 9.94% | 78.9% |
| 2 | -1.18 | 0.72 | -3.09% | 4.71% | 37.4% |
| 5 | -0.64 | 0.66 | -1.56% | 2.91% | 23.1% |
| 10 | -0.35 | 0.64 | -0.80% | 2.03% | 16.1% |
| 20 | -0.21 | 0.55 | -0.46% | 1.47% | 11.7% |
| 40 | -0.19 | 0.40 | -0.44% | 1.12% | 8.9% |
| 60 | -0.24 | 0.28 | -0.56% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.07 | 0.01 | 0.05 | 0.09 | 0.11 | 0.09 | 0.08 | 0.15 | 0.21 | 0.33 | 0.31 | 0.28 | 0.25 | 0.24 | 0.19 | 0.20 | 0.13 | 0.15 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 2.34 | -2.27 | 2.34 | -2.27 | 0.52 | -0.20 |
| 2013 | -0.30 | 1.90 | -3.66 | 1.90 | -3.66 | -1.22 | -2.08 |
| 2014 | 0.45 | 0.56 | -3.68 | 0.56 | -3.68 | 0.18 | -0.43 |
| 2015 | 0.06 | 0.35 | -3.57 | 0.35 | -3.57 | -1.54 | -2.04 |
| 2016 | -0.75 | -1.19 | -5.65 | -1.19 | -5.65 | 0.93 | 0.24 |
| 2017 | 0.48 | 2.04 | -2.29 | 2.04 | -2.29 | 1.21 | 0.40 |
| 2018 | 0.13 | 1.69 | -2.58 | 1.69 | -2.58 | 0.22 | -0.49 |
| 2019 | 0.05 | 0.04 | -4.56 | 0.04 | -4.56 | 1.72 | 0.99 |
| 2020 | 0.39 | 1.77 | -0.01 | 1.77 | -0.01 | 1.06 | 0.70 |
| 2021 | -0.18 | -0.65 | -3.68 | -0.65 | -3.68 | 1.00 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 215% of the gross P&L (19% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.64% against 2.51%).
- Against the market: long side 2.56% a year (Sharpe 0.81), short side -0.05% (Sharpe -0.03; positive = its names lagged the market); long share 102%. Raw: long 10.44%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.06% | 0.51 | 0.66 |
| mid | 58% | 1.45% | 0.82 | 0.34 |
| high | 0% | 0.00% | 0.01 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPET@2004-01-02 | TELL | -0.081% | -3.2% | 519 |
| PCR@2004-01-02 | TPC | 0.081% | 3.2% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.080% | -3.2% | 901 |
| LXU@2004-01-02 | LXU | -0.079% | -3.2% | 1592 |
| RARX@2016-10-26 | RARX | 0.076% | 3.0% | 138 |
| OSG@2004-01-02 | OSG | -0.075% | -3.0% | 210 |
| ALLK@2018-07-19 | ALLK | -0.074% | -3.0% | 482 |
| YELL@2004-01-02 | YRCW | -0.074% | -2.9% | 1383 |
| VKTX@2015-04-29 | VKTX | 0.072% | 2.9% | 295 |
| ZGNX@2010-11-23 | ZGNX | -0.070% | -2.8% | 1333 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00749 | 101.1% | 0.7570% | 3.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00723 | -89.9% | -0.6498% | -2.6% | yes |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00971 | -61.9% | -0.6014% | -2.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00687 | 87.3% | 0.5996% | 2.4% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00781 | -62.2% | -0.4857% | -1.9% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00897 | -54.0% | -0.4846% | -1.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00525 | 86.9% | 0.4559% | 1.8% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00775 | -58.4% | -0.4526% | -1.8% |  |
| 2015-06-15 | TRAK@2005-12-13 | TRAK | 0.00716 | 58.0% | 0.4155% | 1.7% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00607 | 66.0% | 0.4009% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.03 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **42,702**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
