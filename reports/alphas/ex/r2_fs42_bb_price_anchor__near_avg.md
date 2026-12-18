# r2_fs42_bb_price_anchor__near_avg

Control: -|ln(mean close of the same quarters / close of t-1)|: proximity to the recent average price, no buyback price.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.37 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.13 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 129% / 21% / -99% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.27 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.36 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / -0.78% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.01 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | -0.12 | -0.15 |
| residual Sharpe after momentum and reversal | 0.37 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.02 |
| rank IC x 100 | -0.01 | 0.03 |
| IC t-stat | -0.27 | 0.56 |
| P&L t-stat, gross, unsmoothed | -0.36 | -0.48 |
| Sharpe, gross, best-net half-life | 0.13 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.20 |
| best-net half-life | 10 | 10 |
| style R² | 0.13 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.13 | **0.37** | -0.10 | -0.15 | 0.07 |
| unsmoothed (h0) | -0.12 | 0.20 | -0.09 | -0.30 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.17 | -0.12 | 0.07 | 0.02 | -0.08 | -0.18 | 0.24 | -0.08 | -0.03 | 0.04 | -0.04 | 0.02 | 0.01 | -0.06 | 0.13 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | -0.12 | -3.42% | 2.77% | 22.0% |
| 2 | -0.46 | 0.04 | -1.38% | 1.26% | 10.0% |
| 5 | -0.26 | 0.13 | -0.75% | 0.87% | 6.9% |
| 10 | -0.20 | 0.13 | -0.55% | 0.66% | 5.3% |
| 20 | -0.21 | 0.09 | -0.54% | 0.52% | 4.1% |
| 40 | -0.27 | 0.02 | -0.63% | 0.42% | 3.3% |
| 60 | -0.35 | -0.06 | -0.78% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.00 | 0.02 | 0.01 | 0.01 | 0.00 | -0.02 | -0.02 | -0.01 | -0.04 | -0.04 | -0.01 | 0.02 | 0.02 | 0.01 | 0.00 | 0.01 | 0.01 | 0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.06 | 0.65 | 0.32 | -1.06 | 1.06 | 0.65 |
| 2013 | 0.11 | 0.20 | -0.20 | 0.50 | -0.63 | 0.20 | -0.20 |
| 2014 | 0.04 | 0.57 | 0.05 | 0.48 | -1.17 | 0.57 | 0.05 |
| 2015 | -0.00 | 0.95 | 0.59 | 0.67 | -0.70 | 0.95 | 0.59 |
| 2016 | -0.02 | -0.61 | -1.03 | -1.39 | -2.71 | -0.61 | -1.03 |
| 2017 | -0.24 | -0.17 | -0.55 | -0.55 | -1.70 | -0.17 | -0.55 |
| 2018 | -0.00 | -1.10 | -1.46 | -0.98 | -2.15 | -1.10 | -1.46 |
| 2019 | -0.08 | 0.35 | -0.05 | -0.16 | -1.45 | 0.35 | -0.05 |
| 2020 | 0.12 | -0.14 | -0.36 | -0.44 | -0.94 | -0.14 | -0.36 |
| 2021 | -0.02 | 0.46 | 0.22 | 0.60 | -0.17 | 0.46 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.13

