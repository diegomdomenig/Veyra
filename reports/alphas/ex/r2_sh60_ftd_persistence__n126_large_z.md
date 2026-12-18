# r2_sh60_ftd_persistence__n126_large_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 126 dates, the more liquid half only (gated), z transform (mirror).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.10 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.36 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -385% / 26% / -178% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 45% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / 0.60% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.08 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.12 | 0.01 |
| residual Sharpe after momentum and reversal | 0.10 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.23 |
| rank IC x 100 | 0.09 | 0.60 |
| IC t-stat | 0.93 | 3.79 |
| P&L t-stat, gross, unsmoothed | 0.35 | 0.03 |
| Sharpe, gross, best-net half-life | 0.17 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | -0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.20 | **0.10** | 0.05 | 0.11 | 0.01 |
| unsmoothed (h0) | 0.12 | 0.00 | 0.06 | 0.13 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | -0.36 | 0.17 | -0.05 | -0.42 | -0.03 | -0.07 | 0.13 | 0.15 | -0.04 | 0.03 | 0.20 | 0.08 | -0.04 | 0.34 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.12 | -0.93% | 1.18% | 9.4% |
| 2 | -0.09 | 0.20 | -0.36% | 0.90% | 7.2% |
| 5 | -0.11 | 0.15 | -0.41% | 0.72% | 5.7% |
| 10 | -0.11 | 0.11 | -0.41% | 0.57% | 4.5% |
| 20 | -0.08 | 0.12 | -0.28% | 0.46% | 3.7% |
| 40 | -0.02 | 0.16 | -0.07% | 0.41% | 3.2% |
| 60 | -0.00 | 0.17 | -0.00% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.11 | 0.08 | 0.08 | 0.04 | 0.03 | 0.02 | 0.01 | 0.03 | 0.05 | 0.04 | 0.04 | 0.05 | 0.06 | 0.05 | 0.06 | 0.08 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.70 | 0.36 | 0.12 | -0.27 | 0.13 | -0.06 |
| 2013 | -0.15 | -0.47 | -0.83 | -0.62 | -1.07 | -0.97 | -1.20 |
| 2014 | 0.31 | 2.99 | 2.60 | 3.10 | 2.62 | 2.66 | 2.45 |
| 2015 | -0.07 | 1.92 | 1.51 | 1.90 | 1.41 | 1.96 | 1.73 |
| 2016 | 0.16 | 0.17 | -0.20 | 0.28 | -0.16 | 1.01 | 0.79 |
| 2017 | 0.41 | 0.93 | 0.51 | 0.74 | 0.23 | 1.08 | 0.85 |
| 2018 | -0.43 | -1.27 | -1.72 | -1.04 | -1.58 | -1.42 | -1.68 |
| 2019 | 0.43 | 1.16 | 0.78 | 0.94 | 0.48 | 0.86 | 0.64 |
| 2020 | 0.25 | -1.43 | -1.69 | -1.38 | -1.68 | -1.75 | -1.94 |
| 2021 | 0.20 | -0.37 | -0.53 | -0.46 | -0.65 | -0.17 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.20

- Top 1% of name-days: -385% of the gross P&L (26% of the absolute contributions); top 10 names: -178%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.34% against 0.80%).
- Against the market: long side 0.08% a year (Sharpe 0.03), short side 0.69% (Sharpe 0.16; positive = its names lagged the market); long share 10%. Raw: long 7.94%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.08 | 0.00 |
| mid | 224% | 1.78% | 0.70 | 0.39 |
| high | -123% | -0.98% | -0.28 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.422% | -52.9% | 2501 |
| GME@2004-01-02 | GME | -0.287% | -36.0% | 2283 |
| AVII@2004-01-02 | SRPT | -0.209% | -26.3% | 2327 |
| NVAX@2004-01-02 | NVAX | -0.194% | -24.4% | 906 |
| LCC@2005-09-27 | AAL | -0.152% | -19.1% | 2515 |
| GPRO@2014-06-26 | GPRO | 0.151% | 19.0% | 922 |
| W@2014-10-02 | W | -0.150% | -18.8% | 1573 |
| BLNK@2018-02-14 | BLNK | -0.149% | -18.8% | 335 |
| IPOA@2017-09-29 | SPCE | -0.136% | -17.1% | 518 |
| SOLR@2008-07-24 |  | 0.129% | 16.2% | 399 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00458 | 199.7% | -0.9152% | -11.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00610 | 134.8% | -0.8220% | -10.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00809 | 97.6% | -0.7896% | -9.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00254 | 295.4% | 0.7512% | 9.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00618 | -92.8% | 0.5736% | 7.2% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00613 | 92.7% | -0.5687% | -7.2% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.00875 | -64.0% | 0.5602% | 7.0% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00931 | 56.7% | -0.5285% | -6.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00706 | 73.9% | -0.5210% | -6.6% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.00909 | 55.9% | -0.5076% | -6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -801% of the gross P&L (25% of the absolute contributions); top 10 names: -242%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.07% against 0.50%).
- Against the market: long side 0.14% a year (Sharpe 0.06), short side 0.32% (Sharpe 0.07; positive = its names lagged the market); long share 30%. Raw: long 8.00%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.13 | 0.00 |
| mid | 327% | 1.62% | 0.62 | 0.39 |
| high | -229% | -1.13% | -0.33 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.410% | -82.8% | 2501 |
| GME@2004-01-02 | GME | -0.298% | -60.2% | 2255 |
| AVII@2004-01-02 | SRPT | -0.274% | -55.4% | 2232 |
| NVAX@2004-01-02 | NVAX | -0.206% | -41.6% | 906 |
| LCC@2005-09-27 | AAL | -0.151% | -30.4% | 2515 |
| SOLR@2008-07-24 |  | 0.149% | 30.1% | 386 |
| GPRO@2014-06-26 | GPRO | 0.145% | 29.4% | 711 |
| IPOA@2017-09-29 | SPCE | -0.145% | -29.3% | 518 |
| BLNK@2018-02-14 | BLNK | -0.145% | -29.3% | 335 |
| RIG@2004-01-02 | RIG | 0.137% | 27.6% | 1949 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00766 | 199.7% | -1.5302% | -30.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00857 | 97.6% | -0.8363% | -16.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00613 | 134.8% | -0.8261% | -16.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00258 | 295.4% | 0.7613% | 15.4% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.00924 | -64.0% | 0.5913% | 11.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00628 | -92.8% | 0.5822% | 11.8% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00620 | 92.7% | -0.5748% | -11.6% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00898 | 56.7% | -0.5098% | -10.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00681 | 73.9% | -0.5029% | -10.2% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.00863 | 55.9% | -0.4821% | -9.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.15 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **72,935**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
