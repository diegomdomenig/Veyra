# r2_fs42_bb_price_anchor__near_sig

-|gap| / (63-session volatility of t-1 x sqrt(63)): proximity in units of the stock's quarterly volatility (not a low-volatility proxy).

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.55 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.24 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 20% / -80% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.78 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / -0.77% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.08 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.07 | -0.05 |
| residual Sharpe after momentum and reversal | 0.55 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.08 |
| rank IC x 100 | -0.03 | -0.02 |
| IC t-stat | -0.78 | -0.43 |
| P&L t-stat, gross, unsmoothed | 0.20 | -0.15 |
| Sharpe, gross, best-net half-life | 0.22 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.21 |
| best-net half-life | 10 | 10 |
| style R² | 0.14 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.24 | **0.55** | -0.13 | -0.19 | 0.11 |
| unsmoothed (h0) | 0.07 | 0.43 | -0.12 | -0.29 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.14 | -0.10 | 0.06 | 0.03 | -0.10 | -0.22 | 0.23 | -0.12 | -0.06 | 0.07 | -0.02 | 0.02 | 0.02 | -0.08 | 0.14 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.07 | -2.61% | 2.57% | 20.4% |
| 2 | -0.30 | 0.19 | -0.87% | 1.19% | 9.4% |
| 5 | -0.14 | 0.24 | -0.40% | 0.83% | 6.6% |
| 10 | -0.12 | 0.22 | -0.32% | 0.64% | 5.1% |
| 20 | -0.15 | 0.16 | -0.36% | 0.50% | 4.0% |
| 40 | -0.23 | 0.06 | -0.51% | 0.41% | 3.3% |
| 60 | -0.31 | -0.02 | -0.66% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.02 | -0.01 | -0.02 | -0.01 | 0.01 | 0.00 | -0.01 | 0.02 | 0.02 | 0.00 | 0.03 | 0.04 | 0.05 | 0.00 | 0.01 | 0.03 | 0.01 | -0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 2.13 | 1.64 | 2.36 | 1.05 | 1.99 | 1.59 |
| 2013 | 0.05 | 0.61 | 0.14 | 0.63 | -0.48 | 0.53 | 0.12 |
| 2014 | 0.01 | 0.11 | -0.48 | -0.03 | -1.52 | 0.38 | -0.12 |
| 2015 | 0.11 | 0.64 | 0.19 | 0.61 | -0.69 | 0.62 | 0.25 |
| 2016 | -0.18 | -0.35 | -0.85 | -0.65 | -1.93 | -0.38 | -0.80 |
| 2017 | -0.20 | 0.41 | -0.08 | -0.24 | -1.40 | 0.44 | 0.02 |
| 2018 | -0.14 | -0.82 | -1.25 | -1.04 | -2.13 | -1.12 | -1.48 |
| 2019 | -0.18 | 0.27 | -0.19 | 0.27 | -0.91 | 0.53 | 0.16 |
| 2020 | -0.04 | -0.08 | -0.31 | -0.45 | -0.91 | -0.13 | -0.36 |
| 2021 | 0.03 | 0.25 | -0.06 | 0.37 | -0.44 | 0.05 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.24