- Top 1% of name-days: 129% of the gross P&L (21% of the absolute contributions); top 10 names: -99%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.35% against 0.36%).
- Against the market: long side 1.12% a year (Sharpe 0.44), short side -0.78% (Sharpe -0.33; positive = its names lagged the market); long share 329%. Raw: long 9.00%, short -8.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 125% | 0.45% | 0.34 | 0.22 |
| mid | 58% | 0.21% | 0.13 | 0.31 |
| high | -82% | -0.29% | -0.15 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UEIC@2004-01-02 | UEIC | -0.158% | -44.1% | 2217 |
| VRTS@2009-01-02 | VRTS | -0.143% | -39.8% | 2179 |
| DDS@2004-01-02 | DDS | -0.138% | -38.5% | 1592 |
| AAWW@2006-05-31 | AAWW | 0.133% | 37.2% | 2431 |
| IPGP@2006-12-13 | IPGP | -0.126% | -35.3% | 1220 |
| TNET@2014-03-27 | TNET | -0.119% | -33.2% | 1674 |
| HTI@2004-11-01 | HALO | -0.111% | -31.1% | 414 |
| EDMC@2009-10-02 | EDMC | 0.105% | 29.4% | 147 |
| FDS@2004-01-02 | FDS | 0.101% | 28.3% | 2511 |
| AAON@2004-01-02 | AAON | 0.100% | 28.1% | 1424 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.01660 | 50.4% | 0.8373% | 23.4% |  |
| 2020-03-24 | DXC@2017-04-03 | DXC | -0.01693 | 40.2% | -0.6810% | -19.0% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | -0.01660 | 33.9% | -0.5635% | -15.8% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00930 | -48.9% | 0.4551% | 12.7% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00499 | 85.2% | -0.4252% | -11.9% |  |
| 2020-03-16 | DXC@2017-04-03 | DXC | -0.01478 | -28.3% | 0.4188% | 11.7% |  |
| 2017-03-01 | PANW@2012-07-20 | PANW | 0.01662 | -24.2% | -0.4015% | -11.2% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | 0.01016 | -33.4% | -0.3392% | -9.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00589 | 55.7% | -0.3277% | -9.2% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00412 | 76.6% | -0.3158% | -8.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 98% of the gross P&L (13% of the absolute contributions); top 10 names: 127%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.44% against -0.40%).
- Against the market: long side 0.64% a year (Sharpe 0.22), short side -1.04% (Sharpe -0.41; positive = its names lagged the market); long share -158%. Raw: long 8.52%, short -8.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -67% | 0.27% | 0.19 | 0.22 |
| mid | 169% | -0.67% | -0.40 | 0.31 |
| high | -2% | 0.01% | 0.00 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRTS@2009-01-02 | VRTS | -0.166% | 41.7% | 1526 |
| DDS@2004-01-02 | DDS | -0.154% | 38.7% | 1392 |
| IPGP@2006-12-13 | IPGP | -0.104% | 26.2% | 592 |
| MET@2004-01-02 | MET | -0.100% | 25.0% | 1458 |
| AAWW@2006-05-31 | AAWW | 0.094% | -23.7% | 1666 |
| ACOR@2006-02-10 | ACOR | 0.094% | -23.7% | 208 |
| QDEL@2004-01-02 | QDEL | 0.093% | -23.3% | 670 |
| NUS@2004-01-02 | NUS | -0.089% | 22.4% | 642 |
| NTAP@2004-01-02 | NTAP | -0.089% | 22.2% | 2164 |
| UEIC@2004-01-02 | UEIC | -0.087% | 21.8% | 2004 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.01213 | 50.4% | 0.6121% | -15.4% |  |
| 2013-08-15 | VLTR@2004-07-29 | VLTR | 0.01004 | 54.8% | 0.5501% | -13.8% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | -0.01501 | -35.2% | 0.5280% | -13.3% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | -0.01469 | 35.8% | -0.5259% | 13.2% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | -0.01537 | 33.9% | -0.5215% | 13.1% |  |
| 2020-03-24 | YUM@2004-01-02 | YUM | -0.02099 | 23.2% | -0.4879% | 12.3% |  |
| 2020-08-21 | CTR@2004-01-02 | CATO | -0.02210 | -21.5% | 0.4756% | -11.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00823 | 55.7% | -0.4584% | 11.5% |  |
| 2017-02-09 | VSTO@2015-02-10 | VSTO | -0.02373 | -18.6% | 0.4416% | -11.1% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | -0.01007 | -41.2% | 0.4153% | -10.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.11 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **21,296**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
