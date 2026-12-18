# r2_fs29_cover_vs_bs_gap__ctrl_ni

Control: -ln(cover count / cover count 4 filings earlier), one-year net issuance from cover counts, kept until the next filing.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / -0.60% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.16 |
| residual Sharpe after momentum and reversal | 0.59 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.20 |
| rank IC x 100 | 0.07 | 0.44 |
| IC t-stat | 0.49 | 2.28 |
| P&L t-stat, gross, unsmoothed | 0.72 | 0.48 |
| Sharpe, gross, best-net half-life | 0.21 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.01 |
| best-net half-life | 2 | 0 |
| style R² | 0.67 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.59** | -0.38 | -0.04 | 0.33 |
| unsmoothed (h0) | 0.23 | 0.59 | -0.38 | -0.04 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | -0.42 | 0.02 | 0.01 | -0.20 | -0.55 | 0.06 | -0.49 | 0.09 | 0.40 | 0.42 | 0.54 | 0.42 | -0.41 | 0.67 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.23 | 0.04% | 0.42% | 3.3% |
| 2 | 0.02 | 0.21 | 0.05% | 0.35% | 2.7% |
| 5 | 0.00 | 0.19 | 0.00% | 0.32% | 2.6% |
| 10 | 0.01 | 0.19 | 0.02% | 0.31% | 2.5% |
| 20 | -0.00 | 0.18 | -0.01% | 0.30% | 2.4% |
| 40 | -0.01 | 0.17 | -0.04% | 0.30% | 2.4% |
| 60 | -0.04 | 0.15 | -0.11% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.06 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.05 | 0.05 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.05 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 0.77 | 0.40 | 0.77 | 0.40 | 0.75 | 0.42 |
| 2013 | 0.48 | 0.68 | 0.30 | 0.68 | 0.30 | 0.86 | 0.52 |
| 2014 | -0.20 | -0.52 | -0.87 | -0.52 | -0.87 | -0.56 | -0.86 |
| 2015 | -0.51 | -0.07 | -0.29 | -0.07 | -0.29 | -0.11 | -0.31 |
| 2016 | 0.87 | 2.24 | 2.03 | 2.24 | 2.03 | 2.17 | 1.98 |
| 2017 | -0.30 | -0.87 | -1.14 | -0.87 | -1.14 | -0.91 | -1.15 |
| 2018 | -0.06 | -0.18 | -0.42 | -0.18 | -0.42 | -0.27 | -0.49 |
| 2019 | -0.10 | 0.39 | 0.19 | 0.39 | 0.19 | 0.36 | 0.17 |
| 2020 | -0.88 | -1.28 | -1.45 | -1.28 | -1.45 | -1.35 | -1.50 |
| 2021 | 0.84 | 1.64 | 1.46 | 1.64 | 1.46 | 1.69 | 1.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: 88% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.60% against 0.71%).
- Against the market: long side 1.27% a year (Sharpe 0.81), short side -0.59% (Sharpe -0.29; positive = its names lagged the market); long share 185%. Raw: long 9.14%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.46% | 0.38 | 0.34 |
| mid | 40% | 0.29% | 0.17 | 0.36 |
| high | -5% | -0.04% | -0.03 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.156% | -21.9% | 2368 |
| UBNT@2011-10-14 | UI | 0.102% | 14.4% | 2300 |
| AMZN@2004-01-02 | AMZN | -0.077% | -10.8% | 2517 |
| USNA@2004-01-02 | USNA | 0.076% | 10.6% | 2364 |
| ALNY@2004-05-28 | ALNY | -0.065% | -9.1% | 2517 |
| REGN@2004-01-02 | REGN | -0.064% | -9.0% | 470 |
| TRGP@2010-12-07 | TRGP | 0.063% | 8.8% | 1934 |
| MANH@2004-01-02 | MANH | 0.062% | 8.8% | 2366 |
| TSE@2014-06-12 | TSE | 0.060% | 8.5% | 1221 |
| HUN@2005-02-11 | HUN | 0.060% | 8.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00212 | 199.7% | 0.4228% | 5.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00230 | 172.2% | 0.3964% | 5.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00100 | 295.4% | 0.2946% | 4.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00124 | 230.9% | 0.2871% | 4.0% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.00448 | 55.4% | -0.2482% | -3.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00186 | 124.5% | 0.2319% | 3.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00240 | 92.4% | 0.2215% | 3.1% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00292 | 71.9% | 0.2104% | 3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00120 | 168.1% | -0.2016% | -2.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00226 | 88.3% | 0.1997% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.05 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **10,348**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
