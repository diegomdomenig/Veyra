# r2_fs42_bb_price_anchor__band5

Leg: 1 where the close of t-1 is within 5% of the anchor, 0 for other anchor names.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.69 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.49 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 14% / 21% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.73% / -1.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.33 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.25 | 0.15 |
| residual Sharpe after momentum and reversal | 0.69 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.38 |
| rank IC x 100 | -0.04 | 0.13 |
| IC t-stat | -0.29 | 0.92 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.53 |
| Sharpe, gross, best-net half-life | 0.29 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.17 |
| best-net half-life | 40 | 40 |
| style R² | 0.10 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.45 | **0.69** | -0.10 | -0.12 | 0.07 |
| unsmoothed (h0) | 0.25 | 0.48 | -0.09 | -0.14 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.02 | -0.07 | 0.03 | 0.02 | -0.03 | -0.27 | 0.06 | -0.12 | -0.07 | 0.15 | 0.09 | 0.10 | 0.06 | -0.09 | 0.10 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.60 | 0.25 | -4.12% | 4.51% | 35.8% |
| 2 | -0.63 | 0.31 | -1.58% | 2.11% | 16.8% |
| 5 | -0.23 | 0.45 | -0.57% | 1.42% | 11.2% |
| 10 | -0.22 | 0.33 | -0.52% | 1.05% | 8.4% |
| 20 | -0.32 | 0.19 | -0.70% | 0.86% | 6.9% |
| 40 | -0.14 | 0.29 | -0.28% | 0.65% | 5.1% |
| 60 | -0.29 | 0.13 | -0.58% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.11 | -0.09 | -0.18 | -0.11 | -0.03 | -0.03 | -0.05 | 0.08 | 0.11 | 0.09 | -0.06 | 0.02 | 0.00 | 0.13 | 0.02 | 0.08 | 0.08 | 0.03 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.15 | 1.17 | 0.36 | 1.21 | -1.00 | 0.90 | 0.42 |
| 2013 | -0.78 | -0.56 | -1.31 | -0.45 | -2.57 | -1.05 | -1.53 |
| 2014 | -0.32 | 0.26 | -0.65 | 0.08 | -2.38 | 1.45 | 0.93 |
| 2015 | 0.19 | 1.10 | 0.21 | 1.33 | -1.14 | 1.19 | 0.71 |
| 2016 | -0.46 | 0.51 | -0.35 | 0.17 | -2.33 | -0.67 | -1.18 |
| 2017 | -0.35 | -0.63 | -1.39 | -1.16 | -3.17 | -0.56 | -1.01 |
| 2018 | -0.20 | -0.48 | -1.18 | -0.18 | -2.25 | -0.76 | -1.14 |
| 2019 | -0.19 | 0.98 | 0.16 | -0.16 | -2.35 | 2.62 | 2.12 |
| 2020 | 0.08 | 0.93 | 0.44 | 0.35 | -0.99 | -0.18 | -0.53 |
| 2021 | 0.45 | 0.90 | 0.33 | 1.18 | -0.51 | 0.56 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.45

