# r2_fs42_bb_price_anchor__below10

Leg: 1 where the close of t-1 is 0-10% below the anchor (the firm paid a little more than today's price), 0 for other anchor names.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.40** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.64 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.43 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 142% / 15% / -14% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.79 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.22 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.68% / -0.82% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.23 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.07 | -0.17 |
| residual Sharpe after momentum and reversal | 0.64 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.28 |
| rank IC x 100 | -0.13 | -0.13 |
| IC t-stat | -0.79 | -0.87 |
| P&L t-stat, gross, unsmoothed | -0.22 | -0.56 |
| Sharpe, gross, best-net half-life | 0.36 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | -0.09 |
| best-net half-life | 40 | 40 |
| style R² | 0.17 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.40 | **0.64** | -0.16 | -0.10 | 0.09 |
| unsmoothed (h0) | -0.07 | 0.08 | -0.15 | -0.06 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.01 | -0.13 | 0.03 | 0.02 | -0.03 | -0.36 | 0.13 | -0.21 | -0.07 | 0.20 | 0.13 | 0.12 | 0.12 | -0.17 | 0.17 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.73 | -0.07 | -5.14% | 4.69% | 37.2% |
| 2 | -0.72 | 0.14 | -2.01% | 2.16% | 17.1% |
| 5 | -0.21 | 0.40 | -0.59% | 1.43% | 11.4% |
| 10 | -0.10 | 0.38 | -0.26% | 1.05% | 8.3% |
| 20 | -0.09 | 0.33 | -0.24% | 0.85% | 6.8% |
| 40 | -0.00 | 0.36 | -0.01% | 0.63% | 5.0% |
| 60 | -0.18 | 0.19 | -0.41% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.08 | 0.10 | -0.09 | -0.08 | -0.17 | 0.08 | -0.02 | -0.02 | 0.07 | -0.03 | 0.15 | 0.20 | 0.17 | 0.22 | 0.05 | -0.01 | -0.03 | 0.00 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.96 | 2.01 | 1.25 | 0.81 | -1.14 | 0.88 | 0.44 |
| 2013 | -0.33 | 0.66 | 0.02 | 0.42 | -1.22 | 0.02 | -0.41 |
| 2014 | 0.35 | 1.01 | 0.20 | 1.26 | -0.92 | 1.43 | 0.97 |
| 2015 | -0.96 | -0.72 | -1.47 | -0.24 | -2.43 | -0.25 | -0.67 |
| 2016 | -0.99 | 0.01 | -0.91 | -1.48 | -3.95 | -0.21 | -0.67 |
| 2017 | 0.40 | 0.27 | -0.41 | 0.07 | -1.74 | 1.84 | 1.43 |
| 2018 | -1.62 | -1.59 | -2.24 | -3.08 | -4.86 | -1.83 | -2.19 |
| 2019 | -0.07 | 1.05 | 0.30 | 0.40 | -1.64 | 1.69 | 1.27 |
| 2020 | -0.31 | 0.19 | -0.27 | 0.42 | -0.88 | -0.33 | -0.60 |
| 2021 | 1.28 | 1.20 | 0.77 | 0.16 | -1.22 | 1.04 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.40

- Top 1% of name-days: 142% of the gross P&L (15% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.16% against 1.10%).
- Against the market: long side 1.20% a year (Sharpe 0.37), short side -0.10% (Sharpe -0.04; positive = its names lagged the market); long share 109%. Raw: long 9.08%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.19% | 0.13 | 0.23 |
| mid | 28% | 0.31% | 0.17 | 0.31 |
| high | 54% | 0.60% | 0.31 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QDEL@2004-01-02 | QDEL | 0.196% | 17.9% | 720 |
| AAWW@2006-05-31 | AAWW | 0.178% | 16.2% | 1754 |
| WDR@2004-01-02 |  | -0.176% | -16.0% | 2336 |
| AMGN@2004-01-02 | AMGN | 0.153% | 13.9% | 2088 |
| NTGR@2004-01-02 | NTGR | -0.140% | -12.8% | 1303 |
| LOGM@2009-07-01 | LOGM | -0.128% | -11.6% | 1706 |
| FDS@2004-01-02 | FDS | 0.126% | 11.5% | 2366 |
| CSCO@2004-01-02 | CSCO | -0.123% | -11.2% | 2126 |
| CLX@2004-01-02 | CLX | -0.122% | -11.1% | 920 |
| FCNCA@2004-01-02 | FCNCA | -0.115% | -10.5% | 401 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-18 | CRMT@2004-01-02 | CRMT | -0.02321 | -35.2% | 0.8178% | 7.5% |  |
| 2020-09-23 | ARC@2004-02-12 | HTH | 0.06069 | 12.5% | 0.7574% | 6.9% |  |
| 2020-03-24 | CRMT@2004-01-02 | CRMT | -0.02595 | 25.6% | -0.6645% | -6.1% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.01403 | 46.9% | -0.6575% | -6.0% |  |
| 2017-03-01 | PANW@2012-07-20 | PANW | 0.02680 | -24.2% | -0.6473% | -5.9% |  |
| 2021-02-16 | CBOE@2010-06-15 | CBOE | 0.07583 | 8.3% | 0.6320% | 5.8% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.04968 | 12.4% | 0.6160% | 5.6% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | -0.01167 | 50.4% | -0.5887% | -5.4% |  |
| 2020-10-27 | HSTM@2004-01-02 | HSTM | 0.07179 | -7.6% | -0.5422% | -4.9% |  |
| 2020-03-24 | DDS@2004-01-02 | DDS | 0.01600 | 32.3% | 0.5175% | 4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: -306% of the gross P&L (16% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.16% against -0.20%).
- Against the market: long side 0.32% a year (Sharpe 0.09), short side -0.52% (Sharpe -0.19; positive = its names lagged the market); long share -161%. Raw: long 8.21%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | -0.10% | -0.06 | 0.23 |
| mid | 71% | -0.14% | -0.07 | 0.31 |
| high | -21% | 0.04% | 0.02 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WDR@2004-01-02 |  | -0.190% | 96.6% | 2227 |
| LH@2004-01-02 | LH | 0.174% | -88.6% | 1073 |
| CLX@2004-01-02 | CLX | -0.150% | 76.4% | 879 |
| LSI@2004-01-02 | LSI | -0.138% | 70.1% | 501 |
| ENR@2004-01-02 | EPC | 0.137% | -69.8% | 709 |
| TGT@2004-01-02 | TGT | 0.135% | -68.9% | 1711 |
| LCC@2005-09-27 | AAL | 0.135% | -68.9% | 641 |
| ANK@2004-01-02 | ATNI | -0.132% | 67.2% | 187 |
| ORCL@2004-01-02 | ORCL | 0.130% | -66.0% | 2517 |
| CSCO@2004-01-02 | CSCO | -0.129% | 65.5% | 2100 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-18 | QLYS@2012-09-28 | QLYS | 0.06551 | 18.7% | 1.2228% | -62.4% |  |
| 2020-03-20 | MTD@2004-01-02 | MTD | 0.09636 | -10.6% | -1.0193% | 52.0% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.07386 | 12.4% | 0.9159% | -46.7% |  |
| 2021-02-09 | FDS@2004-01-02 | FDS | 0.37349 | -2.3% | -0.8553% | 43.6% |  |
| 2020-03-20 | MOT@2004-01-02 | MSI | 0.09433 | -8.8% | -0.8260% | 42.1% |  |
| 2020-03-20 | KLIC@2004-01-02 | KLIC | 0.09611 | -7.8% | -0.7480% | 38.1% |  |
| 2020-03-20 | AAON@2004-01-02 | AAON | 0.09625 | -7.7% | -0.7399% | 37.7% |  |
| 2017-03-01 | PANW@2012-07-20 | PANW | 0.03060 | -24.2% | -0.7391% | 37.7% |  |
| 2012-02-16 | NTAP@2004-01-02 | NTAP | 0.10270 | 7.2% | 0.7365% | -37.6% |  |
| 2020-03-16 | SWKS@2004-01-02 | SWKS | 0.03867 | -18.2% | -0.7034% | 35.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.63 | 0.06 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **56,366**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