- Top 1% of name-days: 67% of the gross P&L (20% of the absolute contributions); top 10 names: -80%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.65% against 0.68%).
- Against the market: long side 1.38% a year (Sharpe 0.53), short side -0.72% (Sharpe -0.29; positive = its names lagged the market); long share 209%. Raw: long 9.27%, short -8.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.43% | 0.34 | 0.22 |
| mid | 1% | 0.01% | 0.01 | 0.31 |
| high | 35% | 0.24% | 0.11 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | -0.177% | -26.0% | 1592 |
| VRTS@2009-01-02 | VRTS | -0.156% | -23.0% | 2179 |
| NTAP@2004-01-02 | NTAP | -0.142% | -20.9% | 2517 |
| AAWW@2006-05-31 | AAWW | 0.137% | 20.3% | 2431 |
| HTI@2004-11-01 | HALO | -0.129% | -19.0% | 414 |
| EDMC@2009-10-02 | EDMC | 0.128% | 18.9% | 147 |
| UEIC@2004-01-02 | UEIC | -0.105% | -15.4% | 2217 |
| IPGP@2006-12-13 | IPGP | -0.103% | -15.2% | 1220 |
| FII@2004-01-02 | FHI | 0.100% | 14.8% | 2172 |
| TNET@2014-03-27 | TNET | -0.098% | -14.5% | 1674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.01106 | -48.9% | 0.5412% | 8.0% |  |
| 2020-03-24 | DXC@2017-04-03 | DXC | -0.01137 | 40.2% | -0.4573% | -6.8% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00890 | 50.4% | 0.4490% | 6.6% |  |
| 2020-03-17 | AAWW@2006-05-31 | AAWW | 0.01582 | 26.6% | 0.4211% | 6.2% |  |
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.01356 | 29.2% | 0.3961% | 5.8% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | 0.01168 | -33.4% | -0.3901% | -5.8% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | -0.01138 | 33.9% | -0.3864% | -5.7% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.00821 | 46.9% | -0.3850% | -5.7% |  |
| 2012-04-10 | VPHM@2004-01-02 | VPHM | -0.01743 | -21.6% | 0.3760% | 5.5% |  |
| 2020-03-24 | YUM@2004-01-02 | YUM | -0.01578 | 23.2% | -0.3668% | -5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -181% of the gross P&L (13% of the absolute contributions); top 10 names: -195%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.20% against 0.21%).
- Against the market: long side 1.08% a year (Sharpe 0.38), short side -0.88% (Sharpe -0.34; positive = its names lagged the market); long share 537%. Raw: long 8.96%, short -8.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 0.18% | 0.14 | 0.22 |
| mid | -155% | -0.32% | -0.19 | 0.31 |
| high | 168% | 0.35% | 0.14 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | -0.213% | -102.7% | 1392 |
| VRTS@2009-01-02 | VRTS | -0.161% | -77.4% | 1526 |
| NTAP@2004-01-02 | NTAP | -0.151% | -72.8% | 2164 |
| EDMC@2009-10-02 | EDMC | 0.125% | 60.0% | 136 |
| UEIC@2004-01-02 | UEIC | -0.114% | -55.1% | 2004 |
| FII@2004-01-02 | FHI | 0.114% | 55.0% | 1028 |
| SYMC@2004-01-02 | NLOK | -0.109% | -52.4% | 1233 |
| AAWW@2006-05-31 | AAWW | 0.104% | 50.1% | 1666 |
| MET@2004-01-02 | MET | -0.103% | -49.6% | 1458 |
| ORCL@2004-01-02 | ORCL | 0.103% | 49.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-02-09 | VSTO@2015-02-10 | VSTO | -0.03582 | -18.6% | 0.6665% | 32.1% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | -0.01697 | 33.9% | -0.5759% | -27.7% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | -0.01333 | 35.8% | -0.4771% | -23.0% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00910 | -48.9% | 0.4451% | 21.4% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | 0.01274 | -33.4% | -0.4253% | -20.5% |  |
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.01369 | 29.2% | 0.3998% | 19.3% |  |
| 2021-02-11 | AMAT@2004-01-02 | AMAT | -0.05846 | 6.7% | -0.3931% | -18.9% |  |
| 2013-08-15 | VLTR@2004-07-29 | VLTR | 0.00703 | 54.8% | 0.3854% | 18.6% |  |
| 2020-03-24 | YUM@2004-01-02 | YUM | -0.01631 | 23.2% | -0.3793% | -18.3% |  |
| 2012-04-10 | VPHM@2004-01-02 | VPHM | -0.01746 | -21.6% | 0.3765% | 18.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.05 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **21,240**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