- Top 1% of name-days: 96% of the gross P&L (14% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.17% against 1.10%).
- Against the market: long side 1.76% a year (Sharpe 0.57), short side -0.66% (Sharpe -0.27; positive = its names lagged the market); long share 160%. Raw: long 9.65%, short -8.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.31% | 0.24 | 0.22 |
| mid | -7% | -0.08% | -0.05 | 0.30 |
| high | 79% | 0.86% | 0.48 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WDR@2004-01-02 |  | -0.128% | -11.7% | 2336 |
| AMGN@2004-01-02 | AMGN | 0.126% | 11.4% | 2088 |
| QDEL@2004-01-02 | QDEL | 0.114% | 10.4% | 720 |
| FII@2004-01-02 | FHI | 0.110% | 10.0% | 1088 |
| AAON@2004-01-02 | AAON | 0.108% | 9.8% | 1410 |
| FCNCA@2004-01-02 | FCNCA | -0.104% | -9.5% | 401 |
| WFSL@2004-01-02 | WAFD | 0.104% | 9.5% | 1557 |
| MATW@2004-01-02 | MATW | -0.103% | -9.4% | 2196 |
| SIGI@2004-01-02 | SIGI | 0.103% | 9.4% | 2310 |
| GNTX@2004-01-02 | GNTX | -0.094% | -8.6% | 1317 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-06 | WFSL@2004-01-02 | WAFD | 0.07519 | 9.5% | 0.7113% | 6.5% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.01178 | 46.9% | -0.5522% | -5.0% |  |
| 2020-03-26 | AAON@2004-01-02 | AAON | 0.03725 | 13.2% | 0.4932% | 4.5% |  |
| 2020-11-06 | UEIC@2004-01-02 | UEIC | 0.04364 | 10.7% | 0.4660% | 4.2% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00600 | 76.6% | -0.4593% | -4.2% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | 0.01369 | -33.4% | -0.4569% | -4.2% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00461 | 85.2% | -0.3927% | -3.6% |  |
| 2019-06-10 | DATA@2013-05-17 | DATA | 0.01159 | 33.7% | 0.3907% | 3.6% |  |
| 2020-10-30 | ARC@2004-02-12 | HTH | 0.05229 | 7.3% | 0.3813% | 3.5% |  |
| 2018-04-27 | FLEX@2004-01-02 | FLEX | 0.01699 | -21.7% | -0.3685% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 157% of the gross P&L (15% of the absolute contributions); top 10 names: -53%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.72% against 0.64%).
- Against the market: long side 1.22% a year (Sharpe 0.34), short side -0.58% (Sharpe -0.21; positive = its names lagged the market); long share 191%. Raw: long 9.11%, short -8.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.13% | -0.09 | 0.22 |
| mid | -79% | -0.50% | -0.31 | 0.30 |
| high | 199% | 1.28% | 0.64 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WDR@2004-01-02 |  | -0.175% | -27.3% | 2227 |
| QLYS@2012-09-28 | QLYS | -0.162% | -25.2% | 461 |
| MTD@2004-01-02 | MTD | -0.156% | -24.2% | 1290 |
| AAPL@2004-01-02 | AAPL | -0.153% | -23.8% | 889 |
| WLP@2004-01-02 | ANTM | 0.143% | 22.2% | 1971 |
| WFSL@2004-01-02 | WAFD | 0.135% | 21.0% | 1488 |
| QDEL@2004-01-02 | QDEL | 0.135% | 21.0% | 670 |
| LCC@2005-09-27 | AAL | 0.120% | 18.7% | 641 |
| ADBE@2004-01-02 | ADBE | -0.115% | -17.9% | 1839 |
| QRVO@2015-01-02 | QRVO | -0.113% | -17.5% | 1010 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | SWKS@2004-01-02 | SWKS | 0.06685 | -18.2% | -1.2162% | -18.9% |  |
| 2020-03-16 | ADBE@2004-01-02 | ADBE | 0.06664 | -14.7% | -0.9826% | -15.3% |  |
| 2020-03-20 | MTD@2004-01-02 | MTD | 0.08641 | -10.6% | -0.9140% | -14.2% |  |
| 2020-03-16 | SLM@2004-01-02 | SLM | 0.04857 | -17.8% | -0.8645% | -13.5% |  |
| 2020-03-24 | CFCO@2016-07-20 | FG | 0.10342 | 8.0% | 0.8308% | 12.9% |  |
| 2020-03-16 | AAPL@2004-01-02 | AAPL | 0.05918 | -12.9% | -0.7613% | -11.9% |  |
| 2020-03-26 | AAON@2004-01-02 | AAON | 0.05634 | 13.2% | 0.7459% | 11.6% |  |
| 2020-03-25 | AAON@2004-01-02 | AAON | 0.10686 | -6.0% | -0.6437% | -10.0% |  |
| 2020-03-26 | SWKS@2004-01-02 | SWKS | 0.06996 | 8.9% | 0.6246% | 9.7% |  |
| 2021-01-06 | WFSL@2004-01-02 | WAFD | 0.06479 | 9.5% | 0.6129% | 9.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.23 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **56,352**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
